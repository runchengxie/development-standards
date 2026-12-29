# Development Standards

Use these standards when working with AI coding agents across repositories. They define where code and data belong, how to verify a change, and how to transfer responsibility when a project moves.

[中文说明](README.zh-CN.md) · [Read the website](https://runchengxie.github.io/development-standards/)

Install the English entry **and** [task rules](docs/rules) from the same commit. Follow the [installation and verification steps](docs/adopting.md#task-rules). The website download alone contains only the entry.

## What this covers

- Read the project's instructions and current state before making changes.
- Give independent tasks separate branches and worktrees.
- Keep code, tests and documentation consistent; report checks actually run.
- Use the authorized PR process and verify changes against the current target branch.
- Preserve unrelated work and active runtime resources during cleanup.
- Keep private configuration, data and generated output outside source repositories.

## How to use it

Use the [selected pstack practices](docs/pstack.md) to reproduce defects, trace affected callers and benchmark changes. This repository records the selection and our own rules for isolation, permissions, data and delivery. Each project's AGENTS.md supplies its acceptance checks and limits. Without installed skills, follow the workspace checks manually.

Preserving work, verifying changes and respecting authorization are general principles. Automatic merging, the exact directory layout and the standing delivery permissions are choices made by this workspace. See [what to keep and what to adapt](docs/adopting.md) before adopting them.

Start with [the standards](AGENTS.md), or [the Chinese translation](AGENTS.zh-CN.md). Adapt the general rules to your workspace and keep project-specific boundaries and validation commands in each project's AGENTS.md. Configure each tool to [explicitly load workspace instructions](docs/adopting.md#instruction-layers-and-explicit-loading), including when starting inside a repository or task worktree.

For recurring repository maintenance, use [repo-maintenance](scripts/repo-maintenance/SKILL.md). It supports read-only audits, code maintenance, documentation checks and closeout. The [Prompts & Skill page](https://runchengxie.github.io/development-standards/playbooks/index.html) provides the standalone prompts, installation instructions and a complete simulated example.

## Further reading

- [Project ownership, verification and retirement](docs/maintenance/lifecycle.md)
- [Local setup](docs/workspace-configuration.md)
- [Read-only push, cleanup and standards checks](docs/maintenance/tools.en.md)
- [Local validation receipts and recovery evidence](docs/maintenance/validation-evidence.md)
- [Behavioral evaluation and observed results](docs/maintenance/evaluation-2026-10-21.md)
- [Repository and documentation guide](docs/README.md)

The English AGENTS.md is the source standard. This repository keeps general rules and reusable tools; personal settings, credentials and runtime data belong elsewhere.
