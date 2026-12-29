# Data and generated files

[简体中文](data.zh-CN.md) · [Workspace standards](../../AGENTS.md)

- Default to `DATA_ROOT` for project data, runtime state, reports, models, charts and generated files. Keep them outside checkouts, temporary worktrees and private configuration. Follow more specific repository instructions, data contracts and production layouts.
- Preserve the owning repository’s path relative to `CODE_ROOT`, e.g. `quant/<repo>/` maps to `DATA_ROOT/quant/<repo>/`. Use the project’s layout within it. Resolve worktrees to their owner before deriving paths.
- Keep authoritative inputs and stable shared results in the owning project’s data directory. Consumers use an explicit path or published contract. Avoid layout-only copies.
- Give concurrent tasks separate output subdirectories under the owner’s data directory using explicit task IDs. Never overwrite another task’s results or derive permanent paths from worktree names.
- Only coordinated publication may replace shared outputs or advance `current`/`latest`. Read access grants no publication rights.
- Before changes, inventory symlinks, manifests, aliases, running jobs and downstream references. Mapping alone never authorizes moving or deleting existing data.
