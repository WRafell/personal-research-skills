# Skills

The shared skills are installed at user level (`~/.claude/skills`, `~/.codex/skills`). Follow them with the project values below:
`coding-style`, `karpathy-guidelines`, `experiment-management`, `proof-of-concept`, `handoff`, `research-notes`, `research-digest`, `html-research-reports`, `scientific-writing`, `cluster-ssh-execution`, `agents-collab`.

# Project values for the skills

- Question: __question__
- Package: `src/__package__/` is a callable library with no CLI parsing, `main()`, or execution guards. External commands live in `scripts/commands/` and run from the repository root as `python -m scripts.commands.<module>`; commands have `main()` and a guard. Library APIs accept explicit typed inputs, not parser namespaces.
- Configs: `configs/<stage>/`; runs: `local/<stage>/<run_id>/record.json`; scratch: `local/scratch/`; proofs of concept: `poc/<YYMMDD>-<slug>/`.
- Handoff log: `docs/handoff.md` (time zone: __timezone__). Research notes: `docs/research-notes/`. Run index: `docs/experiment_runs.md`. HTML pages: `docs/pages/`. Digests: `docs/digests/<YYYYMMDD>-<slug>/`. Report copies: `docs/results/`, `docs/figures/`.
- Environment: __envsummary__ Clusters: __clusters__.
- Deep-learning precision: establish and record the user-confirmed training default before the first run, following `coding-style`; reuse the choice across experiments and keep evaluation precision explicit.
- Validation (in the env, not on a login node): format/lint/type-check affected code and use impact-scoped pytest per `coding-style`. Use a fresh dependency graph when available, include relevant downstream/state contracts, reuse valid passing evidence, and run the full suite once when breadth/risk or CI requires it. Documentation-only edits do not require numerical tests.

# Reports

- Keep the reports current unless the user says otherwise; research notes and the handoff log are append-only.
