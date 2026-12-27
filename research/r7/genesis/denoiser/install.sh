#!/usr/bin/env bash
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
U='https://github.com/RenderKit/oidn/releases/download/v2.5.1/oidn-2.5.1.x86_64.linux.tar.gz'
SHA='743c3e2aff8c220d5d70fe6cb970fb3d36f2702d2693c61d1d148e404cf37cd6'
curl -fL --retry 2 "$U" -o "$D/oidn.tar.gz"
echo "$SHA  $D/oidn.tar.gz" | sha256sum -c -
tar -xzf "$D/oidn.tar.gz" -C "$D"
"$D/oidn-2.5.1.x86_64.linux/bin/oidnDenoise" --help
