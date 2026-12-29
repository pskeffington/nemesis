#!/bin/bash
# No host root, home, disk device or container engine socket inside the builder.
set -euo pipefail
export PATH=/usr/bin
cd "$(dirname "$0")/.."
[[ $EUID != 0 && ! -L .build && ! -L out ]]
for dir in .build/arch-root .build/source; do [[ -d $dir && ! -L $dir ]]; done
mkdir -p out
exec unshare --map-auto --map-root-user --mount --pid --fork --mount-proc \
    bwrap --die-with-parent --unshare-pid --unshare-ipc --unshare-uts \
    --bind "$PWD/.build/arch-root" / --dev /dev --proc /proc --ro-bind /sys /sys \
    --tmpfs /tmp --tmpfs /run --ro-bind /etc/resolv.conf /etc/resolv.conf \
    --ro-bind "$PWD/.build/source" /source --bind "$PWD/out" /output \
    --clearenv --setenv PATH /usr/bin --setenv HOME /root --setenv LANG C.UTF-8 \
    --cap-add ALL --chdir /source "$@"
