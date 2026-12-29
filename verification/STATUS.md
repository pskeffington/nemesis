# NEMESIS engineering status • 2026-12-29 UTC

Owner Codex, local branch codex/workstation-baseline from origin/main
6a48482779c1608a7cb500a69cb3ff1be9244626. No push, release or deployment.
Separate operator approval covered the isolated development build and diskless,
network-disabled virtual test. The operator archives supplied the G01 evidence.

| Gate | Change and result |
|---|---|
| G00 | Existing accepted inventory preserved. |
| G01 | efdc0ce0f34cbe110067975e88382a2bd98da806. Independent review reproduced the two archive checks, coverage and redaction. PASS for inventory. See g01.json. |
| G02 | e88a16b3fadec93f1786f2ed9ef6488544d8a717. Single selector, manifest, profile, services, tests and CI migration. Local resolution PASS with 162 locked packages. Hosted CI pending. |
| G02 build | dffb9e2ff20dd0d5cbf6ddb05c30515f4e71f583. Rootless Archiso namespace correction and media checks. Candidate reached interactive initial setup. |
| Independent tooling | e5f99f363cca301b449c81e08fcf022a023435ba. Offline provisioning, media regression tests and G03 evaluator. Synthetic tests only. |
| Development ISO | faf61e39cf524eb1ce39735be656a119e93390fa. Live-only firstboot correction applied to both GRUB entries. See boot evidence below. |

## Reproduction ledger

- `python3 scripts/baseline.py "$HOME" | diff -u verification/g01.json -` exited 0. Initial historical suite 25 tests passed before migration.
- `bash scripts/validate.sh` exited 0. Current suite 13 tests. ShellCheck 0.12.0 against scripts/*.sh and archiso/profiledef.sh in isolated tooling exited 0.
- OCI image policy denied the initial pull. Policy unchanged. Unprivileged UID mapping, signed Arch snapshot 2026-12-28, Archiso 92-1, arch-install-scripts 32-1. Bootstrap switched to download-only after an unsupported option. The first pacstrap run failed on a sysfs mount. The successful build selected the packaged unshare setup inside the existing mapped namespace.
- `bash scripts/bootstrap.sh`, `bash scripts/unpack.sh`, `bash scripts/isolated.sh bash scripts/init-builder.sh` and `bash scripts/isolated.sh bash scripts/build-iso.sh` describe the final sequence. Bootstrap, key initialization, package resolution and assembly succeeded individually. The source was staged incrementally. A clean invocation of the combined driver remains to be independently reproduced.
- Initial SHA256 `8cea0352d2fbf9bf95043b2aa8568fc338ad978db6f80bb3f719153cb111b2e8`. Independent QA confirmed digest, UEFI catalog and staged build inputs. The first optical checker expected all uppercase EFI names. After accepting the actual case and rejecting ambiguity, validation passed.
- `bash scripts/repack-console.sh` exited 0 using the retained initial ISO under .build/initial. The revised medium reused its signed-package payload. Kernel, initramfs, EFI executable and embedded filesystem digest matched the original. The current source includes the corresponding boot setting for future clean builds.
- `python3 scripts/verify-iso.py out/nemesis-0.1.0-x86_64.iso` exited 0. Valid UEFI El Torito catalog, boot files, EROFS SHA512 and complete package/version comparison. No physical disk or host service changes.
- Build warnings concerned /dev staging permissions, an issue.pacnew file, cp fallback for missing pv and missing optional device firmware. Do not deploy this console prototype on physical hardware. No firmware was extracted.

## Limits and next pass

Keep Git history for rollback. Preserve the input and candidate images locally.
No hosted CI run, desktop login, independent clean rebuild, interactive offline
recovery, broker, private lab, firmware compatibility or physical deployment
acceptance. ADS-B and tar1090 remain outside the signed package set pending
provenance review. Confirm CI when separately authorized and collect controlled
G03 comparisons only on approved configurations. G04–G09 remain gated.

## Boot evidence

The first diskless QEMU TCG run reached systemd and waited on a timezone question.
The validator exited 1 at timeout. No unattended readiness was claimed for it.
The corrected medium is `out/nemesis-0.1.0-x86_64.iso`, 481296384 bytes.
SHA256 `5094f143633129c9c0ee8ac2350b6806a5eb66337dd7e6ef862b3c2f38228c74`.
`(cd out && sha256sum -c SHA256SUMS)` exited 0. Serial captures stay under
ignored .build because guest-generated machine identifiers are private.

`python3 scripts/boot-test.py out/nemesis-0.1.0-x86_64.iso` exited 0 on
the corrected image. Q35, OVMF, TCG, 2 vCPU, 2048 MiB, optical boot only,
no NIC or input. The guest mounted its live filesystem, completed initial
setup without a question, started tty1, emitted NEMESIS_UEFI_LIVE_READY
and reached multi-user.target. The harness terminated its guest. PASS for
unattended UEFI console startup only. No host reboot.
