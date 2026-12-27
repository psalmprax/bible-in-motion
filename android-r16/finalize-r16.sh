#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$HERE")"
SDK="${ANDROID_HOME:-$ROOT/sdk}"
BT="${BUILD_TOOLS:-$SDK/build-tools/35.0.0}"
OUT="$HERE/out"
WEB="${BIBLE_WEB:?Set BIBLE_WEB to the frozen R16 real-view directory}"
test -f "$OUT/base-unsigned.apk"
test -f "$WEB/moments.html"
test -f "$WEB/moments.json"
test -f "$WEB/films/genesis-creation-r15.mp4"
mkdir -p "$OUT/assets"
rm -rf "$OUT/assets/web"
cp -a "$WEB" "$OUT/assets/web"
# R16 source is web-native; the existing Android bridge overlay adds only
# offline font/voice/share/resume/transport integration to index and app.js.
if ! test -f "$OUT/assets/web/native-host.js"; then
 python3 "$HERE/web-overlay/patch_web.py" "$OUT/assets/web"
else
 echo "Source already contains Android host integration; refusing ambiguous double-patch." >&2
 exit 2
fi
python3 "$HERE/make_native_index.py" "$OUT/assets/web"
cp "$HERE/native-film-index.json" "$OUT/assets/web/"
python3 "$HERE/append_web_assets.py" "$OUT/base-unsigned.apk" "$OUT/unsigned.apk" "$OUT/assets/web"
"$BT/zipalign" -f -p 4 "$OUT/unsigned.apk" "$OUT/aligned.apk"
KEY="${BIBLE_DEBUG_KEY:-$HERE/bible-preview-r16-debug.keystore}"
if ! test -f "$KEY"; then keytool -genkeypair -keystore "$KEY" -storepass android -keypass android -alias androiddebugkey -dname "CN=Android Debug,O=Bible in Motion R16 Preview,C=DE" -keyalg RSA -keysize 2048 -validity 3650 -storetype JKS >/dev/null; chmod 600 "$KEY"; fi
APK="${BIBLE_APK:-$HERE/Bible-in-Motion-R16-All-Scenes-Cinema-preview.apk}"
"$BT/apksigner" sign --ks "$KEY" --ks-key-alias androiddebugkey --ks-pass pass:android --key-pass pass:android --out "$APK" "$OUT/aligned.apk"
"$BT/apksigner" verify --verbose --print-certs "$APK" > "$HERE/signature-r16.txt"
"$BT/zipalign" -c -v 4 "$APK" > "$HERE/zipalign-r16.txt"
"$BT/aapt2" dump badging "$APK" > "$HERE/apk-badging-r16.txt"
"$BT/aapt2" dump xmltree --file AndroidManifest.xml "$APK" > "$HERE/manifest-r16.txt"
sha256sum "$APK"
