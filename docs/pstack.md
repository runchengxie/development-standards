# pstack adoption and parallel development

[简体中文](pstack.zh-CN.md) · [Workspace standards](../AGENTS.md)

AGENTS.md governs this workspace. This record identifies practices selected from [Cursor’s pstack](https://github.com/cursor/plugins/tree/ac52f05bf9c7b9f52c27d0955ce3b79f4ca5cd97/pstack). Upstream changes have no automatic effect. When revising adoption, update the source revision, bilingual rules and validation example in one PR.

## Keeping machines aligned

On each machine, tell Codex in its user instructions to load the workspace AGENTS.md and then the project instructions, including from a repository or temporary worktree. Keep personal grants and platform settings local.

Use the English AGENTS.md from one commit for the shared block. Back up before updating and preserve local additions. Verify the shared text, revision and digest, then run the [workspace check](maintenance/tools.en.md). Check skill availability separately. Apply the shared rules manually when skills are absent. A reference to a skill is no evidence of execution.

## Scope

| Decision | Practice | When to use it |
| --- | --- | --- |
| Adopt | tdd, blast-radius | Keep a minimal failing case before fixing a defect. Trace callers, formats and permissions. Disclose any reproduction gap. |
| Adopt | benchmark | Fix the sample, revisions, parameters and environment. Record variation across runs. Check correctness before comparing latency and resources. |
| Conditional | arena, swarm, interrogate | Compare materially different candidates against identical criteria. Consider independent review for high risk. Delegate only with authority and account for extra cost. |
| Keep local | Isolation, delivery and data | Share a task branch for one deliverable. Reserve separate worktrees for independent deliveries. Keep local configuration, data isolation, current-base validation, PR authority and cleanup rules. |
| Off by default | Model assignments, review panels, automatic installation and publication | Adoption requires no plugin and grants no access to private data, external models or merge privileges. |

## Parallel handoff

The owner identifies the base commit, acceptance cases, dependencies and ownership of files and output directories. Independent investigations and isolated tests may overlap. Pause conflicting writes to files, indexes or release pointers until the order is agreed. Return changes, check commands, results and remaining risks. One owner coordinates Git operations, integrates in dependency order and tests the combined result against the latest target. Preserve failed work for diagnosis.

## Search example

Use synthetic fixtures across CLI and desktop clients. Compare IDs for names, initials and empty queries, then check for omissions and duplicates across pages. Block a faster change if new matches displace exact results. For relevance ranking, label expected results and report precision and recall at ten separately. Without labels, report only observed behavior.
