---
name: agents-collab
description: Obtain authorized independent review from Claude Code or Codex. Use for critique, disputed decisions, or a requested council.
---

# Independent review

Use only when peer delegation is authorized. The calling agent stays responsible
for the task. Choose the smallest independent check that can resolve the issue.

1. Define the question, relevant evidence, and review criteria. Give each
   reviewer equivalent inputs and avoid revealing the preferred answer when
   independence matters. Limit what is shared to authorized material.
2. Use an available noninteractive runner such as `claude -p` or `codex exec`.
   Give the reviewer a bounded task, with read-only review by default and no
   further delegation. For an authorized council, obtain the requested views
   independently before comparing them.
3. Verify proposed changes against sources, code, or targeted tests. Return
   findings, agreement and disagreement, and the evidence that resolves them.
   Refer remaining scientific or scope decisions to the researcher. Stop after
   the requested review and report unavailable reviewers or unmet checks.
