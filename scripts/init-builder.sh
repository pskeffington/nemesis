#!/bin/bash
set -euo pipefail
systemd-sysusers
ldconfig
update-ca-trust
pacman-key --init
pacman-key --populate archlinux
pacman -Qp /var/cache/pacman/pkg/archiso-*.pkg.tar.zst
