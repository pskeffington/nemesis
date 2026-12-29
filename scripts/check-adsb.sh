#!/bin/bash
# Optional download-only audit. No package installation or script execution.
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
[[ $EUID != 0 && ! -L .build ]]
mkdir -p .build
dest=$(mktemp -d .build/adsb.XXXXXXXX)
repo=https://archive.archlinux.org/repos/2026/12/28/extra/os/x86_64
while read -r package sha; do
    file="$dest/$package-x86_64.pkg.tar.zst"
    for suffix in '' .sig; do
        curl --proto '=https' -fsS --max-time 60 "$repo/${file##*/}$suffix" -o "$file$suffix"
    done
    echo "$sha  $file" | sha256sum -c -
    pacman-key --verify "$file.sig" "$file"
done <<'PACKAGES'
dump1090_rs-0.8.1-2 5739b5adbb94aff006ec7a364972ac5032e662b32b93a6f5121d5dc6ffe8885c
soapyrtlsdr-0.3.4-2 50670424aeb9b8f8cd75feb5085dd4e3d6db7a55d0b070410849c4a395258a60
PACKAGES
