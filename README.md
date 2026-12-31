<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="hermes-linkedin-jobsearch: the agent lists ready entries, you reply apply 1 and 3" src="assets/banner-light.svg">
</picture>

A job-search agent for [Hermes](https://hermes-agent.nousresearch.com) that works your LinkedIn pipeline from posting to answer.

[![Version][version-badge]][distribution]
[![Hermes][hermes-badge]][hermes]
[![CI][ci-badge]][ci]
[![License][license-badge]][license]

---

[Install](#install) • [Quickstart](#quickstart) • [How it works](#how-it-works)

---

</div>

hermes-linkedin-jobsearch is a Hermes profile distribution.
It installs an agent that searches LinkedIn on a schedule, researches the employers behind the postings, tailors a resume and answers for each one, and keeps track of every application.
You decide what gets sent.

- Discovery per track: a kind of role with its own LinkedIn queries, fit scoring and base resume.
- An employer dossier for every new entry, then a shortlist or drop with the reason.
- A resume and form answers per entry, written from your profile facts, never invented.
- Easy Apply sent once you name the entry. External forms are read and filled through [atsfill](https://github.com/shbernal/atsfill), and sent only if you opt in.
- Status tracking from LinkedIn and, optionally, your email.
- A weekly report on what each track's postings ask for.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/entry-dark.svg">
  <img alt="A ready entry: the employer dossier with its shortlist verdict, and the tailored resume and form answers, each line linked to the profile fact it comes from" src="assets/entry-light.svg">
</picture>

## Install

You need [Hermes](https://hermes-agent.nousresearch.com) 0.22.2 or later, a LinkedIn account and [uv](https://docs.astral.sh/uv/).
Setup checks for the other tools (node, git, [cratecv](https://github.com/shbernal/cratecv) 0.0.4 or newer, optionally [Himalaya](https://github.com/pimalaya/himalaya) for email and [gh](https://cli.github.com) for filing issues) and offers to install what is missing.

```bash
hermes profile install github.com/shbernal/hermes-linkedin-jobsearch --alias
```

This creates a `jobsearch` profile and a `jobsearch` command next to your other Hermes profiles.

## Quickstart

1. Pick the model the agent runs on, if the profile has none yet:

   ```bash
   jobsearch model
   ```

2. Open a chat with the agent:

   ```bash
   jobsearch chat
   ```

3. Run the setup and answer its questions:

   ```text
   /jobsearch-init
   ```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/setup-dark.svg">
  <img alt="A /jobsearch-init session: LinkedIn login, profile facts, criteria, autonomy, a first track and the scheduled runs" src="assets/setup-light.svg">
</picture>

Setup logs in to LinkedIn, builds your profile facts from LinkedIn, an optional CV and a short interview, interviews you for your criteria, sets what may be sent without asking, creates a first track and schedules the jobs.
It can stop at any step: running it again picks up where it left off.

Tested with `gpt-5.6-sol` through the `openai-codex` provider, and `glm-5.3` through `zai` on the Z.ai coding plan.

## What the agent can do

The settings in `~/jobsearch/workspace.yaml` control sending. During preparation, the agent can fill forms even when sending is off. A dry run can save answers or a resume on LinkedIn or the hiring system. External sends also require the system to be on atsfill’s `submit-allowed` list.

| Action | Default | You can change it to |
| --- | --- | --- |
| Send Easy Apply | after you name the entry ("apply 1 and 3") | prepare only, or send unattended |
| Send an external form | never: you send it yourself | after approval, or unattended |
| Unsave or archive a LinkedIn job, or archive a conversation | up to 5 close-outs a day | change the daily limit |
| Hide a job from LinkedIn search for good | never | on |
| Archive email | never | on |
| File an issue upstream when a tool fails | never: recorded in `~/jobsearch/issues/` with a link to file it | after asking, or unattended |
| Message or connect with anyone | never: the tools are disabled | not available |

Easy Apply and external forms share a default limit of 2 sends a day, including unattended sends.
Issue records describe the tool call, system and result. You can review them in `~/jobsearch/issues/` before filing.

> [!CAUTION]
> LinkedIn's [user agreement](https://www.linkedin.com/legal/user-agreement) prohibits automated access to the site.
> This agent reads and applies through your own logged-in session, and LinkedIn may restrict or ban an account it flags.
> You use it at your own risk.

## How it works

```mermaid
flowchart LR
    D["Discovery<br/>per track"] --> P[("~/jobsearch<br/>pipeline")]
    P --> A["Advance<br/>research, prepare"]
    A --> R["pipeline/ready.md"]
    R -- "you: apply 1 and 3" --> S["Apply<br/>Easy Apply, atsfill"]
    S --> P
    T["Tracking<br/>LinkedIn, email"] --> P
```

Everything personal lives in `~/jobsearch`, a git repository the agent commits to: your criteria, profile facts, resumes, employer dossiers and the pipeline.
`hermes profile update jobsearch` refreshes the skills and `SOUL.md`. It preserves your profile’s `config.yaml` and leaves the workspace untouched.

Scheduled runs report to the chat you choose during setup (Telegram, Discord, or the local log).
An Advance report ends with the numbered list of ready entries, and you approve by replying to it.

LinkedIn access goes through [mcp-server-linkedin 4.33.0](https://pypi.org/project/mcp-server-linkedin/4.33.0/). After a profile update, run `/jobsearch-init` to sync the server configuration, then start a new session. If your workspace still uses schema version 1, commit pending changes first. Setup migrates the workspace to version 2 in a separate commit.

## More

- [Architecture decisions](docs/adr/README.md): workspace, scope, action policy, dependencies
- [Changelog](CHANGELOG.md)

[distribution]: distribution.yaml
[version-badge]: https://img.shields.io/badge/dynamic/yaml?url=https%3A%2F%2Fraw.githubusercontent.com%2Fshbernal%2Fhermes-linkedin-jobsearch%2Fmain%2Fdistribution.yaml&query=%24.version&label=version&style=for-the-badge&color=7aa2f7
[hermes]: https://hermes-agent.nousresearch.com
[hermes-badge]: https://img.shields.io/badge/hermes-%E2%89%A50.22.2-bb9af7?style=for-the-badge
[ci]: https://github.com/shbernal/hermes-linkedin-jobsearch/actions/workflows/ci.yml
[ci-badge]: https://img.shields.io/github/actions/workflow/status/shbernal/hermes-linkedin-jobsearch/ci.yml?branch=main&label=install&style=for-the-badge&color=9ece6a
[license]: LICENSE
[license-badge]: https://img.shields.io/github/license/shbernal/hermes-linkedin-jobsearch?style=for-the-badge&color=e0af68
