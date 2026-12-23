---
name: cluster-ssh-execution
description: Inspect or use a project's configured SSH and Slurm environment from a local agent. Use for remote state, code sync, submissions, monitoring, and result retrieval.
---

# Cluster SSH execution

Keep the agent local. Use one-shot SSH for brief control operations and Slurm for
compute. Do not launch an agent, Python workload, test suite, or sustained
monitor on a login host.

1. Resolve the SSH alias and same-project worktree from the request or project
   instructions. Check the alias with `ssh -G` and verify remote identity, Git
   root, and repository before acting. Ask for missing target information.
2. Before compute, check branch, commit, dirty files, and the source the job will
   actually read. Sync only within authorization. Use a clean fast-forward or
   isolated snapshot. Stop on dirty or diverged shared state. Never force,
   discard remote work, or transfer credentials or environments as source.
3. Keep machine allocation and environment setup in submission files. Respect
   a fixed resource request. For an unfixed request verify QoS and limits with
   `sacctmgr show qos` and inspect capacity with `sinfo` or `squeue`. A limit
   conflict needs a decision before changing resources.
4. Name every Slurm job `<project folder>-<random number>`, for example
   `my-project-48213`, with the folder name unabbreviated. Draw a new number
   for each submission. Put the stage or variant in run arguments or output paths.
   Submit authorized work through the existing launcher. Record job ID, source
   identity, configuration, and output path. Use one-shot `squeue` or `sacct`
   checks. Report blocked jobs without mutating them outside authorization.
5. Retrieve results non-destructively and use `experiment-management` to
   verify them. Stop when the requested check or operation is confirmed, or
   report the exact blocker and job state.
