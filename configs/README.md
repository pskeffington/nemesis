# Site provisioning boundary

Run `python3 scripts/lab.py --help` for the offline renderer. Supply approved
private IPv4 values only in the local execution session. The new ignored
`.private/` directory contains three 0600 candidates. Nothing is activated.
No default endpoint, public fallback, firmware change or credential is embedded.
Review the NetworkManager profile for conflicts before provisioning. Chrony
must be the sole active clock owner on deployment. Require the expected NFS
server, export, target, protocol and a pinned directory descriptor before any
Archive write. AUTH_SYS does not establish transport encryption.

A future G07 broker requires separate threat review, a tested offline USB
unlock path, server authentication, revocation, and fail-closed recovery
exercises. No change to active keyslots or remote Pi services is implemented.
