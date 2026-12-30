# Data and generated files

[简体中文](data.zh-CN.md) · [Workspace standards](../../AGENTS.md)

- Default to `DATA_ROOT` for project data, runtime state, reports, models, charts and generated files. Keep them outside checkouts, temporary worktrees and private configuration. Follow more specific repository instructions, data contracts and production layouts.
- Preserve the owning repository’s path relative to `CODE_ROOT`, e.g. `quant/<repo>/` maps to `DATA_ROOT/quant/<repo>/`. Use the project’s layout within it. Resolve worktrees to their owner before deriving paths.
- Keep authoritative inputs and stable shared results in the owning project’s data directory. Consumers use an explicit path or published contract. Avoid layout-only copies.
- Give concurrent tasks separate output subdirectories under the owner’s data directory using explicit task IDs. Never overwrite another task’s results or derive permanent paths from worktree names.
- Only coordinated publication may replace shared outputs or advance `current`/`latest`. Read access grants no publication rights.
- Before changes, inventory symlinks, manifests, aliases, running jobs and downstream references. Mapping alone never authorizes moving or deleting existing data.

## Placement and retention

- Record each device's role in private inventory. Keep durable research inputs and recurring jobs on the designated data host. Development and client devices keep only needed working sets. Check dependencies before relocation.
- Keep source and long-lived documentation in Git. For authorized immutable exports, prefer a versioned release in the owning private repository. Verify visibility, access, redistribution rights and content first. Separate restricted material from ordinary downloads. Keep recovery keys outside releases and repositories.
- Avoid a permanent catch-all archive for caches, installers and temporary test output. Record the owner, restore method and review condition for unique data and rollback points. Verify a downloaded or restored copy against the source before retiring a duplicate. A sync or an upload alone does not establish recoverability.
- Report stale directories, failed jobs, unreadable backup inputs, unpublished Git work and matching release digests for review. Age, a matching name or a digest match alone never authorizes deletion. Keep audit reports private. Verify protected inputs separately before excluding them from routine backups.
