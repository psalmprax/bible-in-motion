#!/usr/bin/env python3
"""Check checked-in web catalogue identities, immutable artwork and runtime sources."""
import ast
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "real-view"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def asset(base, path):
    require(isinstance(path, str) and path and not urlsplit(path).scheme, f"invalid local asset: {path!r}")
    file = (base / path).resolve()
    require(file.is_relative_to(base.resolve()), f"asset escapes edition: {path}")
    require(file.is_file() and file.stat().st_size > 0, f"missing/empty asset: {path}")
    return file

def load(base, path):
    return json.loads(asset(base, path).read_text(encoding="utf-8"))

def sha(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def array_ids(html, name):
    match = re.search(r"const " + re.escape(name) + r"=(\[.*?\]);", html, re.DOTALL)
    require(match is not None, f"missing catalogue array {name}")
    entries = ast.literal_eval(match.group(1))
    require(isinstance(entries, list) and all(isinstance(row, list) and len(row) == 3 for row in entries),
            f"invalid catalogue array {name}")
    return [row[0] for row in entries]

class Scripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.open = False
        self.src = None
        self.code = []
        self.rows = []
    def handle_starttag(self, tag, attrs):
        if tag == "script":
            attrs = dict(attrs)
            self.open = True
            self.src = attrs.get("src")
            self.code = []
    def handle_data(self, data):
        if self.open:
            self.code.append(data)
    def handle_endtag(self, tag):
        if tag == "script" and self.open:
            self.rows.append((self.src, "".join(self.code)))
            self.open = False

def verify_javascript():
    checked = 0
    for folder, pages in [(WEB, ["index.html", "moments.html"]), (ROOT / "free", ["index.html"])]:
        for page in pages:
            html = asset(folder, page).read_text(encoding="utf-8")
            parser = Scripts()
            parser.feed(html)
            require(parser.rows, f"missing runtime scripts: {folder.name}/{page}")
            for src, code in parser.rows:
                if src:
                    cmd = ["node", "--check", str(asset(folder, src))]
                    subprocess.run(cmd, check=True)
                else:
                    subprocess.run(["node", "--check"], input=code, text=True, check=True)
                checked += 1
        # Audit all other top-level runtime scripts, including optional entrypoints.
        for script in sorted(folder.glob("*.js")):
            subprocess.run(["node", "--check", str(script)], check=True)
            checked += 1
    return checked

def main():
    moments = load(WEB, "moments.json")
    ledger = load(WEB, "cinema-r16/scene-ledger.json")
    profiles = load(WEB, "cinema-r16/plate-profiles.json")
    flow = load(WEB, "cinema-r16/actor-flow-overlay.json")
    html = asset(WEB, "index.html").read_text(encoding="utf-8")
    shot_map = {f"{s[0]}-{s[1]}-{s[2]}": s for s in moments["shots"]}
    require(len(shot_map) == len(moments["shots"]) == 544, "expected 544 unique composite scenes")
    bespoke = array_ids(html, "FILMS")
    creation = array_ids(html, "CREATION_FILMS")
    films = array_ids(html, "R14_FILMS")
    require((len(bespoke), len(creation), len(films)) == (13, 5, 3), "unexpected catalogue groups")
    all_ids = [*shot_map, *bespoke, *creation, *films]
    require(len(all_ids) == len(set(all_ids)) == 565, "expected 565 unique routes")
    rows = ledger["rows"]
    require(len(rows) == len({row["id"] for row in rows}) == 557, "ledger duplicates/missing rows")
    require({row["id"] for row in rows} == set(shot_map) | set(bespoke), "ledger and catalogue differ")
    require((ledger["schema"], ledger["originalSceneCount"], ledger["compositeCount"], ledger["bespokeCount"]) ==
            (1, 557, 544, 13), "unexpected ledger schema/counts")
    require(dict(Counter(row["profileId"] for row in rows)) == ledger["profileCounts"], "ledger profile counts differ")
    checked = {}
    verified = set()

    def check_path(path, expected=None):
        file = asset(WEB, path)
        verified.add(path)
        if expected is not None:
            if path not in checked:
                checked[path] = sha(file)
            require(checked[path] == expected, f"SHA-256 mismatch: {path}")

    for row in rows:
        ident = row["id"]
        require(row["defaultURL"] == f"moments.html#{ident}" and
                row["classicURL"] == f"moments.html?classic=1#{ident}", f"route mismatch: {ident}")
        if ident in shot_map:
            shot = shot_map[ident]
            plate, actor = shot[3], shot[4]
            require(row["kind"] == "composite" and row["environmentPlate"] == plate and
                    row["actor"] == actor and actor in moments["hd"] and plate in profiles["plates"],
                    f"composite descriptor mismatch: {ident}")
            require(row["newAsset"] == f"cinema-r16/plates/{plate}.webp" and
                    row["classicAsset"] == f"pl/c_{plate}.webp" and row["actorAtlas"] == f"art/h_{actor}.webp",
                    f"composite asset path mismatch: {ident}")
            check_path(row["actorAtlas"])
        else:
            require(row["kind"] == "bespoke" and ident in profiles["bespoke"], f"bespoke descriptor mismatch: {ident}")
            require(row["newAsset"] == f"cinema-r16/bespoke/{ident}.webp" and
                    row["classicAsset"] == f"{ident}/a.webp", f"bespoke asset path mismatch: {ident}")
        check_path(row["classicAsset"])
        check_path(row["newAsset"], row["newAssetSHA256"])
        if row.get("motionOverlay"):
            check_path(row["motionOverlay"])

    require(len(profiles["plates"]) == ledger["uniqueNewEnvironmentPlates"] == 34, "plate inventory mismatch")
    require(set(profiles["plates"]) == {s[3] for s in moments["shots"]}, "missing/extra environment profile")
    require(set(profiles["bespoke"]) == set(bespoke), "bespoke profile mismatch")
    require(len(moments["hd"]) == ledger["uniqueOriginalActors"] == 83, "actor inventory mismatch")
    require(len(flow) == 16 and set(flow) <= set(moments["hd"]), "actor-flow inventory mismatch")
    require(len({v["file"] for v in flow.values()}) == 16, "duplicate flow assets")
    for value in flow.values():
        check_path(value["file"])

    for path in [*(f"creation/{ident}.webp" for ident in creation),
                 *(f"films/{ident}.mp4" for ident in films), *(f"films/{ident}.webp" for ident in films),
                 "films/genesis-creation-r15.json", "films/genesis-creation-r15.srt",
                 "r18/h_sayold-photo.webp", "r18/h_sayyoung-photo.webp",
                 "cinema-r18/h_breadbreak-photo.webp", "cinema-r18/h_breadbreak-photo-mid.webp"]:
        check_path(path)
    require(len(checked) == 47, "expected 47 SHA-256-verified cinematic artwork files")

    # Receipts from frozen research are historical; check their retained asset
    # hashes only when that receipt explicitly describes the current asset.
    photo = load(ROOT, "experiments/r18-photo-actor/final-receipt.json")
    check_path("r18/h_sayyoung-photo.webp", photo["final_atlas_sha256"])
    js = verify_javascript()
    print(json.dumps({"catalogue_routes": len(all_ids), "ledger_rows": len(rows),
                      "unique_referenced_assets": len(verified), "sha256_verified_artwork": len(checked),
                      "javascript_syntax_checks": js, "device_validation": "not tested"}, indent=2))

if __name__ == "__main__":
    main()
