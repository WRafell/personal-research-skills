---
name: research-reporting
description: Record dated findings and produce evidence-backed research reports, figures, shareable digests, or HTML briefings. Use saved experiment records and distinguish completed work from scientific progress.
---

# Research reporting

Use the requested audience, scope, format, and authoritative records. Make the
artifact understandable on its own. Report discrepancies or missing evidence
instead of filling gaps.

## Report contract

1. Lead with the current answer and the question. Explain the design, data,
   independent units, baseline, and comparisons that matter. Label exploratory
   or post-hoc work.
2. Report saved values, scope, uncertainty, and result state. Include null,
   mixed, and adverse findings. Distinguish completed outputs from what the
   evidence established, ruled out, or left inconclusive.
3. Separate observations from interpretation. State limits where they change
   meaning and cite inspectable evidence. Exploratory and prototype results can
   support claims about what was observed or shown feasible under the tested
   conditions. State material uncertainty. To confirm an exploratory finding,
   use an independent, prespecified test or an analysis that accounts for the
   selection. Association alone cannot establish causation. A
   non-significant result alone cannot establish equivalence.
4. Check each value and status against its source. Keep references last and
   apply the artifact's access rules. Update only artifacts within scope.

### Statistical reporting

State the target quantity, metric, population or split, sample size, and units.
Describe relevant pairing, grouping, repeats, and seed or run variation. For
estimation, give the estimate and uncertainty and identify interval type,
level, and method when used. For tests, state the null, method, results, and
applicable multiplicity adjustment. For Bayesian analyses, report priors,
posterior summaries, and relevant diagnostics. For descriptive work, give
counts, summaries, and spread without implying inference.

For figures, plot the quantity that answers the question. Label units, define
colors and uncertainty, and distinguish sample spread from uncertainty in an
estimate. Use readable, accessible encodings. Check values, scales, labels,
and links against records before delivery.

Methods: [ASA statement on p-values](https://doi.org/10.1080/00031305.2016.1154108), [Kruschke, Bayesian reporting guidelines](https://doi.org/10.1038/s41562-021-01177-7), and [Wilke, “Visualizing uncertainty”](https://clauswilke.com/dataviz/visualizing-uncertainty.html).

## Choose the artifact

- **Dated note.** Append to `docs/research-notes/YYYY-MM-DD.md` under
  `## [YYYYMMDD-HH:mm:ss] <short title>` in project time. Append corrections.
  Keep operational session state in `handoff`.
- **Internal report.** Use project paths. Cite exact authoritative record and
  diagnostic locations. Add summaries, tables, and figures when they help verify
  the result.
- **Shareable digest.** Write `docs/digests/<YYYYMMDD>-<slug>/digest.md` or
  `digest.tex` as requested. Use in-scope notes, handoff entries, and underlying
  records. Use an `assets/` folder for figures and relative references. Replace
  private locators with meaningful descriptions. Verify citations and compile
  LaTeX when available. Keep source records intact.
- **HTML briefing.** Use the project pages folder. Read
  [HTML delivery](references/html.md) for structure and browser checks.

For shareable artifacts, inspect text and visuals for private paths, host or
user names, and internal identifiers. Stop after verifying the requested
artifact. Publication requires authorization.
