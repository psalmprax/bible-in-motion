#!/usr/bin/env bash
# Exact official Chrome for Testing build corresponding to Playwright 1.62.
set -euo pipefail
DEST="${1:?Supply an empty download directory}"
mkdir -p "$DEST"
cd "$DEST"
curl --fail --location --retry 3 'https://storage.googleapis.com/chrome-for-testing-public/151.0.7922.34/linux64/chrome-linux64.zip' -o chrome.zip
echo 'ae8736ac28bc69278551500f219fc749575648263c43ec5990749eff43b9fcf8  chrome.zip' | sha256sum -c
unzip -q chrome.zip
./chrome-linux64/chrome --version
