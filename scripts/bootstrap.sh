#!/bin/bash
# Initialize an empty build root in a subordinate UID namespace.
set -euo pipefail
export PATH=/usr/bin
cd "$(dirname "$0")/.."
[[ $EUID != 0 && ! -L .build ]]
mkdir -p .build
root=$PWD/.build/arch-root
mkdir "$root"
mkdir -p "$root"/{var/lib/pacman,var/cache/pacman/pkg,var/log}
unshare --map-auto --map-root-user --mount --pid --fork --mount-proc \
    pacman --config "$PWD/archiso/pacman.conf" --root "$root" \
    --dbpath "$root/var/lib/pacman" --cachedir "$root/var/cache/pacman/pkg" \
    --logfile "$root/var/log/pacman.log" --gpgdir /etc/pacman.d/gnupg \
    --noconfirm -Syw base archiso archlinux-keyring grub python
