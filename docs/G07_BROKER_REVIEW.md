# G07 Pi-assisted unlock review

**HOLD** for implementation. This is an architecture and recovery review.
This proposal adds no broker client, credentials, keyslots or host provisioning.
The Pi is a separate trust domain. A USB keyboard is an input path for local
unlock, not a stored recovery secret. Preserve both local input and a verified
independent unlock method. Keep an operator-held recovery copy offline.

## Decision boundary

Protect against an unavailable or impersonated Pi, a stolen powered-off
workstation, compromised LAN or DNS, replayed authorization, compromised
broker storage and loss of the operator's normal input path. Treat the
network as hostile. A compromised, unlocked endpoint is outside the
guarantees of a preboot scheme. Network presence alone must never grant access.

Prefer an existing reviewed enrollment mechanism over custom cryptography.
Before selecting one, demonstrate hardware-backed client identity, authenticated
server identity anchored independently of DNS, operator-approved release policy,
freshness, revocation and boot integrity. Do not embed a reusable unlock secret
in the initramfs, live image or repository. Neither Pi possession nor copying
the boot volume should suffice for release. Require a security review of the
exact software, key custody, measured-boot assumptions and recovery policy.
G00 reported Secure Boot disabled. No attestation trust chain is established.

## Recovery acceptance on a disposable fixture only

| Scenario | Required observation |
|---|---|
| Valid client and server | Correct volume only, explicit authorization event without secret material |
| Pi, DNS, network or time unavailable | Offer immediate local escape. Measure elapsed time to automatic local fallback against a preapproved maximum even if no packets arrive |
| Wrong identity, revoked client, stale response or invalid trust | Remote release denied, visible reason, local recovery available |
| Boot image copied or modified | No unattended release |
| Broker lost and recovery media replaced | Independently restore configuration and sample dataset, verify both digests |
| Broker compromised | Revoke old trust independently, confirm old releases fail and verify local recovery before any re-enrollment |
| Update failure | Known-good boot and independent local unlock still work |

A future test requires a disposable encrypted fixture and separate authorization.
Stop on any key material in logs, unbounded wait, failed local input, failed
restore or weaker access policy. Revert only the fixture to its verified pre-test
state and repeat recovery before considering deployment. Never retire an existing
unlock method as part of this test. No physical key changes are authorized.

Reference semantics for [recovery keys](https://man.archlinux.org/man/systemd-cryptenroll.1.en)
and [unlock options](https://man.archlinux.org/man/crypttab.5.en) do not by
themselves establish network trust or validate a broker.
