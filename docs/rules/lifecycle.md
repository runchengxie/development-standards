# Ownership and retirement

[简体中文](lifecycle.zh-CN.md) · [Workspace standards](../../AGENTS.md)

- Identify the repository responsible for each capability and the contract its consumers use. Keep the owner, verification command, expected result and last verified revision in project records. Refresh the check when the contract changes. External playbooks must respect local permissions and cleanup rules.
- For a handoff, trace redirects to the final owner, compare behavior on the same inputs and check live consumers, jobs and recovery paths. Keep the old entry point available while acceptance or dependencies remain unresolved. Record which responsibilities moved and which remain.
- Distinguish a maintenance decision from the host's archive flag. Before archiving, resolve open work, preserve unique history and recovery assets, and confirm authorization for that repository. Verify the resulting state on the host. Archiving grants no permission to delete anything.
- Record the source commit for each production installation and verify which build the live entry point runs. A checkout update alone does not verify deployment.
- Provide a documented, read-only health check for long-running tools. Reuse existing commands where possible. Keep secrets out of diagnostics.
- After migrating configuration, check launchers, scheduled jobs and other consumers for references to the old paths. Verify the new paths before retiring the previous ones.
- Record retired services and jobs, their expected state and any recovery conditions. Flag unexpected activity and treat intentional absence as normal.
- Give temporary adapters a removal condition and a check that proves the replacement works.
- Document how to restore backups and when to review or expire them. Retention dates alone do not authorize deletion.
- Prefer reproducible builds and version history over duplicate archives. Keep unique settings and data. After verifying a migration, check old references and recovery needs before removing redundant copies within the authorized scope.
