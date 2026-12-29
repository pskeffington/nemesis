#!/bin/bash
# Repeat only Archiso 92's final xorriso step in an existing disposable builder.
set -euo pipefail
[[ $# == 1 && $EUID != 0 ]]
root=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
[[ $(cat out/revision) == "$(git rev-parse HEAD)" ]]
[[ ! -e out/repack && ! -L out/repack ]]
(cd out && sha256sum -c SHA256SUMS)
mkdir out/repack
bash scripts/isolated.sh bash -s -- -no_rc -as mkisofs \
    -iso-level 3 -full-iso9660-filenames -joliet -joliet-long -rational-rock \
    -volid NEMESIS_DEV -appid 'NEMESIS workstation development' \
    -publisher 'NEMESIS contributors' -preparer 'prepared by mkarchiso' \
    -partition_offset 16 -append_partition 2 C12A7328-F81F-11D2-BA4B-00A0C93EC93B /work/efiboot.img \
    -appended_part_as_gpt -eltorito-alt-boot -e '--interval:appended_partition_2:all::' \
    -no-emul-boot -eltorito-catalog EFI/boot.cat -no-pad \
    -output /output/repack/nemesis-0.2.0-x86_64.iso /work/iso/ \
    < <(echo 'export SOURCE_DATE_EPOCH=1798416000'; cat "$root/scripts/iso-dates.sh")
python3 scripts/verify-iso.py out/repack/*.iso
(cd out/repack && sha256sum ./*.iso >SHA256SUMS && sha256sum -c SHA256SUMS)
