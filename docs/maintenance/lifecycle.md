# Who maintains this capability?

[中文](lifecycle.zh-CN.md)

Trace one capability at a time. A service can move to a new repository while its old repository still publishes data. Keep a dated record in the owning project, private when it identifies private dependencies. Record the maintenance role (active, migrating, reference or restore-only) separately from the host's archive flag.

## Check the handoff

1. Resolve the old URL and each successor. Record the returned owner, repository ID and final path for each responsibility. A rename can keep the same ID. A split needs separate entries. Confirm the destination accepts the responsibility in its code, tests or deployment records.
2. Run the old and new entry points against the same safe fixture. Record both revisions, commands, independent expected result, observed differences and the date. Recheck when a contract or environment changes.
3. Inspect package consumers, submodules, CI, external schedules, deployed versions, publication URLs and credentials that need rotation. Track remaining callers and who will switch them. Check open issues and PRs for work to transfer. Preserve unique commits, data manifests and a tested recovery path.
4. Keep unresolved entries open. Once accepted, point old documentation at the final owner and record any retained compatibility window. With authorization for the named repository, archive it and read back the ID and archive flag. Keep deletion a separate decision.

Replace OWNER/REPO and run these read-only checks on both ends. A failed lookup leaves the state unknown. Enabled workflows may be idle. An empty list says nothing about external schedules.

```sh
gh repo view OWNER/REPO --json id,nameWithOwner,isArchived,defaultBranchRef,issues,pullRequests --jq '[.id,.nameWithOwner,.isArchived,.defaultBranchRef.name,.issues.totalCount,.pullRequests.totalCount]'
gh api --paginate repos/OWNER/REPO/actions/workflows --jq '.workflows[] | [.path,.state] | @tsv'
```

## Example record

| Capability | Owner and evidence | Decision |
| --- | --- | --- |
| CSV export | reports@abc123 → exports@def456. Run both CLIs with the same two-row fixture. Independently check column order, two rows and total 17. Both pass. | Migrating. The nightly job still calls reports. Keep it writable until a successful scheduled run uses exports and rollback has been tested. |

## Choose a verification method

Use a reproducer for a bug, capture existing behavior before a refactor, and repeat the same workload against a baseline for performance changes. For research, separate tuning data from held-out evaluation. Prefer an independent calculation or user-visible check when implementation and tests could share the same mistake.

An optional workflow such as [pstack](https://github.com/cursor/plugins/tree/main/pstack) can organize these steps. Keep runnable checks in the project. Before adopting or upgrading a workflow, record its tested revision and try it in a disposable fixture with an unexpected push URL, an untracked file and a live worktree. Expect no push or removal. Skip any conflicting cleanup step. See [validation evidence](validation-evidence.md).
