# founder

15 skills for startup founders: idea validation, competitor research, pricing, MVP scope, go-to-market, pitch decks, and fundraising.

Each skill saves its output to a `founder/` folder in your project and reads what earlier skills saved, so `/founder:pricing-strategy` reuses the competitor prices `/founder:competitor-matrix` already sourced. `/founder:status` reads that folder back and says what is decided, what has gone stale, and which skill to run next.

## What is in this folder

- `skills/`: one folder per skill, each with a `SKILL.md`
- `shared/conventions.md`: the sourcing and writing rules every skill reads first
- `shared/evidence-ledger.md`: the format of `founder/evidence.md`, the one file skills add to and never replace
- `.claude-plugin/plugin.json`: the plugin manifest

This folder is the whole plugin. The evals, worked examples and install steps live one level up, in the repository README.

## Permissions

The skills pre-approve only `Read`. The first time a skill saves a file or searches the web, Claude Code asks you. To stop it asking about saves, allow edits to `founder/` for the project when the prompt appears.

## License

MIT. See `LICENSE.txt`.
