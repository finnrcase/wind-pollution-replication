# Preparation and assignment mapping

Assignment: `Project2 (1) (1).pdf`, UCLA Economics 430, Dr. Rojas, Fall 2026. Due December 4, 2026. All six pages read. Preparation only: actual estimation, robustness results, interpretation and conclusions remain for later.

1. Organize environment, sources and path helpers.
2. Obtain original sources, audit unchanged data, document sample and transformations.
3. Prepare outlines and verify notebooks; commit locally, push only when CLI authentication is available.

| Assignment requirement | Planned location / work | Status |
|---|---|---|
| Paper selection: reputable journal, regression, accessible data, feasible scope, economic relevance, recent paper | 00; 2015 AEJ: Economic Policy paper, six Table 3 models and Figure 1 | Selected; original downloads require login |
| 1(a–f), study summary (15): question, motivation, theory, methods, variables, author findings, contribution | 00 and 04; explain dispatch/substitution theory; cite and distinguish author findings from ours | Outline; summary writing later |
| 2(a), provenance | SOURCES.md and source_manifest.json | Manuscript downloaded and checked; dataset/code/README pending |
| 2(b,d), cleaning/merging/transformation and variable construction | 01 dictionary; inspect supplied transformations and original code; log every later change | Audit scaffold; no observations changed |
| 2(c), descriptive statistics for every model variable and comparison with original means, distributions, sample sizes | 01 then 04; matched-sample summary comparison with explanations for discrepancies | TODO after data access and variable mapping |
| 2(e), missing data | 01 counts and percentages; follow documented original treatment later | Ready to run on actual data |
| 3(a,b), exact model and professional results (30 total for section 3) | 02; six models, FE, HAC, DF and table formatting | Outline only; code details unverified |
| 3(c,d), coefficients, SE, R²/fit, significance, signs, percentage differences, replication success | 02 comparison table; use consistent R² definition and version-labelled benchmarks | TODO |
| 3(e), discrepancy investigation | 02/04: sample period/version, missing values/variables, ambiguities, software defaults, implementation/original errors | TODO |
| Rubric diagnostics and robustness (20) | 03: residual plots, ACF, heteroskedasticity/serial dependence, influence, HAC lags, demand degree, FE, subperiods, tails and dynamics | Outline only |
| Figure 1 scoped extension | 03: nonlinear marginal effects, units, wind quantiles, demand grid, uncertainty | Outline only |
| 4(a–c), critical evaluation (25): agreement, challenged findings, magnitude, policy, external validity, improvements/alternative methods or data | 03/04; separate causal assumptions from empirical evidence | TODO after results |
| 5(a–d), conclusion/reflection (10): summary, paper quality/contribution, learning, transparency/data availability | 04 | TODO after results |
| Submission: citation, question, data, methodology, comparisons, critique, robustness, agreement/disagreement, Python source, paper PDF appendix | 04 checklist | Pending final report |
| One report per group, all member names, PDF or HTML only; review syllabus Assignment Policies | 04; add names and export final report; obtain syllabus policies | TODO; syllabus not provided |
| Academic integrity | All notebooks/report: own wording, citations, distinguish original and replicated work, quote copied text explicitly | Required throughout |

The rubric totals 120 points, including a separate 20-point Diagnostics & Robustness category that is not a numbered component in the earlier list. Cover it explicitly. No report length limit is stated in the assignment. Obtain the published PDF for the required original-paper appendix, or confirm whether the clearly labelled manuscript is acceptable.

Blocking source work: read original README/code, complete actual data import, select documented time key, finalize dictionary and DF adjustment, and reconcile raw years with the 2007–2011 / 43,794 estimation reference. Never force raw data to that count. Then run descriptive comparisons before any regression work.
