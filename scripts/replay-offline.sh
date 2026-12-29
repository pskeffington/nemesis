#!/bin/bash
# Re-test a menu-only change on the verified, unmodified first Plasma ISO.
set -euo pipefail
cd "$(dirname "$0")/.."
old=out/nemesis-0.2.0-x86_64.iso
new=.build/offline-test.iso
[[ $EUID != 0 && ! -e "$new" && ! -L "$new" ]]
echo "25f9f7f2fff953bd742e3df63de5c5ec805618ab5b708a29d4423297832f94bd  $old" | sha256sum -c -
cfg=$(mktemp .build/offline.XXXXXX)
sed -e 's/%INSTALL_DIR%/arch/g' -e 's/%ARCH%/x86_64/g' \
    -e 's/%ARCHISO_UUID%/2026-12-28-00-00-00-00/g' archiso/grub/grub.cfg >"$cfg"
grub-script-check "$cfg"
bsdtar -xOf "$old" boot/grub/grub.cfg | cmp - <(sed -E 's/ systemd.mask=systemd-[^ ]+//g' "$cfg")
xorriso -no_rc -indev "$old" -outdev "$new" -boot_image any replay \
    -map "$cfg" /boot/grub/grub.cfg -volume_date uuid 2026122800000000 -commit -end
bsdtar -xOf "$new" boot/grub/grub.cfg | cmp - "$cfg"
python3 scripts/verify-iso.py "$new"
sha256sum "$new"
