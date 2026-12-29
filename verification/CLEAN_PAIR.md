# Corrected Plasma image validation

Codex owns this G02 development experiment for the single workstation.
The operator requested two fresh builds, whole-image comparison, graphical
and offline VM boots and investigation of the serial and SBAT findings.
No physical testing. Baseline and ISO source
`61b1d9a14bb41eee83e9cc86bf830e1b2658ee3c`. The diagnostics in this
report run outside the image. They do not change either input tree.

## Procedure and boundaries

Create separate detached worktrees under `.build/plasma-LETTER` at that
commit. Run the following as the unprivileged operator in each clean tree.

```sh
bash scripts/development.sh
(cd out && sha256sum -c SHA256SUMS)
python3 scripts/verify-iso.py out/*.iso
```

The signed snapshot is dated 2026-12-28. Each builder has independent
downloads, package cache, keyring, stage, install tree and output.
Keep logs, console captures, inventories and images local. Stop a failed
build and preserve its tree. D stopped during package retrieval after
Arch archive low-speed timeouts, before package installation into the
live root. Its output is excluded. E started with a fresh checkout.

From the repository root for each successful tree, with the corresponding
letter in `n`, run the following independent checks. A failed SBAT audit
blocks physical testing. Diskless virtual boot checks use standard OVMF
without Secure Boot acceptance, Q35 TCG, two vCPUs, 4096 MiB RAM,
virtio graphics, no network adapter and QEMU 11.2.0.

```sh
tree=.build/plasma-$n
bash scripts/inventory.sh "$tree"
python3 scripts/audit_sbat.py "$tree"/out/*.iso "$tree/.build/arch-root" ".build/$n.log"
python3 scripts/boot-test.py "$tree"/out/*.iso
python3 scripts/offline-test.py "$tree"/out/*.iso --diagnose
```

Rollback consists of stopping the disposable guests and retaining earlier
images. No host service changes or media writes are involved. The original
0.2.0 artifacts described in [the first experiment](PLASMA.md) remain intact.

## Complete ISO comparison

C and E each exited 0 for build, checksum, structural verification and
inventory. Each ISO contains the locked 598 packages. The two original
1,282,367,488-byte images remain in their respective worktrees.

```sh
python3 scripts/compare-builds.py .build/plasma-c .build/plasma-c/.build/payload.jsonl .build/plasma-e .build/plasma-e/.build/payload.jsonl
cmp .build/plasma-{c,e}/out/*.iso
cmp -l .build/plasma-{c,e}/out/*.iso
```

**FAIL** for clean ISO identity at 61b1d9a. Comparison and cmp exited 1.
[Full hashes and component evidence](clean-pair.json) show identical
169,497-entry inventories, EROFS, kernel, initramfs, GRUB configuration,
x64 loader and package manifest. The 768 different bytes span positions
32,947 through 159,886. The first pair falls in the ISO primary volume
descriptor root directory recording time. Its minute and second fields
encode 21:43:50 versus 21:45:44 UTC. The volume creation times were already
fixed. The previous linker auxiliary cache discrepancy did not recur.

**PASS** for final packaging from the two retained trees. At 904bfce the
builder passes `--set_all_file_dates` using the UTC source epoch to xorriso.
Each `bash scripts/recheck-iso.sh .build/plasma-LETTER` exited 0. This repeats
only the Archiso 92 final mastering command with the same wrapper logic.
Both outputs passed structural and checksum checks. Independent review
confirmed both digests and the byte comparison.

```sh
cmp .build/plasma-{c,e}/out/repack/*.iso
cmp -i 163840 .build/plasma-c/out/{,repack/}*.iso
sha256sum -c out/nemesis-0.2.0-61b1d9a-fixed-dates-x86_64.iso.sha256
```

All three exited 0. The shared digest is
`c3a27795fc5d777c9e02e5150ce0e7e47587ab801553b4484749bd9618d2b11b`.
The second comparison checks every byte beyond the metadata area against
the original C image. Full clean-build acceptance with the new wrapper
remains **BLOCKED** pending a new pair from the updated revision.

## SBAT

**FAIL** on both builds. The audit at 33c4671 returned 1 on each. Archiso
92 passes the builder's /usr/share/grub/sbat.csv to grub-mkstandalone
for both EFI architectures. The signed grub 2:2.16-1 package CSV, extracted
builder CSV and embedded .sbat sections all have global grub generation 4.
Both El Torito loader files match their ISO-tree counterparts. The tool
reports build-time generation 6 on both invocations. The mismatch is
internal to this packaged input. No local generation was substituted.
Require a reviewed signed package with consistent metadata and separate
Secure Boot validation before physical testing. Ordinary OVMF boot gives
no evidence of acceptance under a particular revocation policy.

## Virtual boots and serial device investigation

The graphical test checks KWin and Plasma Shell over D-Bus and an enabled
Wayland output. Offline testing selects the second GRUB entry and types
read-only probes at tty1. The repack uses the same commands against
`out/nemesis-0.2.0-61b1d9a-fixed-dates-x86_64.iso` once per mode because
both repacks are byte identical. Times are guest monotonic seconds under
overlapping software emulation. They cannot predict physical performance.

| Image | Plasma marker (s) | Graphical serial getty | Offline device active (s) | Offline getty active (s) |
| --- | ---: | --- | ---: | ---: |
| C | 307.45 | Started | 117.93 | 202.12 |
| E | 311.34 | Dependency timeout | 115.80 | 194.10 |
| Fixed dates | 304.62 | Dependency timeout | 104.41 | 215.71 |

**PASS** for all six mode checks, exit 0 each. All three private offline
console captures showed the live user's prompt, four inactive services
(NetworkManager, networkd, chronyd and timesyncd), zero listed failed units,
a nonzero serial I/O port and an active getty. No external connectivity or
interactive desktop validation was attempted.

**FAIL** for reliable serial login. In two graphical logs systemd timed out
waiting for /dev/ttyS0, then dropped the serial getty job. The packaged
serial-getty@.service binds to and orders after dev-%i.device. Kernel serial
output continued through both readiness markers. In the three offline
guests udev trigger completion was at 41–47 seconds, long before the device
units became active. This supports delayed device discovery under emulation.
It does not establish which worker or resource delayed the failed boots.
The successful offline device times are measured from boot, distinct from
the duration of systemd's device wait. Linker cache rebuilds also finished
late (191–211 seconds), with no demonstrated causal link. No timeout was
extended and no getty was disabled. Next capture time-aligned systemd and
udev events on a failing graphical run under controlled VM load.

## Handoff

The read-only reviewer checked the diagnostics and then independently
confirmed the packaging result. Local validation passed 27 tests with
`bash scripts/validate.sh` and the isolated ShellCheck run exited 0.
Keep physical testing on hold pending resolution of both defects, a
fresh complete build pair at the updated revision and existing hardware
and recovery prerequisites. No publication or host deployment.
