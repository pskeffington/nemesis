#!/bin/bash
# Only for trusted local worktrees created by development.sh.
set -euo pipefail
umask 077
[[ $# = 1 && $EUID != 0 ]]
root=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
[[ -f out/revision && ! -e .build/arch-root/audit && ! -e .build/payload.jsonl ]]
[[ $(cat out/revision) == "$(git rev-parse HEAD)" ]]
python3 scripts/verify-iso.py out/*.iso
# Compare the entire EROFS byte stream with the media before extracting it.
bsdtar -xOf out/*.iso arch/x86_64/airootfs.erofs | cmp - .build/arch-root/work/iso/arch/x86_64/airootfs.erofs
bash scripts/isolated.sh fsck.erofs --extract=/audit --preserve --xattrs /work/iso/arch/x86_64/airootfs.erofs
bash scripts/isolated.sh python3 - /audit <"$root/scripts/payload.py" >.build/payload.jsonl
