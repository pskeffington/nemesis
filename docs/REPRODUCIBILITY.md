# Independent image comparison

Use two empty detached worktrees of the same reviewed commit. Check out
the Git repository under a path without whitespace. The commands below are
for approved local executions only. They create separate package databases,
keyrings, UID-mapped roots, work and output directories. Do not share a build
cache. A clean build requires Internet access to the dated Arch archive and
host tools listed in [the build notes](DEVELOPMENT_ISO.md). No sudo.

```bash
set -euo pipefail
mkdir -p .build
for id in a b; do
    tree=".build/plasma-$id"
    git worktree add --detach "$tree" HEAD
    (cd "$tree" && bash scripts/development.sh)
    bash scripts/inventory.sh "$tree"
done
python3 scripts/compare-builds.py .build/plasma-a .build/plasma-a/.build/payload.jsonl \
    .build/plasma-b .build/plasma-b/.build/payload.jsonl
```

Exit 0 requires matching ISO bytes, normalized inventories and listed
components. Exit 1 indicates a difference or an execution failure. Inspect
the emitted JSON and stderr. Preconditions such as two distinct input
worktrees and matching revisions are checked separately. Keep full inventories,
serial logs and extracted roots private. Commit only reviewed summaries.
Test boot separately for each approved ISO.

The verifier checks the live medium before extraction. The inventory traverses
the extracted EROFS tree and records relative names, file types, modes, owner,
group, device number, hardlink relationships, extended attribute hashes and
regular file or symlink hashes. It excludes timestamps and directory order.
It neither ignores caches nor silently filters mismatching files. Extraction
semantics can differ from the original filesystem. Only the ISO hash establishes
byte identity.

## Narrow packing experiment

`bash scripts/recheck-erofs.sh WORKTREE` uses a previous isolated worktree's
install root and the current reviewed EROFS parameters. It refuses to overwrite
an earlier result. Check both exit codes, compare recheck.erofs digests and
inspect the recorded exclusion. This experiment cannot substitute for
another two full clean builds of the corrected revision.
