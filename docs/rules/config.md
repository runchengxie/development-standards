# Configuration and credentials

[简体中文](config.zh-CN.md) · [Workspace standards](../../AGENTS.md)

- Keep credentials, production and personal settings and machine paths under `CONFIG_ROOT`, outside checkouts. Unless already configured, use `~/.config/<owner>/` on Linux and Windows, resolving `~` to the current home and honoring `XDG_CONFIG_HOME`.
- Inspect existing groups first. Use `projects/<repo>/` for personal settings, `deployments/<repo>/` for deployments and `shared/` only across projects. Reference one authoritative copy per credential.
- Store shared model API keys in `CONFIG_ROOT/shared/credentials/<provider>/api_key` as one UTF-8 token per file. For additional keys use `<provider>/2/api_key`, `<provider>/3/api_key` and so on. Read only the requested key. Pass it to the client or its process. Keep OAuth sessions with their provider. Share the layout across machines without automatically copying secrets.
- Before relocating configuration, check launchers, services, scheduled jobs and recovery paths. Verify consumers and permissions before retiring the old source. Record intentional pauses and retirements so health checks can distinguish them from failures. Preserve the schedule definition before authorized removal.
- Use Unix mode `0600` for credentials and `0700` for credential-only directories. Restrict Windows ACLs to the owner and required service identities. Keep logs, raw data and runtime results outside configuration.
- Version workspace standards in Git with appropriate access. Publish only general conventions, excluding personal hostnames, absolute paths and machine-specific credential locations.
