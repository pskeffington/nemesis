#!/bin/bash
# Installed only inside the temporary builder, ahead of the real xorriso.
set -euo pipefail
[[ $1 == -no_rc && $2 == -as && $3 == mkisofs ]]
stamp=$(date -u -d "@${SOURCE_DATE_EPOCH:?}" +%Y%m%d%H%M%S00)
shift 3
exec /usr/bin/xorriso -no_rc -as mkisofs --set_all_file_dates "$stamp" "$@"
