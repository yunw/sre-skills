# Contributing

## Never include
Real incident material, even anonymized: timelines and architecture details can identify their source. Write fictional fixtures from scratch. Use `example.com` hostnames and the documentation IP ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`).

## Adding or changing a skill
1. Keep it to one narrow workflow. If the description needs "and also", split it.
2. Follow the existing sections: When to use, Inputs, Workflow, Stop conditions, Output, Guardrails.
3. Give the skill a name that describes the task, and say in the description when to use it and when not to. Some agents route on the description; recent Codex CLI versions show the model only the name by default.
4. Stay vendor-neutral. Name a class of evidence ("deploy history"), not a product.
5. Keep the skill self-contained. People install skills individually, so do not link to another skill's files.
6. Put long templates and checklists in `references/`.
7. Add at least one `positive` and one `negative` case under `evals/<skill>/`.

Keep `plugin.json` (Codex and other Agent Plugins hosts) and `.claude-plugin/plugin.json` (Claude Code) identical apart from `$schema`. `validate.py` checks this.

Do not add a root `AGENTS.md`. Plugin loaders can inject it into every session of everyone who installs this repo.

## Checks
```bash
pip install pyyaml==6.0.3
python scripts/validate.py
claude plugin validate . --strict
python scripts/run_evals.py --agent codex --case '<skill>-*'
```

To block terms specific to your employer, list them one per line in `.denylist.local`. The file is gitignored and `validate.py` reads it when present.
