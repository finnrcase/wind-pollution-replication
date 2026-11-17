# Project plan and assignment mapping

Assignment: `Project2 (1) (2).pdf`, UCLA Economics 430, Dr. Rojas, Fall 2026, due December 4, 2026. All six pages were inspected in the current checkout. Question wording, subpart labels, points, and submission requirements were verified; the transcription is in `references/assignment_questions.json`. Q1 15, Q2 20, Q3 30, Q4 25, Q5 10, plus Diagnostics & Robustness 20: **120 total**. The summaries below remain paraphrased project plans rather than assignment quotations. Actual estimation, robustness results, interpretation and conclusions remain for later.

At the user's request, question notebooks now contain only the team header and assignment text. The earlier audit code, methodological notes, and response scaffolds remain recoverable in commit `9903e03`. The planning table below describes intended work, not code currently present in the trimmed notebooks.

1. Restore the paper and official sources. The local environment and assignment PDF are now available. Keep originals unchanged and record provenance/checksums.
2. Question 1 can start with the paper. Read original README/code, then complete Question 2's audit, variable/time mapping, sample flow, and descriptive comparisons.
3. Complete Question 3's six Table 3 models and Figure 1, using the documented sample and shared functions in `scripts/`.
4. Complete Question 4's evidence-backed critique and separate Diagnostics & Robustness category against the Question 3 baseline.
5. Write Question 5 after the findings; review each contribution, assemble in Questions 1–5 order, and export the final report.

## Ownership and review

Names are unassigned. Detailed status and actual review records live in the editable opening Markdown cell of each question notebook. Statuses: Not started; In progress; Ready for review; Changes requested; Complete. Scaffold creation is not assignment completion. Only the actual reviewer records sign-off.

| Owner role | Owns | Reviews |
|---|---|---|
| Questions 1 and 5 owner | Questions 1 and 5, in separate notebooks | Question 2 |
| Question 2 owner | Question 2 | Question 3 |
| Question 3 owner | Question 3 | Question 4 |
| Question 4 owner | Question 4 and separate diagnostics category | Questions 1 and 5 |

Written review checks accuracy and support from the paper and our results; technical review additionally reruns relevant code in a fresh kernel. Resolve comments before the reviewer records their name/date. Every notebook loads its own inputs; no shared live notebook state. Put reusable loading, sample-selection, and estimation functions in `scripts/`.

## Assignment mapping — paraphrased planning notes

Notebook filenames and links are in the [README index](README.md#notebook-index-and-review-rotation). Question/subpart labels and points have been checked against the current assignment PDF. Tasks below are our project-specific plans.

| Assignment requirement | Planned location / work | Status |
|---|---|---|
| Paper selection: reputable journal, regression, accessible data, feasible scope, economic relevance, recent paper | Shared setup; 2015 AEJ: Economic Policy paper, six Table 3 models and Figure 1 | Selected; source files missing |
| 1(a–f), study summary (15): question, motivation, theory, methods, variables, author findings, contribution | Question 1; explain dispatch/substitution theory; cite and distinguish author findings from ours | Outline; summary writing later |
| 2(a), provenance | Question 2, SOURCES.md and source_manifest.json | Historical manuscript checks retained; all source files currently absent |
| 2(b,d), cleaning/merging/transformation and variable construction | Question 2 dictionary; inspect supplied transformations and original code; log every later change | Earlier audit scaffold in Git history; no observations changed |
| 2(c), descriptive statistics for every model variable and comparison with original means, distributions, sample sizes | Question 2; matched-sample summary comparison with explanations for discrepancies | TODO after data access and variable mapping |
| 2(e), missing data | Question 2 counts and percentages; follow documented original treatment later | Blocked pending actual data |
| 3(a,b), exact model and professional results (30 total for section 3) | Question 3; six models, FE, HAC, DF and table formatting | Outline only; code details unverified |
| 3(c,d), coefficients, SE, R²/fit, significance, signs, percentage differences, replication success | Question 3 comparison table; use consistent R² definition and version-labelled benchmarks | TODO |
| 3(e), discrepancy investigation | Question 3: sample period/version, missing values/variables, ambiguities, software defaults, implementation/original errors | TODO |
| Rubric diagnostics and robustness (20) | Separate section in Question 4: residual plots, ACF, heteroskedasticity/serial dependence, influence, HAC lags, demand degree, FE, subperiods, tails and dynamics | Outline only; additional to numbered Question 4 |
| Figure 1 scoped extension | Question 3: nonlinear marginal effects, units, wind quantiles, demand grid, uncertainty | Outline only |
| 4(a–c), critical evaluation (25): agreement, challenged findings, magnitude, policy, external validity, improvements/alternative methods or data | Question 4; separate causal assumptions from empirical evidence | TODO after results |
| 5(a–d), conclusion/reflection (10): summary, paper quality/contribution, learning, transparency/data availability | Question 5 | TODO after results |
| Submission: citation, question, data, methodology, comparisons, critique, robustness, agreement/disagreement, Python source, paper PDF appendix | Project-wide checklist below | Pending final report |
| One report per group, all member names, PDF or HTML only; review syllabus Assignment Policies | Assembly below; add names and export final report; obtain syllabus policies | TODO; syllabus not provided |
| Academic integrity | All notebooks/report: own wording, citations, distinguish original and replicated work, quote copied text explicitly | Required throughout |

The assignment states no report length limit. Syllabus Assignment Policies still need review. Obtain the published PDF for the required original-paper appendix, or confirm whether the clearly labelled manuscript is acceptable.

Blocking source work: read original README/code, complete actual data import, select documented time key, finalize dictionary and DF adjustment, and reconcile raw years with the 2007–2011 / 43,794 estimation reference. Never force raw data to that count. Then run descriptive comparisons before any regression work.

## Report assembly and submission

Assemble Questions 1–5 in order: study summary; data documentation and descriptive comparisons; Table 3 and Figure 1 with discrepancy investigation; critical evaluation with a clearly separate Diagnostics & Robustness section; conclusion and reflection. Question 4 policy implications must distinguish short-run marginal effects from broader welfare claims. Keep administrative headers, placeholders and checklists out of the final narrative. Include one references section, labelled original-versus-replicated tables/figures, all group names, and the paper appendix. Export the assembled report to PDF or HTML and supply the reproducible Python source. No automated report export is implemented by this organizational change.

Submission checklist retained from the former report outline:

- [ ] Final report meets the assignment's format requirements and any syllabus requirements.
- [ ] Python code/notebooks included and reproducible in a fresh environment.
- [ ] Original paper included as the required appendix; use the published paper if obtained, otherwise clearly label the manuscript and confirm acceptability.
- [ ] References, source versions and data access instructions included.
- [ ] Tables and figures labelled; original versus replicated values distinguished.
- [ ] Diagnostics, robustness, critical discussion, conclusion and reflection completed later.
- [ ] Follow the assignment submission instructions; no data redistribution without checking terms.
- [ ] All owner/reviewer roles chosen, actual reviewer checks completed, and comments resolved.
- [ ] Review syllabus Assignment Policies.
