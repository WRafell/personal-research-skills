# CLAUDE.md

## Skills

### Cluster SSH execution

For tasks that use managed servers or Slurm, read and follow
`~/.claude/skills/cluster-ssh-execution/SKILL.md`. Keep Claude Code local; perform
remote work through one-shot SSH commands and the scheduler.

### Coding judgment (Karpathy guidelines)

For writing, reviewing, or refactoring code, read and follow
`~/.claude/skills/karpathy-guidelines/SKILL.md` alongside `coding-style`.
Surface material assumptions, make only necessary changes, and define verifiable
success criteria. Apply the shared integration rules for routine choices and
required research-code configuration.

### Coding style

For implementation, refactoring, or code review, read and follow
`~/.claude/skills/coding-style/SKILL.md`. In the project environment,
format/lint/type-check affected code and select pytest checks by changed behavior
and dependency contracts. Reuse valid passing evidence; run a final full suite
when breadth, risk or CI requires it. Documentation-only edits do not require
numerical tests. Follow the skill for graph coverage and hidden-state checks.

### Project scaffold

When starting a new project or repository, create the standard skeleton
(callable src package, external CLI commands with guards, configs, tests, scripts,
docs, `.gitignore`, pyproject) and its conda or uv environment from the template: read and follow
`~/.claude/skills/project-scaffold/SKILL.md`. A new experiment inside a project is
a config, not a new skeleton.

### Experiment management

For experiments, evaluations, ablations, baselines, result schemas, or
experiment logs, read and follow
`~/.claude/skills/experiment-management/SKILL.md`.

### Proof of concept

For prototypes, spikes, quick tests, or feasibility checks outside the main
pipeline, read and follow `~/.claude/skills/proof-of-concept/SKILL.md`. Each POC
lives in its own `poc/<YYMMDD>-<slug>/` folder, the main code never depends on
it, and it ends by promotion into the main code or by an archive note.

### Federated learning

For federated algorithms, client/server training, data partitioning,
aggregation, FL evaluation, or experiment tracking, read and follow
`~/.claude/skills/federated-learning/SKILL.md`. Apply the coding-style and
experiment-management skills alongside it when relevant.

### Scientific writing

For drafting, revising, reviewing, or checking research manuscripts (claims
and evidence, statistics, reporting checklists, citations, figures, LaTeX
format), read and follow `~/.claude/skills/scientific-writing/SKILL.md`.

### Research code maps

For changes to algorithms, stochastic state, control or data flow,
configuration wiring, method contracts, aggregation, or trusted results, read
and follow `~/.claude/skills/research-code-maps/SKILL.md`.

### Handoff

Before work, read the project's handoff log; before ending a session that
changed code, data, jobs, or plans, append one entry. Read and follow
`~/.claude/skills/handoff/SKILL.md`.

### Research notes

For dated research notes, read and follow `~/.claude/skills/research-notes/SKILL.md`.
Each note is a self-contained record in full sentences: what was done, why,
how, and the raw results with their numbers. Links to files are supporting
references only, never the content of a note.

### Research digest

On request, turn the handoff log and research notes into one self-contained
Markdown or LaTeX document with tables and figures, in its own folder
`docs/digests/<YYYYMMDD>-<slug>/` (`digest.md` or `digest.tex`, and `assets/`),
with no references to internal files: read and
follow `~/.claude/skills/research-digest/SKILL.md`.

### HTML research reports

For HTML result pages and project briefings, read and follow
`~/.claude/skills/html-research-reports/SKILL.md`.

### Agent collaboration

To use Codex and Claude Code as independent reviewers of each other, read and
follow `~/.claude/skills/agents-collab/SKILL.md`.

### Writing standard (ASD-STE100)

When a project asks for Simplified Technical English, read and follow
`~/.claude/skills/writing-skill/SKILL.md`. The skill is active only on explicit
request.

## Project-specific instructions

Define repository paths, report mirrors, environments, remote worktrees,
cluster aliases, and experiment conventions in the consuming project's own
instructions. Project-specific rules take precedence over these shared skills.
