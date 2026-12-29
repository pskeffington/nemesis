# Workstation foundation plan

The [architecture](ARCHITECTURE.md) defines the sole deployment. The [roadmap](../ROADMAP.md) governs acceptance. This plan supersedes the F-series, Air, Operator and Mac-specific queues. Their open issues remain historical context.

## Current pass · G01 installation baseline

Preserve the [accepted hardware inventory](G00_WORKSTATION.md). The systems engineer records packages by source, enabled system and user units, mounts, desktop autostart, lab clients and backup coverage. Give each item a retain, replace or remove decision with rationale. Record proposed actions only. Independent QA checks completeness and redaction before acceptance. Exclude identifiers, credentials, personal paths and private endpoints.

## Dependencies

Use reviewed operator-supplied inventory or a separately authorized collection session. Preserve baseline evidence before G02. At G02 migrate the [legacy package contract](EDITION_CONTRACT.md) and its consumers in one reversible change. Keep previous source evidence in Git history. Revert the migration if any consumer still selects a retired edition.
