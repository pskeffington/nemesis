#!/bin/bash
# Run only inside the disposable builder.
set -euo pipefail
[[ $# == 0 && $PWD == /source && -d /output && ! -e /stage && ! -e /work ]]
if compgen -G '/output/*.iso' >/dev/null; then exit 1; fi
export SOURCE_DATE_EPOCH=1798416000
python3 scripts/workstation.py --resolve --stage /stage >/output/resolved.txt
mkarchiso -v -w /work -o /output /stage
cd /output
sha256sum nemesis-0.1.0-x86_64.iso >SHA256SUMS
sha256sum -c SHA256SUMS
