#!/usr/bin/env python3
"""Native Android smoke on a disposable emulator; no physical-device claim."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time
import xml.etree.ElementTree as ET

PKG = "org.psalmprax.bibleinmotion.r16"
ACTIVITY = PKG + "/org.psalmprax.bibleinmotion.NativeActivity"
APP = "org.psalmprax.bibleinmotion"
checks = []

def cmd(*args, deadline=45):
    p = subprocess.run(["adb", *args], capture_output=True, text=True, timeout=deadline)
    if p.returncode:
        raise RuntimeError(f"adb {' '.join(args)}: {p.stderr.strip()} {p.stdout.strip()}")
    return p.stdout

def shell(*args):
    return cmd("shell", *args)

def expect(label, predicate):
    if not predicate:
        raise AssertionError(label)
    checks.append(label)
    print("PASS", label, flush=True)

def tree():
    # uiautomator may exit zero when it cannot acquire an idle window. Never
    # read a stale XML file from an earlier screen if the new dump failed.
    path = "/sdcard/bible-smoke.xml"
    shell("rm", "-f", path)
    result = shell("uiautomator", "dump", path)
    # Some SDK builds omit the success message. The deleted previous path
    # plus a nonempty new file/valid XML is the fresh-evidence condition.
    if "ERROR" in result:
        raise RuntimeError("fresh UI hierarchy unavailable: "+result.strip())
    shell("test", "-s", path)
    return ET.fromstring(cmd("exec-out", "cat", path))

def find(root, text=None, cls=None, starts=None, desc=None):
    for node in root.iter("node"):
        if text is not None and node.get("text") != text:
            continue
        if starts is not None and not node.get("text", "").startswith(starts):
            continue
        if cls is not None and node.get("class") != cls:
            continue
        if desc is not None and node.get("content-desc") != desc and node.get("text") != desc:
            continue
        if not (text or cls or starts or desc):
            continue
        if node.get("bounds") != "[0,0][0,0]":
            return node
    return None

def wait_node(seconds=40, **criteria):
    end = time.monotonic() + seconds
    last = ""
    while time.monotonic() < end:
        try:
            root = tree()
            out = find(root, **criteria)
            if out is not None:
                return out
            last = " | ".join(x.get("text", "") for x in root.iter("node") if x.get("text"))[:1200]
        except (RuntimeError, ET.ParseError, subprocess.TimeoutExpired) as e:
            last = str(e)
        time.sleep(1)
    raise AssertionError(f"View not found: {criteria}; last={last}")

def center(node):
    vals = [int(x) for x in re.findall(r"\d+", node.get("bounds", ""))]
    if len(vals) != 4 or vals[2] <= vals[0] or vals[3] <= vals[1]:
        raise AssertionError(f"Invalid bounds: {vals}")
    return (vals[0]+vals[2])//2, (vals[1]+vals[3])//2

def tap(**criteria):
    x, y = center(wait_node(**criteria))
    shell("input", "tap", str(x), str(y))

def long_press(**criteria):
    x, y = center(wait_node(**criteria))
    shell("input", "swipe", str(x), str(y), str(x), str(y), "1000")

def top():
    return shell("dumpsys", "activity", "activities")

def resumed_component():
    # A previous Activity can remain in dumpsys's back stack. Only resumed
    # entries establish actual foreground navigation.
    for line in top().splitlines():
        if "mResumedActivity:" in line or "topResumedActivity=" in line:
            match = re.search(r"\bu\d+\s+([A-Za-z0-9._]+/[A-Za-z0-9._]+)", line)
            if match:
                return match.group(1)
    return None

def resumed_activity():
    component = resumed_component()
    if component and component.startswith(PKG+"/"+APP+"."):
        return component.rsplit(".",1)[-1]
    return None

def click_button(label):
    nodes = [node for node in tree().iter("node")
             if node.get("text") == label
             and node.get("class") == "android.widget.Button"
             and node.get("clickable") == "true"
             and node.get("enabled") == "true"
             and node.get("bounds") != "[0,0][0,0]"]
    if len(nodes) != 1:
        raise AssertionError(f"Expected one enabled clickable button {label!r}, found {len(nodes)}")
    x, y = center(nodes[0])
    print(f"TAP {label!r} bounds={nodes[0].get('bounds')} center=({x},{y})", flush=True)
    shell("input", "tap", str(x), str(y))

def wait_foreground(activity, seconds=15):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if resumed_activity() == activity:
            return True
        time.sleep(1)
    return False

def open_explore_from_reader():
    # The reader is established by the persistence check immediately before
    # this step. Retry only when the exact expected source remains foreground.
    # A crash or navigation to an unexpected component cannot become a pass.
    for attempt in range(2):
        if resumed_activity() != "NativeActivity":
            raise AssertionError("Reader is not the resumed source Activity")
        click_button("Explore")
        if wait_foreground("MainActivity"):
            return
        print(f"Explore attempt {attempt+1}: resumed={resumed_activity()}", flush=True)
    raise AssertionError("Explore did not resume MainActivity after two verified reader-button clicks")

def offline_web_log():
    # A narrowly filtered, fresh log from actual WebView callbacks. logcat was
    # cleared before the smoke starts; no previous run can satisfy the gate.
    return cmd("shell", "logcat", "-b", "main", "-d", "-s", "BibleOfflineWeb:V", "*:S", deadline=25)

def wait_real_dom(out, seconds=100):
    end = time.monotonic() + seconds
    last = ""
    while time.monotonic() < end:
        if resumed_activity() != "MainActivity":
            raise AssertionError("MainActivity left foreground before offline DOM was verified")
        try:
            last = offline_web_log()
            (out/"offline-web-log.txt").write_text(last)
            if "main_resource_error=" in last:
                raise AssertionError("Actual WebView main-frame failure: "+last[-1000:])
            if "main_intercept_status=200,local=true" in last and "index_dom_ready=true" in last and "index_native_idle_policy=true" in last:
                return
        except (RuntimeError, subprocess.TimeoutExpired) as exc:
            last = str(exc)
        time.sleep(2)
    raise AssertionError("Actual offline WebView DOM/JS did not verify: "+last[-1000:])

def collect_failure_diagnostics(out):
    # This disposable emulator contains only CI fixture state (no account,
    # credentials or user device). Limit logcat to navigation/runtime tags.
    # Diagnostic collection never masks the original smoke-test failure.
    try:
        (out/"failure-ui.xml").write_text(ET.tostring(tree(), encoding="unicode")+"\n")
    except Exception as exc:
        print(f"UI diagnostic unavailable: {exc}", flush=True)
    try:
        p = subprocess.run(["adb", "exec-out", "screencap", "-p"], capture_output=True, timeout=15, check=True)
        if p.stdout.startswith(b"\x89PNG\r\n\x1a\n"):
            (out/"failure-screen.png").write_bytes(p.stdout)
        else:
            shell("screencap","-p","/sdcard/bible-failure.png")
            cmd("pull","/sdcard/bible-failure.png",str(out/"failure-screen.png"),deadline=30)
            shell("rm","-f","/sdcard/bible-failure.png")
            if not (out/"failure-screen.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
                (out/"failure-screen.png").unlink()
                raise RuntimeError("adb screenshot did not contain PNG")
    except Exception as exc:
        print(f"Screenshot unavailable: {exc}", flush=True)
    try:
        raw = cmd("logcat", "-d", "-t", "1000", "-s", "ActivityTaskManager", "AndroidRuntime", "chromium", "WebViewFactory", "BibleOfflineWeb", deadline=30)
        # Keep relevant app/navigation lines, strip URL query strings and
        # email-like identifiers before retaining in the CI artifact.
        lines = [line for line in raw.splitlines() if re.search(r"org\.psalmprax\.bibleinmotion|FATAL EXCEPTION|AndroidRuntime|chromium|WebViewFactory|BibleOfflineWeb", line)]
        sanitized = re.sub(r"(https?://[^\s?]+)\?[^\s]+", r"\1?[redacted]", "\n".join(lines))
        sanitized = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[redacted-email]", sanitized)
        (out/"failure-logcat.txt").write_text(sanitized+"\n")
    except Exception as exc:
        print(f"Logcat diagnostic unavailable: {exc}", flush=True)
    try:
        (out/"failure-activity.txt").write_text("\n".join(line for line in top().splitlines() if "ResumedActivity" in line or APP in line)+"\n")
    except Exception as exc:
        print(f"Activity diagnostic unavailable: {exc}", flush=True)

def launcher_reentry(out):
    # A launcher-icon tap resumes the existing task. It is not equivalent to
    # force-finishing activities with CLEAR_TOP; use real user navigation.
    shell("input", "keyevent", "KEYCODE_HOME")
    end = time.monotonic() + 30
    component = resumed_component()
    while time.monotonic() < end and (not component or component.startswith(PKG+"/")):
        time.sleep(1)
        component = resumed_component()
    expect("system Home actually backgrounds app", bool(component and not component.startswith(PKG+"/")))
    print("Background foreground component:", component, flush=True)
    # ActivityTaskManager may report Home before the application's pause
    # transaction completes. Wait for the real callback before any fresh
    # launcher UI query; retained timestamps expose any latency.
    started = time.monotonic()
    pause_receipt = ""
    while time.monotonic()-started < 120:
        try:
            pause_receipt = offline_web_log()
            (out/"offline-web-log.txt").write_text(pause_receipt)
            if "lifecycle_main_pause_end" in pause_receipt:
                break
        except (RuntimeError, subprocess.TimeoutExpired):
            pass
        time.sleep(2)
    print(f"Observed app pause callback after {time.monotonic()-started:.2f}s", flush=True)
    expect("WebView completed actual background pause", "lifecycle_main_pause_end" in pause_receipt)
    label = "Bible in Motion R16"
    icon = None
    # The disposable Pixel launcher begins at Home with no app pinned. Swipe
    # into all apps if no matching accessibility node is already available.
    for attempt in range(4):
        try:
            root = tree()
            icon = find(root, text=label)
            if icon is None:
                icon = find(root, desc=label)
        except (RuntimeError, ET.ParseError, subprocess.TimeoutExpired):
            icon = None
        if icon is not None:
            break
        observed = resumed_component()
        if observed is not None and observed != component:
            raise AssertionError(f"Unexpected foreground while finding launcher icon: {observed}")
        if observed is None:
            # No positive identity is not evidence that the launcher was left.
            # Refuse the swipe until foreground is positively observed again.
            time.sleep(2)
            continue
        shell("input", "swipe", "360", "1470" if attempt == 0 else "1350", "360", "400", "500")
        time.sleep(2)
    if icon is None:
        raise AssertionError("Application icon not found in actual launcher")
    x, y = center(icon)
    print(f"TAP launcher icon bounds={icon.get('bounds')} center=({x},{y})", flush=True)
    shell("input", "tap", str(x), str(y))
    expect("launcher icon resumes existing WebView task", wait_foreground("MainActivity", seconds=60))
    # Verify app lifecycle did complete, not only ActivityTaskManager's
    # nominal resumed state. Then exercise native system Back to saved reader.
    deadline = time.monotonic()+60
    receipt = ""
    while time.monotonic() < deadline:
        try:
            receipt = offline_web_log()
            (out/"offline-web-log.txt").write_text(receipt)
            if receipt.count("lifecycle_main_resume_end") >= 2 and "lifecycle_main_pause_end" in receipt:
                break
        except (RuntimeError, subprocess.TimeoutExpired):
            pass
        time.sleep(1)
    expect("WebView completed actual pause and resume callbacks", receipt.count("lifecycle_main_resume_end") >= 2 and "lifecycle_main_pause_end" in receipt)
    for attempt in range(3):
        shell("input", "keyevent", "KEYCODE_BACK")
        if wait_foreground("NativeActivity", seconds=20):
            break
        if resumed_activity() != "MainActivity":
            raise AssertionError("Back led to unexpected foreground component")
    expect("system Back returns from Explorer to NativeActivity", resumed_activity() == "NativeActivity")
    wait_node(text="Genesis 1:1", seconds=60)
    wait_node(starts="★ 1   In the beginning", seconds=30)
    expect("fresh saved native reader remains usable after launcher re-entry and Back", resumed_activity() == "NativeActivity")

def launch():
    result = shell("am", "start", "-W", "-a", "android.intent.action.MAIN", "-c", "android.intent.category.LAUNCHER", "-n", ACTIVITY)
    if "Error" in result or "Status: ok" not in result:
        raise AssertionError(result)
    wait_node(text="Scripture, alive.")

def smoke(apk, verification, out):
    meta = json.loads(verification.read_text())
    with apk.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    expect("exact verified APK SHA-256", digest == meta["sha256"] and apk.stat().st_size == meta["size_bytes"])
    expect("emulator boot completed", shell("getprop", "sys.boot_completed").strip() == "1")
    expect("emulator API 35", shell("getprop", "ro.build.version.sdk").strip() == "35")
    expect("reduced CI pixel workload, unchanged layout ratio", "Override size: 720x1600" in shell("wm", "size") and "Override density: 280" in shell("wm", "density"))
    cmd("install", "-r", str(apk), deadline=120)
    shell("pm", "clear", PKG)
    shell("settings", "put", "global", "window_animation_scale", "0")
    shell("settings", "put", "global", "transition_animation_scale", "0")
    shell("settings", "put", "global", "animator_duration_scale", "0")
    shell("cmd", "connectivity", "airplane-mode", "enable")
    shell("svc", "wifi", "disable")
    shell("svc", "data", "disable")
    expect("offline airplane mode and Wi-Fi disabled", shell("settings", "get", "global", "airplane_mode_on").strip() == "1" and shell("settings", "get", "global", "wifi_on").strip() == "0")
    launch()
    expect("native Home opened offline", APP+".NativeActivity" in top())
    expect("no microphone permission on fresh launch", "android.permission.RECORD_AUDIO: granted=true" not in shell("dumpsys", "package", PKG))
    tap(text="Read")
    wait_node(text="Choose a book")
    tap(starts="Genesis  ·")
    tap(text="1")
    wait_node(text="Genesis 1:1")
    wait_node(starts="1   In the beginning")
    expect("native Genesis 1 reader and verse displayed offline", True)
    long_press(starts="1   In the beginning")
    tap(text="Save verse")
    wait_node(starts="★ 1   In the beginning")
    expect("save verse through native UI", True)
    long_press(starts="★ 1   In the beginning")
    tap(text="Share verse")
    end = time.monotonic()+15
    while time.monotonic() < end and "ChooserActivity" not in top() and "ResolverActivity" not in top():
        time.sleep(1)
    expect("native share chooser opens (no recipient, cancelled)", "ChooserActivity" in top() or "ResolverActivity" in top())
    shell("input", "keyevent", "KEYCODE_BACK")
    wait_node(text="Genesis 1:1")
    tap(text="Read aloud")
    time.sleep(3)
    # AOSP images may have no offline voice. This checks only safe UI
    # behavior, not audio output, speech fidelity or engine installation.
    roots = tree()
    voice = find(roots, text="Stop")
    if voice is None:
        voice = find(roots, text="Read aloud")
    expect("TTS action returns reader controls (audio not asserted)", voice is not None)
    if find(roots, text="Stop") is not None:
        tap(text="Stop")
    shell("am", "force-stop", PKG)
    launch()
    tap(text="Read")
    tap(starts="Genesis  ·")
    tap(text="1")
    wait_node(starts="★ 1   In the beginning")
    expect("saved verse persists across process restart", True)
    open_explore_from_reader()
    expect("Explore resumed actual MainActivity", resumed_activity() == "MainActivity")
    # The Android accessibility provider can be temporarily unavailable while
    # a real WebView is active. The in-process WebView callback proves the
    # real local page; do not make that proof depend on UIAutomator.
    # A WebView node alone is insufficient. Verify the served index and
    # JavaScript-evaluated DOM predicate inside the real resumed WebView.
    wait_real_dom(out)
    expect("Android WebView served offline index and verified real DOM plus application JS", resumed_activity() == "MainActivity")
    # Accessibility is a separate capability: report it honestly without
    # conflating the accessibility provider with actual DOM/script readiness.
    try:
        wait_node(cls="android.webkit.WebView", seconds=10)
        wait_node(desc="Settings and sources", seconds=10)
        accessibility_dom = True
    except AssertionError:
        accessibility_dom = False
    launcher_reentry(out)
    expect("navigation did not grant microphone permission", "android.permission.RECORD_AUDIO: granted=true" not in shell("dumpsys", "package", PKG))
    return {"passed": True, "checks": checks, "apk_sha256": digest, "api": 35, "webview": shell("dumpsys", "webviewupdate").strip(), "webview_accessibility_sentinel": accessibility_dom, "scope": "disposable Android emulator offline, native reader/save/share cancellation, TTS UI only, actual local WebView DOM and JS, accessibility status separately recorded, Home and real launcher icon task resume then system Back to saved native reader; forced CLEAR_TOP stress is separately unresolved; no microphone capture, audible TTS, external sharing, physical device, performance or visual-quality claim"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--apk", type=Path, required=True)
    p.add_argument("--verification", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    try:
        result = smoke(a.apk, a.verification, a.out)
    except Exception as exc:
        collect_failure_diagnostics(a.out)
        result = {"passed": False, "checks": checks, "error": str(exc)}
        (a.out/"emulator-result.json").write_text(json.dumps(result, indent=2)+"\n")
        raise
    (a.out/"emulator-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))
if __name__ == "__main__":
    main()
