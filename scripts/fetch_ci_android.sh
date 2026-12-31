#!/usr/bin/env bash
# Official SDK revisions and maven dependency pinned in BUILD-DEPENDENCIES.txt.
set -euo pipefail
DEST="${1:?Supply an empty download directory}"
mkdir -p "$DEST"
cd "$DEST"
curl --fail --location --retry 3 https://dl.google.com/android/repository/platform-35_r02.zip -o platform.zip
curl --fail --location --retry 3 https://dl.google.com/android/repository/build-tools_r35_linux.zip -o build-tools.zip
curl --fail --location --retry 3 https://repo.maven.apache.org/maven2/org/json/json/20240303/json-20240303.jar -o json.jar
echo '0bb560a90a7a2cbd0dd8348224d518b638fe7949  platform.zip' | sha1sum -c
echo '2cfaa0bbb2336e9ec18ed3ecea84fa2e2af607bc  build-tools.zip' | sha1sum -c
echo '3cf6cd6892e32e2b4c1c39e0f52f5248a2f5b37646fdfbb79a66b46b618414ed  json.jar' | sha256sum -c
mkdir -p sdk/platforms sdk/build-tools
unzip -q platform.zip -d sdk/platforms
unzip -q build-tools.zip -d sdk/build-tools
mv sdk/build-tools/android-15 sdk/build-tools/35.0.0
