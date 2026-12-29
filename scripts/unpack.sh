#!/bin/bash
set -euo pipefail
export PATH=/usr/bin
cd "$(dirname "$0")/.."
root=$PWD/.build/arch-root
[[ $EUID != 0 && ! -e "$root/usr" ]]
cd "$root"
unshare --map-auto --map-root-user --mount --pid --fork --mount-proc bash -eu <<'INNER'
for pkg in var/cache/pacman/pkg/filesystem-*.pkg.tar.zst var/cache/pacman/pkg/*.pkg.tar.zst; do
    bsdtar -xpf "$pkg" --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE --exclude .INSTALL
done
INNER
