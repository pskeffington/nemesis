#!/bin/bash
# Reuse only the exact known initial payload for the console prompt correction.
set -euo pipefail
cd "$(dirname "$0")/.."
old=.build/initial/nemesis-0.1.0-x86_64.iso
new=out/nemesis-0.1.0-x86_64.iso
[[ ! -e "$new" && ! -L "$new" && ! -e out/SHA256SUMS ]]
echo "8cea0352d2fbf9bf95043b2aa8568fc338ad978db6f80bb3f719153cb111b2e8  $old" | sha256sum -c -
cfg=$(mktemp .build/grub.XXXXXX)
sed -e 's/%INSTALL_DIR%/arch/g' -e 's/%ARCH%/x86_64/g' \
    -e 's/%ARCHISO_UUID%/2026-12-28-00-00-00-00/g' archiso/grub/grub.cfg >"$cfg"
grub-script-check "$cfg"
bsdtar -xOf "$old" boot/grub/grub.cfg | sed 's/systemd.gpt_auto=0/systemd.gpt_auto=0 systemd.firstboot=no/g' | cmp - "$cfg"
xorriso -no_rc -indev "$old" -outdev "$new" -boot_image any replay \
    -map "$cfg" /boot/grub/grub.cfg -volume_date uuid 2026122800000000 -commit -end
bsdtar -xOf "$new" boot/grub/grub.cfg | cmp - "$cfg"
python3 scripts/verify-iso.py "$new"
(cd out && sha256sum nemesis-0.1.0-x86_64.iso >SHA256SUMS)
