---
name: experiment-management
description: Plan, run, and report reproducible research experiments, evaluations, baselines, and ablations. Use for experiment design, run configuration, result records, and experiment logs.
---

# Experiment management

Turn an approved research question into a comparison that can be interpreted and
reproduced. Use the project's established launcher, record schema, and paths.

## Check the plan

Use `research-methods` when the question, design, or analysis needs review.
Execute the authorized plan. Use a suitable baseline and matched data, splits,
and evaluation where the comparison requires them. Select thresholds on
training or designated development data and reserve the final test set.
Label oracle comparisons as diagnostics.

## Prepare and record the run

- Use reusable entry points and versioned configs. Resolve defaults and explicit
  overrides in the external command. Keep campaign labels out of method logic and
  machine allocation in launch files. Put reusable notebook logic in the source
  package before relying on it as a baseline.
- Use the prepared-data contract in `research-engineering`. Record the validated
  artifact IDs and checks. Keep diagnostic operations from changing training RNG.
- Before expensive work, write one authoritative record under a collision-safe
  run ID using the project generator or the default `YYMMDD-HHmmss-xxxx`.
  Capture resolved settings, code and input identity, environment, device,
  seeds, split, method, input and output paths, and actual training and evaluation
  precision when relevant. Use the established layout or default to
  `local/<stage>/<run_id>/record.json` with outputs in the same run directory.
  Retain existing records such as `local/experimental_settings/{exp_id}.json`.
- Check estimated compute, storage, and quota. Submit an authorized, ready job
  through the existing launcher. On managed compute use the scheduler, an isolated
  source snapshot, and recorded job IDs. Record the job ID, intention, config, and
  output location in `local/logs` when required by the project. Check the first
  saved output of long jobs.

## Do Not Touch Files a Running Job Depends On

Identify dependencies of active runs before editing. Freeze their code, scripts,
configs, inputs, and mutable state. Use an isolated snapshot for concurrent work,
with separate writable outputs. Limit provenance guards to actual dependencies. On
failure, check what completed and which jobs are blocked. Cancel, restart, or
resubmit only within authorization. Record interruption and give a resubmission a
new traceable ID.

## Close and interpret the run

- Preserve settings and record results or a structured failure in the same record.
  Keep successful and failed terminal states distinct. For success include saved
  metric history, final metrics, separately labeled best metrics where useful,
  runtime, and artifact paths. For failure retain the error, traceback, and
  relevant partial-output status.
- Keep metric definitions and averaging stable. Represent undefined values using
  the project's schema and distinguish them from zero. Append completed successful
  runs to the established success index or `local/exp_log/experiments.md` with ID,
  setup, scale, runtime, final metrics, and record location. Failed runs retain
  their own records.
- Verify counts, joins, and metric calculations against saved artifacts. Check a
  changed pipeline against a trusted run when it affects comparability. Explain
  any material difference and identify stale, failed, and excluded runs and the
  reason for exclusion.
- Use the **Report contract** in `research-reporting/SKILL.md` in the same skills directory. Link authoritative records and provide reproduction commands. Distinguish completed work products from what the evidence established, ruled out, or left open. Diagnose the cause of a blocker before proposing an adjustment. [Noy, *Project Management for Researchers*, worksheets 1.2, 7.2, and 8.1–8.4](https://www.shirinoy.com/_files/ugd/096486_0975c66c1d8d4057b3bced157ac4f172.pdf)
- Verify the record and its evidence before handoff. Use `research-reporting` for
  findings and `handoff` for session state.

## Keep the Workspace Tidy

Use the project's run, scratch, and report folders. Copy cited evidence and
figures into reports when needed. Retain run records. Prune only authorized,
uncited outputs past retention and outside active or queued job dependencies. For
authorized data moves, verify the destination before removing the source and
preserve recorded paths when required. Update public mirrors only when authorized.
Copy reviewed evidence, check for secrets, private identifiers, and tracebacks,
and document any transformations.
