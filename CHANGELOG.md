# Changelog

## Unreleased

## 0.3.0

**Upgrading from 0.2.0** requires Hermes 0.23.2 or later. Run `hermes profile update jobsearch`, then run `/jobsearch-init` in the profile to sync the LinkedIn configuration. Start a new session afterward.

- The profile now uses the upstream `mcp-server-linkedin==4.33.0` package from PyPI. The remote tool catalog is disabled so the agent sees only the server’s own tools.
- Review your Easy Apply setting in `workspace.yaml`. The LinkedIn server no longer asks for a second confirmation. With `approval`, the agent asks once. With `unattended`, scheduled runs can submit applications without prompting.
- The minimum Hermes version includes a fix for reinstalling a deleted profile under the same name.
- Setup checks for cratecv 0.0.4 or newer. External forms use atsfill 0.0.12.dev266 or newer, including prereleases.
- Fixed a setup failure when restoring a missing template file identical to the committed copy.

## 0.2.0

- Workspace `schema_version: 2`: self-explanatory `workspace.yaml` keys in autonomy, limits and timings sections, `employers/` for `companies/`, `market/<track>/postings/` for `offers/`, and `employer` for the `company` field and ball value. `/jobsearch-init` migrates a version 1 workspace.
- Tool and skill failures are recorded in `issues/` and filed upstream as `file_github_issues` allows.
- LinkedIn server pinned to `jobsearch-v3-rc1`. Run `/jobsearch-init` after updating, since an update keeps your `config.yaml`.
- Follows atsfill's `submit-allowed` config key, one-line results and newer result codes.
- A closed posting is checked for a live repost, a status the user names is where Advance stops, and a confirmed answer is kept in `answers.md`.

## 0.1.0

First release: discovery, company research, application preparation, Easy Apply and atsfill sending, status tracking and market reports on LinkedIn, set up by `/jobsearch-init`.
