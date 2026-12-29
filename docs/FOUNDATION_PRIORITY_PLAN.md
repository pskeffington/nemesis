# Workstation foundation plan

The [architecture](ARCHITECTURE.md) defines the sole deployment. The [roadmap](../ROADMAP.md) governs acceptance. This plan supersedes the F-series, Air, Operator and Mac-specific queues. Their open issues remain historical context.

## Current pass · G00 preparation

The platform engineer drafts a read-only inventory schema and synthetic fixtures. Include hardware class, driver binding, boot mode, filesystem and capacity, display session, peripherals and evidence date. Exclude serials, addresses, credentials and personal paths. Require explicit unknown values and reject missing required fields. An independent reviewer checks redaction and completeness. Fixtures alone cannot close G00.

## Dependencies

Use reviewed operator-supplied inventory or a separately authorized collection session. Preserve baseline evidence before G01. At G02 migrate the [legacy package contract](EDITION_CONTRACT.md) and its consumers in one reversible change. Keep previous source evidence in Git history. Revert the migration if any consumer still selects a retired edition.
