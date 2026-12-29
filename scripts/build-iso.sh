#!/bin/bash
# Run only inside the disposable builder.
set -euo pipefail
umask 022
[[ $# == 0 && $PWD == /source && -d /output && ! -e /stage && ! -e /work ]]
if compgen -G '/output/*.iso' >/dev/null; then exit 1; fi
# Already mapped by unshare. Select pacstrap's device-safe namespace
# setup without recursively mapping the same subordinate IDs.
grep -qx '  setup=chroot_setup' /usr/bin/pacstrap
grep -qx 'unshare_setup() {' /usr/bin/pacstrap
mkdir /run/tools
install -m 755 scripts/iso-dates.sh /run/tools/xorriso
sed 's/^  setup=chroot_setup$/  setup=unshare_setup/' /usr/bin/pacstrap >/run/tools/pacstrap
chmod 755 /run/tools/pacstrap
export PATH=/run/tools:/usr/bin
export SOURCE_DATE_EPOCH=1798416000
python3 scripts/workstation.py --resolve --stage /stage >/output/resolved.txt
mkarchiso -v -w /work -o /output /stage
cd /output
sha256sum nemesis-0.2.0-x86_64.iso >SHA256SUMS
sha256sum -c SHA256SUMS
