# Research skills

Read the shared library index and use the relevant skill.

# Project values for the skills

- Question: __question__
- Package: `src/__package__/` is a callable library with no CLI parsing, `main()`, or execution guards. External commands live in `scripts/commands/` and run from the repository root as `python -m scripts.commands.<module>`; commands have `main()` and a guard. Library APIs accept explicit typed inputs, not parser namespaces.
- Configs: `configs/<stage>/`; runs: `local/<stage>/<run_id>/record.json`; scratch: `local/scratch/`; proofs of concept: `poc/<YYMMDD>-<slug>/`.
- Handoff log: `docs/handoff.md` (time zone: __timezone__). Research notes: `docs/research-notes/`. Run index: `docs/experiment_runs.md`. HTML pages: `docs/pages/`. Digests: `docs/digests/<YYYYMMDD>-<slug>/`. Report copies: `docs/results/`, `docs/figures/`.
- Environment: __envsummary__ Clusters: __clusters__.
- Follow `research-engineering` for precision and validation. Run checks in the project environment, off cluster login nodes.
