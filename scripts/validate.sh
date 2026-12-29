#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
for script in scripts/*.sh archiso/profiledef.sh archiso/airootfs/etc/profile.d/nemesis.sh archiso/airootfs/usr/local/lib/nemesis/check-desktop; do bash -n "$script"; done
python3 -m unittest discover -s tests -v
[[ $(python3 scripts/workstation.py) == workstation ]]
if command -v grub-script-check >/dev/null; then grub-script-check archiso/grub/grub.cfg; fi
