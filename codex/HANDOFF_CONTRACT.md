# Workstation execution handoff

**HOLD.** The [roadmap](../ROADMAP.md) defines technical gates. Each execution request must identify the gate, reviewed revision, target, operator, allowed commands, privileges, expected evidence, stop conditions and rollback. Record explicit operator approval before acting. Scope approval separately for read-only collection, staging, privileged image builds, VM boot and physical deployment.

Accept sanitized operator-supplied evidence for G00 and G01. Before any changes verify backups, restoration access and the current boot path. Before physical deployment verify G08 evidence and the image digest. No unattended partition, firmware or media writes. Stop on target mismatch, failed checks or scope changes. Return redacted results for independent review.
