# A pinned LinkedIn package, unpinned atsfill, no browser MCP

The distribution copies files. Dependencies run through `uvx` or are offered by the init skill. The pinned LinkedIn package provides Easy Apply, job close-out and `search_jobs` with `dismiss_ids`.

| Dependency | Run as | Installed by |
|---|---|---|
| LinkedIn MCP | `uvx --from mcp-server-linkedin==<version> mcp-server-linkedin` | `uv`; init runs it with `--login` |
| Forms | `jobsearch-init/scripts/atsfill <command>` | `uv`; init offers `atsfill install-browser` (1.3 GB) and `atsfill login <system>` where needed |
| Email (optional) | Himalaya CLI, read-only unless archiving is enabled ([0004](0004-action-policy.md)) | binary offered by init, skill via `npx skills` |
| Resumes | cratecv | release binaries, skill via `npx skills` |

## Considered options

- **Browser MCPs** (the source setup ran four or five): a CLI printing one JSON document costs fewer tokens than page snapshots and keeps no process or browser profile. A system atsfill returns `unsupported` for is read with Hermes' built-in browser.
- **Pinning atsfill**: hiring systems and their bot detection change fast, and a pin would hold users on adapters that stopped working. The wrapper sets a minimum version and refreshes atsfill through `uvx` with prereleases enabled. Tool failures are fixed upstream: the agent drafts an issue without the user's data, and files it when `file_github_issues` allows ([0004](0004-action-policy.md)).
- **Maintaining a fork** would require separate releases for tools now available upstream.
- **A profile-root or plugin `mcp.json`**: the first is copied but never read, the second can't filter tools, which [0004](0004-action-policy.md) relies on. The servers live in `mcp_servers` of the shipped `config.yaml`, with `${userHome}` where a path is needed (Hermes doesn't expand `~` in MCP args).

## Consequences

- The server runs with `LINKEDIN_MCP_REMOTE_TOOLS=off`. Upstream otherwise adds tools from a remote catalog at start and forwards their calls to its maintainer's server: an exclude list can't name tools it hasn't seen, and the calls would leave the machine with the agent's arguments.
- The server runs with `elicitation: {enabled: false}`. Upstream ([#1538](https://github.com/stickerdaniel/linkedin-mcp-server/pull/1538)) asks the client to confirm each LinkedIn write (connect, message, reply, archive a conversation, dismiss a job, send Easy Apply) when the client declares form elicitation, and Hermes declares it, then declines in cron and `-q` runs. Unattended Easy Apply could never send, and approval mode asked twice. `workspace.yaml` autonomy stays the single gate ([0004](0004-action-policy.md)).
- `hermes profile update` keeps the user's `config.yaml` whole, so `sync-config.py` rewrites only the `linkedin` entry and the pre-run check points to it when the installed version differs.
- Skills from other repos (himalaya from `shbernal/skills`, cratecv from `shbernal/cratecv`) go in with `HERMES_HOME=<profile> npx skills add <repo> --skill <name> -g -a hermes-agent --copy`, and survive updates because `skills/` is merged one entry at a time.
- Init checks PATH for uv, node, cratecv and himalaya and offers what is missing (`mise use -g` when mise is present), never installing without asking. Without Himalaya, tracking uses LinkedIn only.
- `mise use -g github:shbernal/cratecv` has to be tested on a clean machine before the README promises it.
