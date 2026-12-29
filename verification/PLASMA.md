# Plasma development validation • 2026-12-29 UTC

Owner Codex. Operator authorization for two isolated rootless builds and
diskless network-disabled QEMU tests. Starting source 03c187d5c6624236a97c030f7a1d24abb8499320.
Candidate 063e02b694c2b14d794ebc809a0af77055f2b741. Independent read-only
source review passed before execution. Private worktrees, logs and ISO files
remain ignored. See [the comparison](plasma-comparison.json) for digests and
[the procedure](../docs/REPRODUCIBILITY.md) for reproduction.

## Build and boot

- Two detached clean Git worktrees at the same candidate, separate signed Arch
  downloads and roots. Both `bash scripts/development.sh` runs exited 0.
  Both `python3 scripts/verify-iso.py out/nemesis-0.2.0-x86_64.iso` runs exited 0.
  Identical 598-package inventories and resolved inputs. Both images are
  1282387968 bytes. The main out directory has the first image and its
  .iso.sha256 file. The preexisting SHA256SUMS belongs to 0.1.0.
- Both `python3 scripts/boot-test.py out/nemesis-0.2.0-x86_64.iso` runs exited 0.
  Q35 TCG, OVMF, virtio graphics, two virtual CPUs, 4096 MiB, no NIC or disk.
  Both guests printed NEMESIS_UEFI_LIVE_READY then NEMESIS_PLASMA_WAYLAND_READY
  after KWin and Plasma Shell D-Bus pings and an enabled Wayland output.
  The guest marker times 388.10 and 393.14 seconds are observations under
  concurrent emulation and compression. No workstation performance inference.
- **Defect**. Both serial console logs report a ttyS0 device timeout and a
  failed serial getty dependency. The kernel console continued to transmit
  both markers. tty1 and the serial getty are separate. Investigate guest
  device discovery and slow linker cache generation before release. In the private build logs .build/a.log and .build/b.log, grub-mkstandalone
  reported SBAT level 4 in sbat.csv against build-time level 6. No Secure Boot certification.
- G04 remains open. Two service probes cannot establish three cold starts,
  four-workspace behavior, credential prompts, input, clipboard or suspend.
  No graphical desktop functionality on physical hardware was tested.

## Reproducibility

The initial ISO comparison returned 1. Kernel, EFI loader, EFI image, GRUB
configuration, initramfs and package list matched. Embedded EROFS digests
differed. Both fsck.erofs extractions with ownership, modes and xattrs exited
0. Both `python3 scripts/payload.py /audit` runs inside the disposable builders
exited 0. Of 169498 entries each, only the file digest of
`var/cache/ldconfig/aux-cache` differed. The original ISO hashes remain distinct.
The correction excludes exactly this generated cache and fixes timestamp and
worker settings. An isolated fixture retained a sibling file while excluding
the target. Repacking reuses the original install trees. It is not a new
clean ISO build or a substitute for the G08 two-build comparison.

At 55bc866, both `bash scripts/recheck-erofs.sh .build/plasma-a` and
the equivalent command for plasma-b exited 0, including filesystem checks.
`cmp .build/plasma-{a,b}/out/recheck.erofs` exited 0. Both SHA-256 values
were `8751b00681d2d92cd0cfa4d3ce5e792a28baf766d100b5cd75110ca8b14ef978`.

## Offline console

The initial harness expected a GRUB message absent on manual selection.
After checking the selected menu item instead, the original A image failed
the offline service check. NetworkManager and Chrony were masked but
systemd-networkd started. The corrected menu masks networkd and its
activation sockets plus timesyncd for this entry only. The normal entry
is unchanged. No guest had a NIC, so traffic isolation remains untested.

`bash scripts/replay-offline.sh` exited 0 after replacing only the GRUB
configuration on a copy of A and rechecking the image. SHA-256 of
`.build/offline-test.iso` is
`1a1c2085695500787e7f062899303ce2b1cb308b29db0029e32d647951d093b8`.
This derivative still contains the original EROFS.

`python3 scripts/offline-test.py .build/offline-test.iso` exited 0. The
private console capture showed the nemesis shell prompt. Serial output
reached multi-user mode without monitored network manager, time service
or desktop probe starts. No full guest journal was captured. A verified
copy is in `out/nemesis-0.2.0-offline-fix-x86_64.iso`. Only the fallback
entry was exercised on this copy. The 22 repository tests and isolated
ShellCheck run exited 0.

## Security, recovery and next actions

Independent design review identified missing recovery tests, which were added
to [G07](../docs/G07_BROKER_REVIEW.md). No broker or key material provisioned.
Both package checks in `bash scripts/check-adsb.sh` exited 0. The
[ADS-B review](../docs/ADSB_PROVENANCE.md) retains the tar1090 hold.
See [G09 prerequisites](../docs/HARDWARE_ACCEPTANCE.md). No installation,
physical boot, firmware change, storage modification or remote release.
