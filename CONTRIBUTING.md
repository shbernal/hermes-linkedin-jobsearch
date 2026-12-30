# Contributing

Issues and pull requests are welcome, including ones written entirely by an AI agent.

## Working on the distribution

Install your working tree as a separate profile, so an existing `jobsearch` profile stays untouched:

```bash
hermes profile install ./ --name jobsearch-test --alias -y
```

Both profiles use `~/jobsearch`. Use a separate home for end-to-end testing if you already have a workspace.

To refresh the skills and `SOUL.md` while keeping the test profile’s `config.yaml`, run

```bash
hermes profile update jobsearch-test
```

Run the workspace tests and check the shipped LinkedIn configuration from the repo root with

```bash
python3 -m unittest discover -s tests -v
uv run skills/jobsearch-init/scripts/sync-config.py --config config.yaml --check
```

The tests use temporary homes and require Git and uv. They need no LinkedIn account.

The [architecture decisions](docs/adr/README.md) are the reference for what the skills do. [AGENTS.md](AGENTS.md) holds the rules every change follows.

CI installs the distribution into a throwaway Hermes home on every pull request and push to `main` and checks that only the paths in `distribution_owned` reach the profile.

## Bugs in the tools

A LinkedIn tool that fails or misreads a page belongs to [linkedin-mcp-server](https://github.com/stickerdaniel/linkedin-mcp-server/issues). A hiring form atsfill can't read, fill or send belongs to [atsfill](https://github.com/shbernal/atsfill/issues), and a skill or setup step that goes wrong belongs here. Leave out your personal data, the employer and the posting URL.

## Pull requests

State in the PR body whether an AI wrote the change, with the harness and the model. Commit messages carry no AI attribution.
