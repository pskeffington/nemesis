# Optional ADS-B profile review • 2026-12-29

No software, remote scripts, maps, aircraft databases or feeds were installed.
The snapshot in archiso/pacman.conf is the only candidate package source.

| Input | Evidence | Disposition |
|---|---|---|
| [dump1090_rs](https://archlinux.org/packages/extra/x86_64/dump1090_rs/) | Arch extra 0.8.1-2, GPL-2.0-only, package metadata advertises signature and SHA256. [Upstream](https://github.com/rsadsb/dump1090_rs) | Candidate decoder only. Verify the actual package signature at acquisition. |
| soapyrtlsdr | Arch extra 0.3.4-2, [MIT driver](https://github.com/pothosware/SoapyRTLSDR), optional RTL-SDR input for the above decoder | Hardware validation and driver coexistence pending. |
| [tar1090](https://github.com/wiedehopf/tar1090/tree/8cb3834f0c5140b54810dac7d2cee5ee66e83d6e) | Upstream revision observed with GitHub verification false. [Top-level GPL v2 or later](https://github.com/wiedehopf/tar1090/blob/8cb3834f0c5140b54810dac7d2cee5ee66e83d6e/LICENSE) and [MIT flag assets](https://github.com/wiedehopf/tar1090/blob/8cb3834f0c5140b54810dac7d2cee5ee66e83d6e/html/flags/LICENSE). No package found in the approved snapshot. | HOLD. A revision identifier is insufficient provenance. Require trusted source verification, dependency and asset notices, packaging review and an update owner. |

Snapshot SHA256 values from pacman -Sp metadata, without executing either package

- dump1090_rs `5739b5adbb94aff006ec7a364972ac5032e662b32b93a6f5121d5dc6ffe8885c`
- soapyrtlsdr `50670424aeb9b8f8cd75feb5085dd4e3d6db7a55d0b070410849c4a395258a60`

The [tar1090 interface](https://github.com/wiedehopf/tar1090) expects an existing
readsb or dump1090-fa installation. Compatibility with the Rust decoder is
unproven. Before inclusion, replay synthetic aircraft and receiver JSON in an
offline test, reject malformed or oversized decoder data, isolate the unprivileged service with only its receiver device, verify field units and staleness handling, inspect bundled web
assets and third-party calls, and require loopback-only access by default.
Disable external feeds and location disclosure by design. Preserve applicable
source and notice obligations. Keep radio software outside the base manifest.

## Acquisition result

Verified both exact package files and detached signatures from the dated
extra repository. SHA256 checks and `pacman-key --verify FILE.sig FILE`
returned 0. Both signatures used the Arch key fingerprint
`4C13F5553C2D87AD23220A073EC2E354F61AC9F6`. Inspected package member names
without executing code. No feed, receiver or server was started. This closes
the package acquisition check only. tar1090 remains excluded.
