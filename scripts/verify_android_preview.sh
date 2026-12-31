#!/usr/bin/env bash
# Build the actual preview APK, run host-JVM tests and verify packaged assets.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ANDROID="${ANDROID_HOME:?Set ANDROID_HOME to Android SDK 35}"
PLAT="${ANDROID_PLATFORM:-$ANDROID/platforms/android-35/android.jar}"
JSON_JAR="$(realpath "${BIBLE_JSON_JAR:?Set BIBLE_JSON_JAR to pinned org.json 20240303 JAR}")"
if [[ -n "${BIBLE_CHROMIUM:-}" ]]; then BIBLE_CHROMIUM="$(realpath "$BIBLE_CHROMIUM")"; fi
if [[ -n "${BIBLE_ECJ_JAR:-}" ]]; then BIBLE_ECJ_JAR="$(realpath "$BIBLE_ECJ_JAR")"; fi
WEB="${BIBLE_WEB:-$ROOT/real-view}"
OUT="${BIBLE_CI_OUT:-$ROOT/.ci-work/android-evidence}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
export BIBLE_WEB="$(cd "$WEB" && pwd)"
export BIBLE_APK="$OUT/Bible-in-Motion-R16-Preview.apk"
WORK="$(mktemp -d "$OUT/build.XXXXXX")"
trap 'rm -rf -- "$WORK"' EXIT
export BIBLE_DEBUG_KEY="$WORK/debug-preview.keystore"
echo "3cf6cd6892e32e2b4c1c39e0f52f5248a2f5b37646fdfbb79a66b46b618414ed  $JSON_JAR" | sha256sum -c
# Historical scripts emit receipts beside their source. Run an isolated copy
# so the checked-in historical Android evidence remains immutable.
SOURCE="$ROOT/android-r16"
for name in AndroidManifest.xml res src tests web-overlay prepare-r16-base.sh finalize-r16.sh verify_r16.py browser_r16_test.py make_native_index.py append_web_assets.py native-film-index.json; do
    cp -a "$SOURCE/$name" "$WORK/"
done
cd "$WORK"
if ! command -v javac >/dev/null; then
    ECJ="${BIBLE_ECJ_JAR:?Set BIBLE_ECJ_JAR when javac is unavailable}"
    echo "05cc22a24e7982970f63a405fc6c820bc80b806f27f3c5a6236fc475f8f7152b  $ECJ" | sha256sum -c
    cp "$ECJ" "$WORK/ecj.jar"
fi
bash prepare-r16-base.sh
bash finalize-r16.sh
mkdir -p "$WORK/test-classes"
CP="$JSON_JAR:$PWD/out/classes:$PLAT"
if command -v javac >/dev/null; then
    javac --release 8 -classpath "$CP" -d "$WORK/test-classes" tests/*.java
else
    ECJ="$WORK/ecj.jar"
    echo "05cc22a24e7982970f63a405fc6c820bc80b806f27f3c5a6236fc475f8f7152b  $ECJ" | sha256sum -c
    java -jar "$ECJ" -8 -proc:none -classpath "$CP" -d "$WORK/test-classes" tests/*.java
fi
PKG=org.psalmprax.bibleinmotion
{
    java -cp "$WORK/test-classes:$CP" "$PKG.NativeBibleTest" "$PWD/out/assets"
    java -cp "$WORK/test-classes:$CP" "$PKG.NativeFilmsTest" "$PWD/out/assets/web/native-film-index.json"
    java -cp "$WORK/test-classes:$CP" "$PKG.NativeRulesTest"
    java -cp "$WORK/test-classes:$CP" "$PKG.ByteRangeTest"
} | tee "$OUT/jvm-test-results.txt"
python3 verify_r16.py "$BIBLE_APK" "$PWD/out/assets/web" "$BIBLE_WEB"
# The historical verifier records its original browser-testing context.
# This fresh receipt describes only the tests actually run by this wrapper.
python3 - <<'RECEIPT_PY'
import json
from pathlib import Path
p = Path("apk-r16-verification.json")
r = json.loads(p.read_text())
r["platform_testing"] = "Static Android executable and package, host JVM tests and complete film decode. This verifier does not execute a browser or physical Android device; see separate browser-r16-result.json if present."
p.write_text(json.dumps(r, indent=2) + "\n")
RECEIPT_PY
cp apk-r16-{verification,asset-inventory,route-inventory}.json signature-r16.txt zipalign-r16.txt apk-badging-r16.txt "$OUT/"
echo "APK verified: $BIBLE_APK (debug preview; no device validation)"
if [[ -n "${BIBLE_CHROMIUM:-}" ]]; then
    python3 browser_r16_test.py "$PWD/out/assets/web" "$OUT" --chromium "$BIBLE_CHROMIUM"
else
    echo "Android WebView bridge desktop browser smoke not requested (set BIBLE_CHROMIUM); device validation not performed."
fi
