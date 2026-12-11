---
name: coding-style
description: Apply the repository owner's preferred coding conventions when implementing, refactoring, or reviewing code. Functional core, imperative shell is the preferred design. Use for changes involving project structure, orchestration, dispatch, factories, imports, dependencies, typing, state, or placement of implementation logic.
---

# Coding Style

Apply `karpathy-guidelines` alongside this skill for assumptions, scope control,
and verifiable success criteria. The architectural and validation requirements
below remain mandatory.

Follow existing repository conventions first when they are more specific. Apply
the preferences below to new code and touched code; do not churn unrelated code
solely to make it conform.

Central principle: use functions to express scientific logic and objects to
manage the systems that execute it. Favor explicit state, composable
transformations, and independently testable behavior over unnecessary
abstraction.

Keywords: MUST = mandatory. SHOULD = preferred; a different design needs a
reason. MAY = permitted exception when the condition is true.

## Functional Core, Imperative Shell

- Code SHOULD use pure functions and explicit data transformations, not
  stateful objects, and function composition, not class inheritance.
- Functional core: algorithms, mathematical operations, aggregation rules,
  synchronization policies, evaluation metrics, and data transformations. These
  functions SHOULD be pure and MUST be testable without files, network, GPU, or
  global state.
- Imperative shell: entry points, experiment orchestration, training loops,
  file I/O, distributed communication, GPU management, checkpointing, and
  logging. The shell calls the core and owns all side effects. It SHOULD
  contain no scientific logic.
- Reusable source modules MAY contain pure functions and explicit I/O or training
  functions, but MUST NOT contain CLI parsing, `main()`, or execution guards.
  Keep executable orchestration outside the reusable source package.
- Do not force functional style when it makes simple code more complex. Follow
  the framework convention when it gives a more natural design (for example
  `torch.nn.Module`, `torch.utils.data.Dataset`, Lightning callbacks).

## Separate Orchestration from Implementation

- The reusable package (normally `src/<package>/`) MUST expose callable functions
  and classes. It MUST NOT import CLI parsers such as `argparse`, define
  `parse_arguments()` or CLI `main()`, read `sys.argv`, or contain a
  `__name__ == "__main__"` guard. Do not hide parsing in decorators or import side
  effects. Vendored upstream code is excluded when the project marks it unmodified.
- Put commands in an external orchestration directory, such as
  `scripts/commands/`. Commands own CLI parsing, config-file loading, overrides,
  run identities, and result-record orchestration. Reusable loaders may still
  perform explicit I/O and trainers may own their training/checkpoint lifecycle.
- Commands MUST translate parser output into named parameters or typed input
  records before calling the library. Library APIs MUST NOT accept
  `argparse.Namespace`, parser instances, or arbitrary attribute bags.
- The library MUST NOT import the external command layer. Update launchers,
  documented commands, CLI integration tests, and source fingerprints when moving
  a command. Preserve historical result records and their original invocations.

- Keep entry points and scripts focused on orchestration: parse configuration,
  select components, call implementation code, and handle top-level I/O.
- Put reusable logic, training or processing loops, metric accumulation, and
  domain behavior in importable source modules.
- Do not define helper functions inside an entry-point function.
- Do not add method-specific `run_<name>` wrappers merely to hide
  straightforward dispatch.
- Keep files outside the main source package orchestration-only unless the user
  or established repository structure requires otherwise.

## Functions and State

- Each function has one clear responsibility and explicit inputs and outputs.
  Keep functions short (ideally < 30-40 lines). Return early; avoid deep nesting.
- All inputs of a core function MUST come through parameters: no hidden reads
  of globals, environment variables, or files.
- Functions MUST NOT modify input arguments unless the mutation is the
  documented purpose of the function. Return new values instead.
- Make randomness explicit: pass a seed, a `numpy.random.Generator`, or a
  `torch.Generator`. Core functions do not use the global RNG.
- State transitions SHOULD be explicit (`next_state = update_state(state=state,
  batch=batch)`). Each mutable state MUST have one clear owner. No hidden global
  state.
- Configurations and experiment records SHOULD be immutable (frozen dataclass,
  tuple, frozenset).
- Performance-sensitive numerical code MAY use in-place operations when
  profiling shows a benefit. Document the mutation in the docstring.
- Names SHOULD show side effects: `compute_`/`make_` for pure functions;
  `write_`/`save_`/`load_`/`update_` for I/O or mutation.

## Classes (use selectively)

- Use a class for a stateful component with a lifecycle, resource management
  (prefer context managers), a dataset interface, a model (`torch.nn.Module`),
  a trainer or experiment runner, or a framework abstraction.
- Do not create a class only to group functions; use a module.
- Do not add manager or factory classes, abstract base classes, or class
  hierarchies with one implementation. Prefer composition over inheritance.
- Methods that contain scientific logic SHOULD call pure functions that can be
  tested without the class.

## Keep Research Code Configuration-Driven

- Reusable models, trainers, and metrics MUST be independent of a particular
  feature encoder, dataset, campaign, or machine unless that dependency is part
  of the named algorithm's contract. Keep genuine encoder-specific extraction
  and dataset-specific adapters explicit; do not relabel them as generic.
- Docstrings and comments MUST describe the actual input and behavior contract.
  Do not say a generic feature consumer requires CONCH, a dataset, or a campaign
  merely because the current experiment uses it. Put experiment choices in
  configs and experiment documentation; retain scientific-reference citations.
- Pass feature dimensions, group/patient IDs, relevance labels, and other data
  semantics explicitly. Generic training/splitting code MUST NOT infer patient
  identity from dataset-specific filename slices. Parse those in a validated
  dataset adapter. Require encoder projections only in methods that use them.
- Validate external shapes, finite values, offsets, group alignment, nonempty
  partitions, and sampling capacity before expensive work, as applicable to the
  touched boundary. Reject invalid settings clearly rather than silently changing
  the experiment. Avoid allocating full-size validation copies of large caches.

- Python method implementations expose reusable algorithmic arguments. Name
  arguments for the behavior they control, not for a paper, campaign, dataset,
  machine, or one experiment arm.
- Keep independently meaningful controls independently configurable. Do not
  introduce a campaign switch whose value silently changes several trainer
  behaviors at once.
- Let the main entry point accept a configuration file and optional explicit
  CLI overrides. Persist the fully resolved configuration, including inherited
  values, before training starts.
- Put experiment- and campaign-specific values in configuration files and
  launch scripts. A new campaign should normally add or compose configuration,
  not add a campaign branch to Python.
- A provenance label may be recorded by orchestration, but it must not be
  passed into a trainer or used to select algorithm behavior.
- No magic numbers or strings: extract them to named constants or config.

## Establish Deep-Learning Precision Once

- At the beginning of a deep-learning project, ask which training precision
  to use unless the user or project instructions already specify it. Offer
  mixed precision by default (BF16 where supported, otherwise FP16 with gradient
  scaling), full FP32, or another explicit mode. Record the confirmed choice in
  project instructions and experiment configs; reuse it without asking each run.
- Honor an already-stated user choice immediately. Precision preferences do not
  authorize changing historical results or a frozen reproduction protocol.
- Use framework autocast/AMP for mixed precision, with FP32 model/optimizer
  state and FP16 gradient scaling where applicable. Do not replace AMP by
  casting the entire training model to a low-precision dtype. Keep numerically
  sensitive operations in FP32 when necessary.
- Check device support and finite loss/gradients on a representative batch.
  Record the requested and actual precision, autocast dtype and scaler behavior.
  Report unsupported settings rather than silently selecting a different mode.
  Keep evaluation precision explicit; a training preference does not change it.

## Separate Infrastructure from Research Code

- Keep Python modules, method implementations, and experiment configuration
  independent of a particular cluster or server.
- Put scheduler directives and machine-specific choices such as host names,
  partitions, QoS, node lists, GPU requests, CPU counts, memory, and wall time
  only in batch-submission shell files.
- Plain training and analysis scripts must remain runnable outside Slurm. Do
  not inspect Slurm environment variables or hard-code cluster paths in Python.

## Dispatch by Name and Construct with Factory Functions

- Select configurable datasets, models, backbones, strategies, and similar
  components through a name-based dispatcher rather than hardcoding a concrete
  implementation in the entry point.
- Use explicit `if`/`elif` branches when the set of choices is small and
  repository conventions favor them.
- Raise a clear `ValueError` or `NotImplementedError` for unsupported names.
- Place imports lazily inside dispatch branches when implementations are
  optional, expensive, or method-specific.
- Centralize construction of shared configurable components in factory
  functions in an appropriate source module. Pass configuration into the owning
  component and let it construct its own internals when that preserves
  encapsulation.

## Signatures, Types, and Data

- Use explicit, named parameters with type hints. Never pass a dict or kwargs
  bag when the set of arguments is known. Prefer keyword-only arguments when
  there are many parameters. Defaults only for truly optional parameters; never
  mutable defaults.
- Every parameter, return value, and class attribute MUST have a type hint.
  Use modern syntax (`list[str]`, `str | None`). Never use `Any` unless
  necessary and documented.
- Use dataclasses, TypedDict, Pydantic models, or NamedTuples instead of bare
  dicts for structured data; enums for fixed sets of values.
- Naming: functions are verb phrases; variables are descriptive nouns;
  booleans use `is_`/`has_`/`should_`; avoid uncommon abbreviations.

## Errors and Documentation

- Raise specific, meaningful exceptions; never swallow exceptions silently.
- Validate inputs at the boundary. The shell validates external data (files,
  CLI, config) before it calls the core.
- Every public function has a docstring (Google or NumPy style) with what it
  does, parameters, return value, raised exceptions, and any side effects or
  mutations of arguments.

## Verify Dependencies

- Before importing a new third-party package, verify that it is available in the
  active environment or declared in the project's dependency manifest.
- If the package is genuinely required, add it to the appropriate dependency
  manifest in the same change.
- Fail clearly when a required dependency is missing. Do not add a silent
  `try`/`except` fallback that skips or degrades requested behavior.

## Format Python Consistently

- Follow PEP 8 and modern type checker recommendations.
- Format with **Ruff** (`ruff format`) and keep the project's Ruff settings in
  `pyproject.toml` (default: line length 120; lint rules `E`, `F`, `I`, `B`,
  `UP`). Do not reformat files that the change does not touch, unless the
  user asks.
- Prefer submodule imports such as `from torch import nn` over aliases such as
  `import torch.nn as nn`.
- In orchestration scripts, use uppercase string blocks as visual section
  dividers when sections improve readability:

```python
""" PARSE ARGS """

""" LOAD DATA """

""" TRAINING """
```

- Keep dispatch visible in the entry point when it expresses the program's
  high-level control flow.

## Separate deterministic data preparation from model execution

When a project reuses datasets across methods, put deterministic preparation in
an independently callable data layer and explicit preparation entry point.
Models and trainers consume a versioned prepared-data contract; they must not
silently parse raw sources, normalize IDs, invent splits, fit vocabularies, or
rebuild shared caches. Preparation owns canonical IDs and groups, fixed splits,
text transformations, feature metadata, and full validation. Keep expensive
preparation outside epoch loops and distributed rank startup.

Persist the preparation settings, relevant code/dependency identity, source and
output identities, schema, shapes/dtypes/order, and successful validation evidence.
Treat prepared resources as immutable. Runtime loaders check compatibility and
cheap mutation/shape/ID guards; changed or missing inputs fail with an explicit
preparation step, rather than silently rebuilding data. Choose integrity checks
appropriate to the storage guarantees and explain limits of metadata-only checks.

Reuse preparation and its passing checks when the relevant inputs, data code,
settings and dependencies are unchanged. A new model or model-only change does
not invalidate that evidence. Test its consumer contract and scientific behavior;
revalidate upstream data only for a changed contract, changed data/preparation,
or concrete evidence of corruption. Track these dependencies separately from
the whole model-source hash.

Keep algorithm-dependent operations explicit: stochastic patch/subcaption draws,
augmentations, trainable encoders and checkpoint-specific tokenizers can remain
runtime adapters. Record their settings and RNG ownership. This exception does
not move shared deterministic splitting or vocabulary fitting into a trainer.
For streaming or nonmaterializable data, expose the equivalent documented loader
contract rather than forcing a full persisted copy. Add a practical architecture
check against raw preparation leaking into training when the language permits it.

## Tests and Static Checking (mandatory)

Validation is mandatory, but its scope follows the affected behavior and
contracts. Run applicable checks in the project environment (the project's
conda env or uv `.venv`), on the workstation or a compute node, never on a login
node:

```bash
ruff format <changed files>      # format
ruff check <changed files>       # lint: bugs, unused names, imports, old syntax
pyrefly check <changed files>    # types
pytest <affected tests>           # behavior and affected integration contracts
```

### Select tests by impact

- Before selecting tests, identify changed symbols, their callers and affected
  data/control flow. When Graft is available, use a fresh graph and the relevant
  `graft callers <symbol> --depth all` or `graft blast` result. For unindexed or
  dynamic paths, inspect imports, config dispatch, registries and entry points
  directly. Trace output consumers, including file/cache handoffs, even when
  they are not direct callers. A missing graph edge is not evidence that a
  dependency is safe.
- During iteration, run tests for the changed behavior and affected consumer or
  boundary contracts. An unchanged file can need testing when its inputs or
  dependencies change; unrelated files do not need a rerun just for being in the
  repository. Include dtype/shape, ordering, RNG, side effects, exceptions and
  persisted state when relevant. Do not make downstream testing conditional only
  on seeing a different output in a few examples.
- Reuse passing evidence while the tested behavior, relevant dependencies,
  configuration/data and environment remain unchanged. Prose-only documentation,
  comment or formatting edits do not by themselves invalidate numerical tests;
  check affected links, schemas, builds or syntax instead where applicable.
- Run the full suite once for a completed change when shared interfaces, imports,
  packaging, dependencies or broad refactors affect many consumers, when impact
  is uncertain, or when CI/project rules require it. Do not rerun it after every
  small edit. Repeat only the checks invalidated by a new semantic change,
  failure or unresolved concern. A full suite is not automatically required for
  every narrow change or every commit.
- State the selected scope, the contract/risk it covers, and the result or reused
  evidence in the handoff or final report. Explain material gaps; never describe
  skipped tests as passed. Do not add redundant tests that mirror implementation
  or merely assert wording, formatting or other low-impact mechanical edits.

Install them as development tools of the project (for example
`pip install -e ".[dev]"` or `uv pip install -e ".[dev]"` with
`dev = ["pytest", "ruff", "pyrefly"]`). Run them inside the env
(`conda run -n <env> ...`, `.venv/bin/<tool>`, or an activated env): Pyrefly
finds the interpreter from the active conda env (`CONDA_PREFIX`) or the
project's `.venv`, and outside it checks against the wrong site-packages and
reports false missing imports.

In an existing repository with many old findings, record the baseline counts
in the project instructions, check only the changed files, and leave no new
finding in them; do not mass-fix or mass-reformat old code unless the user
asks.

- Non-trivial core logic leaves one small deterministic test with **pytest**
  (`tests/test_<module>.py`). Document nondeterminism that cannot reasonably
  be removed. A failing or skipped test is reported, never hidden.
- Never edit the tests to make them pass. Fix the code under test, or report
  the failure; change a test only when the user asks or the test itself is
  shown to be wrong, and say so in the reply.
- Run **Ruff** on changed code (`ruff check`; apply `ruff check --fix` only to
  the changed files) and fix every finding. Use `# noqa: <code>` only with a
  reason in the same comment.
- Always run **Pyrefly** on changed code (`pyrefly check` or
  `pyrefly check path/to/file.py`; install with `pip install pyrefly`,
  initialize once with `pyrefly init`). Prefer strict settings. Fix all reported
  type errors before considering the code done.
- Use `# pyrefly: ignore[...]` only temporarily with a clear reason; never leave
  permanent suppressions without justification. Prefer Pyrefly over mypy or
  pyright when both are available.
- Architecture checks are mandatory alongside format, lint, types, and behavior.
  Maintain an AST-based test that rejects CLI parsers, `main()`, execution guards,
  and imports of the command layer in the reusable package. Separately check that
  external commands have `main()` under a guard. Importing modules never starts
  work. Use the `project-scaffold` template as the starting point; adapt package
  paths and vendored exclusions, not the invariant. Ruff/Pyrefly alone do not
  enforce this boundary.
- For changes to feature/data interfaces, include a small behavioral test with
  dimensions or explicit group IDs different from the current campaign. When
  refactoring training, compare deterministic outputs before and after. Keep
  existing scientific objectives and results unchanged unless a behavior change
  is explicitly in scope.
- When a tool is not installed or cannot run, say so in the reply; do not
  claim a check that was not made.

## Code for AI Coding Agents

- Write small functions with clear contracts that a test can check alone.
- Make dependencies explicit; minimize hidden coupling between modules.
- An agent MUST be able to change scientific logic in the core without changes
  to the orchestration shell. Prefer localized changes over broad refactoring.

## Preserve Supporting Documentation

- When behavior, configuration wiring, component contracts, or randomness
  changes, locate and update any repository documentation that maps those
  concerns.
- Edit the relevant section in place rather than appending a changelog entry,
  unless the repository explicitly uses an append-only log.

## Protect Active Runs

- Before editing code, configuration, launchers, or scripts, check whether a
  local or scheduled job is using the affected working tree. Treat every file an
  active job may read, import, execute, or update as frozen. See
  `experiment-management` for the full rules.

## Review Before Handoff

Confirm that:

1. Scientific logic is in pure, tested functions; side effects are in the shell.
2. No input argument is mutated without documentation; randomness is explicit.
3. Every new third-party import is installed or declared.
4. Entry points contain orchestration rather than implementation loops.
5. Configurable components use dispatchers or factory functions instead of
   hardcoding; unsupported configuration values fail clearly.
6. Signatures are typed; structured data uses typed structures.
7. Relevant architecture or state documentation remains synchronized.
8. Active jobs and their dependency paths were checked before editing.
9. Method arguments describe independent reusable behavior, while campaign
   values live in configuration and launch files.
10. Server and scheduler details appear only in batch-submission shell files.
11. `ruff format` and `ruff check` report nothing for the changed code.
12. `pyrefly check` reports no errors for the changed code.
13. Impact-scoped `pytest` checks pass or valid passing evidence is reused.
    Include architecture checks when boundaries change, and a final full suite
    when the breadth/risk requires it. New nontrivial core logic has a useful
    deterministic behavioral test.
14. Source modules contain no CLI; public functions accept explicit typed inputs.
    External commands own parser/config/record orchestration and have guards.
15. Generic code and its documentation do not depend on the current encoder,
    dataset, or campaign. Dataset adapters own ID parsing; configs own choices.
