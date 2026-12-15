---
name: research-engineering
description: Implement, review, or refactor research software. Use for callable libraries, configuration, prepared data, prototypes, code maps, and validation by impact.
---

# Research software

Start with the requested behavior, project contracts, and evidence of how the
code is called. State material assumptions. Make the smallest change that
satisfies the behavior and verify it through its normal entry point.

## Engineering principles

- Keep scientific computation callable, with explicit inputs and owned state.
  Separate side effects and orchestration from computation. Imports should not
  start work. Keep machine allocation and campaign labels from selecting
  scientific behavior.
- Preserve material contracts. Use deterministic checks where they can verify
  behavior and base validation on affected callers, persisted outputs, and
  state. Apply `experiment-management` safeguards to active runs.

## Project conventions

Use the project's entry points, configuration, tools, and artifact paths. The
bundled Python scaffold puts guarded CLI commands outside the source package and
uses Ruff, Pyrefly, and pytest. For a new deep-learning setup, establish training
precision with the researcher if unspecified. Check hardware support and finite
loss and gradients, use framework AMP and scaling as appropriate, and record
actual training and evaluation precision. Escalate changes to an approved
precision protocol.

## Data and traceability

- Expose deterministic preparation separately from training. Record raw input,
  transformation, dependency, split, and output identities, schema, and
  validation. Preserve raw inputs where permitted and treat prepared artifacts as
  immutable. Loaders check compatibility and fail explicitly. Reuse upstream
  validation when preparation and its contract are unchanged.
- Document equivalent contracts for streams. Keep stochastic draws,
  augmentations, learned components, and model-dependent tokenization explicit.
  Record RNG ownership and keep observations from perturbing scientific state.
- When a change affects an existing research map, update the algorithm and
  deviations, configuration, data/control flow, RNG consumption, or trusted
  result lineage that actually changed. Trace through indirect consumers, files,
  caches, and dynamic registries. Add a map only when a material dependency
  cannot be verified easily from the code.

## Prototype or verify

- For an isolated prototype, use the existing project convention or
  `poc/<YYMMDD>-<slug>/`. Record the question, time limit, test, and run
  command. Main code must not depend on the prototype. Label outputs exploratory.
  At the limit, report the result under the report contract and propose
  promotion or archive. Reproduce a promoted result in the normal pipeline.
  Delete only with authorization.
- Run project formatting, lint, types, architecture checks, and tests in its
  environment. Use an up-to-date dependency graph when available. Cover affected
  callers, data schemas, ordering, dtype/shape, RNG, errors, persisted state,
  and consumer contracts as applicable. Prefer deterministic checks.
- Reuse valid passing evidence. Run the full suite for broad or uncertain
  impact or when CI requires it. For prose-only changes check links and syntax
  as relevant. Update tests when a verified contract changes, never to hide a
  failure. Report failures, applicable checks not run, and remaining risk.

Sources: [Wilson et al., “Good Enough Practices in Scientific Computing”](https://doi.org/10.1371/journal.pcbi.1005510), [The Turing Way, Research Data Management](https://book.the-turing-way.org/reproducible-research/rdm/), and [Karpathy's coding observations](https://x.com/karpathy/status/2015883857489522876).
