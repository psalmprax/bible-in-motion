"""Regression for crop-aware bespoke matte fire effects on genuine Canvas2D frames."""
import argparse
import base64
import functools
import hashlib
import http.server
import json
import math
import os
from pathlib import Path
import subprocess
import threading

ROOT = Path(__file__).resolve().parents[2] / "real-view"
SIZES = ((390, 844), (430, 932), (1000, 700), (1920, 1080), (844, 390), (768, 768), (320, 900))
SCENES = ("noah", "bush", "redsea", "jericho", "david", "furnace", "den",
          "jonah", "birth", "calm", "walk", "cross", "tomb")
FIRE = {"bush", "furnace", "birth"}
OLD = "if(fp.length)glow(g,W,H,elapsed,fp,'fire',.24)"
FIX = "if(fp.length)glow(g,W,H,elapsed,fp.map(([x,y,a])=>[B.X(x)/W,B.Y(y)/H,a]),'fire',.24)"
HTML = b'<!doctype html><meta charset="utf-8"><canvas id="scene"></canvas>'

def exact_baseline(code):
    # Revert exactly the corrected expression, keeping all other source identical.
    if code.count(FIX) != 1 or OLD in code:
        raise AssertionError("Expected one uniquely identifiable fixed expression")
    baseline = code.replace(FIX, OLD)
    assert baseline.count(OLD) == 1 and baseline.replace(OLD, FIX) == code
    return baseline

def projected_centers(row, width, height):
    # Independent Python oracle; compare against actually intercepted gradient
    # centers from the real Canvas2D renderer, not its own projection return.
    iw, ih = row["image"]
    progress = min(1.0, row["seconds"] / row["duration"])
    smooth = progress**2 * (3 - 2*progress)
    scale = max(width / iw, height / ih) * (1.025 + row["zoom"] * smooth)
    excess_x = iw*scale-width
    left = min(0.0, max(-excess_x, -excess_x/2 + row["drift"]*(smooth-.5)*width))
    top = -(ih*scale-height)/2
    return [[left+u*iw*scale, top+v*ih*scale] for u,v,_ in row["fire"]]

def digest(data):
    return hashlib.sha256(data).hexdigest()

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/__fire_projection_test__.html":
            self.send_response(200)
            self.send_header("Content-Type","text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(HTML)))
            self.end_headers()
            self.wfile.write(HTML)
        else:
            super().do_GET()
    def log_message(self, *_):
        pass

RENDER = """async ([scene,W,H,seconds]) => {
 const cv = document.querySelector('#scene');
 cv.width=W; cv.height=H;
 const g=cv.getContext('2d');
 const r=await CinemaR16.bespoke(scene);
 if (!r) throw Error('Missing bespoke asset: '+scene);
 const centers=[];
 const original=g.createRadialGradient;
 g.createRadialGradient=function(...a){centers.push(a);return original.apply(this,a)};
 try {
  CinemaR16.drawBespoke({g,W,H,c:{r16:r},t:seconds,calm:false});
 } finally {
  g.createRadialGradient=original;
 }
 const pixels=cv.toDataURL('image/png').split(',')[1];
 const p=r.profile;
 return {image:[r.im.width,r.im.height], fire:p.fire?r.meta.fire:[],
         duration:p.duration||12, zoom:p.zoom||.035, drift:p.drift||.02,
         centers, seconds, pixels};
}"""

def run(root, out, chromium, check_source=False):
    code = (root / "cinema-r16.js").read_text(encoding="utf-8")
    baseline = exact_baseline(code)
    # Local validation remains runnable even where Chromium is not provisioned.
    for source in (baseline, code):
        subprocess.run(["node","--check","-"],input=source,text=True,check=True)
    # Center of an uncropped square-matte image under zero drift remains center.
    assert projected_centers({"image":[100,100],"seconds":0,"duration":10,
                              "zoom":.05,"drift":0,"fire":[[.5,.5,.1]]},100,100)==[[50,50]]
    if check_source:
        print("Source variants parse; reversible exact baseline; projection sanity check passed.")
        return
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True,exist_ok=True)
    result={"schema":"bible-bespoke-fire-projection-v1",
            "source_sha256":digest(code.encode()),"baseline_sha256":digest(baseline.encode()),
            "expected_pairs":len(SIZES)*len(SCENES),"pairs":[]}
    server=http.server.ThreadingHTTPServer(("127.0.0.1",0),
        functools.partial(Handler,directory=str(root)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=chromium,
                args=["--no-sandbox","--mute-audio","--force-color-profile=srgb"])
            result["browser_version"]=browser.version
            try:
                for W,H in SIZES:
                    modes={}
                    for label,source in (("baseline",baseline),("candidate",code)):
                        page=browser.new_page(viewport={"width":W,"height":H},device_scale_factor=1)
                        # No audio or other application subsystems are loaded.
                        try:
                            page.goto(f"http://127.0.0.1:{server.server_port}/__fire_projection_test__.html")
                            page.add_script_tag(content=source)
                            rows={}
                            for scene in SCENES:
                                row=page.evaluate(RENDER,[scene,W,H,4])
                                png=base64.b64decode(row.pop("pixels"),validate=True)
                                assert png[:8]==bytes.fromhex("89504e470d0a1a0a")
                                expected=projected_centers(row,W,H)
                                assert bool(expected)==(scene in FIRE),(scene,expected)
                                assert len(row["centers"])>=len(expected)
                                error=max((math.dist(a[:2],b) for a,b in zip(row["centers"],expected)),default=0)
                                rows[scene]={**row,"expected_centers_px":expected,
                                             "max_center_error_px":error,"image_sha256":digest(png)}
                                if scene in FIRE and W in (390,1000):
                                    (out/f"{scene}-{W}-{label}.png").write_bytes(png)
                            modes[label]=rows
                        finally:
                            page.close()
                    for scene in SCENES:
                        a=modes["baseline"][scene]; b=modes["candidate"][scene]
                        pair={"scene":scene,"width":W,"height":H,"baseline":a,"candidate":b}
                        result["pairs"].append(pair)
                        if scene in FIRE:
                            assert a["max_center_error_px"]>1,pair
                            assert b["max_center_error_px"]<1e-8,pair
                            assert a["image_sha256"]!=b["image_sha256"],pair
                        else:
                            assert a["image_sha256"]==b["image_sha256"],pair
            finally:
                browser.close()
        assert len(result["pairs"])==result["expected_pairs"]
        result["corrected_fire_frames"]=sum(p["scene"] in FIRE for p in result["pairs"])
        result["pixel_identical_controls"]=len(result["pairs"])-result["corrected_fire_frames"]
        assert result["corrected_fire_frames"]==len(FIRE)*len(SIZES)
        assert result["pixel_identical_controls"]==(len(SCENES)-len(FIRE))*len(SIZES)
        result["status"]="passed"
        print(f"PASS: {len(result['pairs'])} real Chromium pairs, "
              f"{result['corrected_fire_frames']} aligned fire frames, "
              f"{result['pixel_identical_controls']} unchanged control frames.")
    except BaseException as exc:
        result["status"]="failed"
        result["error"]=str(exc)
        raise
    finally:
        server.shutdown()
        server.server_close()
        (out/"receipt.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=ROOT)
    ap.add_argument("--out",type=Path,default=Path(os.environ.get("BIBLE_FIRE_OUT",".ci-work/fire-projection")))
    ap.add_argument("--check-source",action="store_true")
    args=ap.parse_args()
    chrome=os.environ.get("CHROMIUM")
    if not chrome and not args.check_source:
        ap.error("CHROMIUM must point to the workflow's pinned Chrome executable")
    run(args.root.resolve(),args.out,chrome,args.check_source)
