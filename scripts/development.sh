#!/bin/bash
# Run from a reviewed, clean checkout. Never invoke with sudo.
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
[[ $EUID != 0 && ! -e .build && ! -L .build && ! -e out && ! -L out ]]
[[ -z $(git status --porcelain) ]]
bash scripts/validate.sh
mkdir -p .build/source out
umask 022
git rev-parse HEAD >out/revision
git archive HEAD archiso scripts services profiles packages | tar -xf - -C .build/source
bash scripts/bootstrap.sh
bash scripts/unpack.sh
bash scripts/isolated.sh bash scripts/init-builder.sh
bash scripts/isolated.sh bash scripts/build-iso.sh
