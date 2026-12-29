# Workspace setup and rollout

[简体中文](workspace.zh-CN.md) · [Workspace standards](../../AGENTS.md)

- Put personal preferences in global instructions, shared conventions here and project limits and checks in each repository’s `AGENTS.md`. Avoid repeating rules across layers.
- Configure each tool’s user instructions or launcher to load this file before project work, even from a repository or worktree. Report missing required instructions before editing.
- When creating or taking over a project, check for a tracked AGENTS.md at its root. Add it within the authorized scope if missing. Document ownership, layout, runnable checks and data or release limits. Update it with changes to these contracts.
- When shared rules change, review each affected tool's user instructions, settings and launcher, the workspace AGENTS.md on each machine, and affected project instructions. Update only the relevant layer. Back up local files, preserve machine settings and grants, and sync the shared block from the same merged revision.
- Verify the shared text and revision and check loading from a repository and a task worktree. Report verified configurations separately from pending updates, reloads and untested tools. Record any missing access. A merged standards PR alone does not update local installations.
- After merging a change to active workspace rules, list the target machines from local instructions. Sync and verify each within existing permissions. In the final report, name each machine and its verified revision or explicitly remind the owner what remains to sync and why. Skip deployment for documentation-only changes.
- Work at the workspace root across repositories, or in the target repository or task worktree for one project. Keep the container separate from its repositories.
- Resolve absolute paths for `CODE_ROOT` (source), `DATA_ROOT` (data and generated files) and `CONFIG_ROOT` (private settings) from explicit environment variables or local settings. Roots may span drives or mounts. Avoid fixed directory names and shell-specific syntax.
- Record shared paths in `CONFIG_ROOT/shared/workspace.toml`. Identify that file and the resolved paths in local instructions or the launcher. Tools must read it explicitly or receive the paths through the environment.
- Use root variables in public examples and resolve them before execution. Derive shareable paths from these roots. Keep machine paths private and tool configuration in the required locations.

- User-level and local workspace files are not part of a Git repository and cannot be submitted through a PR. Modify them in place when requested; do not initialize or restructure the entire workspace to make them versionable.
