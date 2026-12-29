#!/usr/bin/env bash
# shellcheck disable=SC2034
iso_name="nemesis"
iso_label="NEMESIS_DEV"
iso_publisher="NEMESIS contributors"
iso_application="NEMESIS workstation development"
iso_version="0.2.0"
install_dir="arch"
arch="x86_64"
buildmodes=('iso')
bootmodes=('uefi.grub')
pacman_conf="pacman.conf"
airootfs_image_type="erofs"
airootfs_image_tool_options=('-zlzma,109' -E 'ztailpacking' '--exclude-path=var/cache/ldconfig/aux-cache' '--workers=2' '-T1798416000' '--all-time')
file_permissions=()
