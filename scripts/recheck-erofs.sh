#!/bin/bash
# Compare only the packing step of previously completed clean builds.
set -euo pipefail
[[ $# = 1 ]]
root=$(cd "$(dirname "$0")/.." && pwd)
cd "$1"
[[ ! -e out/recheck.erofs && ! -L out/recheck.erofs ]]
[[ -f .build/arch-root/work/x86_64/airootfs/var/cache/ldconfig/aux-cache ]]
airootfs_image_tool_options=()
# shellcheck source=/dev/null
source "$root/archiso/profiledef.sh"
bash scripts/isolated.sh mkfs.erofs -U 00000000-0000-0000-0000-000000000000 \
    "${airootfs_image_tool_options[@]}" -- /output/recheck.erofs /work/x86_64/airootfs
bash scripts/isolated.sh fsck.erofs /output/recheck.erofs
sha256sum out/recheck.erofs
