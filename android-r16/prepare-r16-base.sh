#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$HERE")"
SDK="${ANDROID_HOME:-$ROOT/sdk}"
BT="${BUILD_TOOLS:-$SDK/build-tools/35.0.0}"
PLAT="${ANDROID_PLATFORM:-$SDK/platforms/android-35/android.jar}"
OUT="$HERE/out"
mkdir -p "$OUT"
rm -rf "$OUT/classes" "$OUT/dex"; mkdir -p "$OUT/classes" "$OUT/dex"
# All authored scene assets are appended in final packaging after the render freeze.
"$BT/aapt2" compile --dir "$HERE/res" -o "$OUT/res.zip"
"$BT/aapt2" link -I "$PLAT" --manifest "$HERE/AndroidManifest.xml" -o "$OUT/resources.apk" "$OUT/res.zip"
if command -v javac >/dev/null; then
 javac --release 8 -classpath "$PLAT" -d "$OUT/classes" $(find "$HERE/src" -name '*.java')
else
 ECJ="$HERE/ecj.jar"
 echo "05cc22a24e7982970f63a405fc6c820bc80b806f27f3c5a6236fc475f8f7152b  $ECJ" | sha256sum -c
 java -jar "$ECJ" -8 -proc:none -classpath "$PLAT" -d "$OUT/classes" $(find "$HERE/src" -name '*.java')
fi
"$BT/d8" --min-api 24 --lib "$PLAT" --output "$OUT/dex" $(find "$OUT/classes" -name '*.class')
cp "$OUT/resources.apk" "$OUT/base-unsigned.apk"
(cd "$OUT/dex"; zip -q "$OUT/base-unsigned.apk" classes.dex)
sha256sum "$OUT/base-unsigned.apk"
