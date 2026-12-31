# Changelog

## Unreleased

- Setup checks for cratecv 0.0.4 or newer. External forms use atsfill 0.0.12.dev266 or newer, including prereleases.
- Requires Hermes 0.23.2 or later so you can reinstall a deleted profile under the same name.
- Fixed setup failing when it restored a missing template file identical to the committed copy.
- Switched from the LinkedIn fork to `mcp-server-linkedin==4.33.0` on PyPI. Run `/jobsearch-init` after updating to sync the existing profile, then start a new session.
- The LinkedIn server's remote tool catalog is turned off, so the agent sees only the server's own tools.
- The LinkedIn server's write confirmations are turned off, so `unattended` Easy Apply sends from scheduled runs and `approval` asks once. `workspace.yaml` stays the only gate.

## 0.2.0

- Workspace `schema_version: 2`: self-explanatory `workspace.yaml` keys in autonomy, limits and timings sections, `employers/` for `companies/`, `market/<track>/postings/` for `offers/`, and `employer` for the `company` field and ball value. `/jobsearch-init` migrates a version 1 workspace.
- Tool and skill failures are recorded in `issues/` and filed upstream as `file_github_issues` allows.
- LinkedIn server pinned to `jobsearch-v3-rc1`. Run `/jobsearch-init` after updating, since an update keeps your `config.yaml`.
- Follows atsfill's `submit-allowed` config key, one-line results and newer result codes.
- A closed posting is checked for a live repost, a status the user names is where Advance stops, and a confirmed answer is kept in `answers.md`.

## 0.1.0

First release: discovery, company research, application preparation, Easy Apply and atsfill sending, status tracking and market reports on LinkedIn, set up by `/jobsearch-init`.
