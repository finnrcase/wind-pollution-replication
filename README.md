# Wind and pollution replication

UCLA Econ 430 replication of Kevin Novan (2015), *Valuing the Wind*, AEJ: Economic Policy 7(3), 291–326. Planned scope: Table 3's six emissions regressions and Figure 1. See [sources](references/SOURCES.md) and [assignment mapping](PLAN.md).

## Install and open

Python 3.12 is recommended. Create a project-local `.venv` for each checkout. In VS Code install the Python and Jupyter extensions if needed and select `.venv/Scripts/python.exe` as the notebook kernel.

For a new checkout, from the project root in PowerShell:
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/record_sources.py
.\.venv\Scripts\python.exe scripts/verify_notebooks.py
```
If Python is unavailable but `uv` is installed, use `uv venv --python 3.12 .venv` followed by `uv pip install --python .venv/Scripts/python.exe -r requirements.txt`. Activation is optional. On macOS/Linux use `.venv/bin/python`. Notebook paths work from the project root or `notebooks/`.

## Notebook index and review rotation

| Notebook | Question / scope | Points | Owner role | Reviewed by role |
|---|---|---:|---|---|
| [00 — Setup and sources](notebooks/00_setup_and_sources.ipynb) | Shared paths, dependencies, sources | — | Shared | Shared |
| [01 — Original study summary](notebooks/01_question1_original_study_summary.ipynb) | Question 1 | 15 | Questions 1 and 5 owner | Question 4 owner |
| [02 — Data acquisition and description](notebooks/02_question2_data_acquisition_and_description.ipynb) | Question 2 | 20 | Question 2 owner | Questions 1 and 5 owner |
| [03 — Replication analysis](notebooks/03_question3_replication_analysis.ipynb) | Question 3: Table 3 and Figure 1 | 30 | Question 3 owner | Question 2 owner |
| [04 — Critical evaluation and robustness](notebooks/04_question4_critical_evaluation_and_robustness.ipynb) | Question 4 plus separate Diagnostics & Robustness rubric category | 25 + 20 | Question 4 owner | Question 3 owner |
| [05 — Conclusion and reflection](notebooks/05_question5_conclusion_and_reflection.ipynb) | Question 5 | 10 | Questions 1 and 5 owner | Question 4 owner |

Total: **120 points**. Allocations were supplied by the user; verification against the missing assignment PDF is pending. Questions 1 and 5 have the same owner but separate notebooks. Names remain **Unassigned**; edit each notebook's opening Markdown header to record the owner, assigned reviewer, actual reviewer, review date, and status. Detailed status belongs in those headers.

Allowed statuses: **Not started**, **In progress**, **Ready for review**, **Changes requested**, **Complete**. Restructuring does not complete an assignment question. Written review checks accuracy and support from the paper and our results; technical review also reruns the code. Only the actual reviewer records sign-off after resolving comments.

Start with shared setup. Question 1 can start with the original paper; analysis proceeds **Question 2 → Question 3 → Question 4**, and Question 5 follows the findings. Each notebook loads its own required inputs in a fresh kernel. Keep shared loading, sample-selection, and estimation functions in `scripts/`; the original-data reader is `project.load_original_data`. Do not rely on another notebook's live session or copy shared analysis functions between notebooks.

## Current status

Organizational scaffold only; unfinished analysis remains unfinished. The assignment PDF, `Project2 (1) (1).pdf`, is absent. Each question has clearly labelled placeholders for exact instructions and provisional subpart labels from PLAN.md. Restore that PDF and transcribe every question and subpart word for word before finalizing the response structure. Do not substitute the planning summaries for exact assignment wording.

The July 24, 2014 author manuscript was downloaded during earlier preparation, but it and the assignment PDF are **not present in this checkout**. The published paper is also absent. Official dataset, Stata code and README are missing; earlier download attempts required ICPSR login. Follow the exact links and destinations in [SOURCES.md](references/SOURCES.md). Source manifest entries and retained notebook outputs are historical records, not proof of present file availability or current execution. Actual data dimensions, years, missingness, duplicates, variable mapping, transformed variables and original DF formula remain unverified. Question 2 reports missing data explicitly. No simulated data, regressions, robustness results or conclusions have been added.

`data/raw/` preserves originals; `data/processed/` holds derived audit files. Generated tables/figures belong in `outputs/`. PDFs, datasets, environments, caches and outputs are excluded from Git. Historical source checksums are in `references/source_manifest.json`; refresh it after restoring sources. Git author settings are retained. Private repository: https://github.com/finnrcase/wind-pollution-replication . Each teammate needs their own environment and ignored source files.

## Verification and safe scaffolding

`python scripts/verify_notebooks.py` validates all six notebooks, their question headers and required sections, code syntax, and the separate diagnostics category. It executes available code in an independent fresh kernel per notebook, without overwriting saved outputs or review records. Comments/TODOs are reported as unfinished rather than estimated results. Exit **0** means the requested checks passed, **1** means a validation/execution failure, and **2** means missing inputs block substantive verification. A missing-data guard running successfully is **not** a successful data audit.

Use `--validate-only` for structural checks, or `--cwd root` to check fresh-kernel execution from the project root instead of `notebooks/`. See [verification records](references/VERIFICATION.md) for checks actually performed and remaining blockers.

`python scripts/build_notebooks.py` now creates **missing blank shells only** and always preserves existing notebook bytes. It cannot regenerate this project's substantive content. Use `--output-dir .venv/notebook-preview` to preview empty organizational templates elsewhere. Recover accidentally deleted work from Git rather than expecting the builder to restore it.

## Final report and teammate updates

Assemble reviewed sections in **Questions 1–5 order**, with Table 3 and Figure 1 in Question 3 and the separate 20-point Diagnostics & Robustness section inside the Question 4 contribution. Use one shared reference list and the [submission checklist](PLAN.md#report-assembly-and-submission). Keep ownership/checklist scaffolding out of the final narrative; retain citations, labelled tables/figures, and required appendices. Export the assembled report to PDF or HTML and include reproducible Python source.

After the restructuring PR is merged, teammates should commit their current work (or stash it with `git stash push -u`), then run:

```powershell
git switch main
git pull --ff-only origin main
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/verify_notebooks.py
```

Create `.venv` first if needed. If work was stashed, reapply it with `git stash apply` and move any edits from the retired notebooks into the appropriate question notebook before resolving conflicts. The stash remains until you explicitly drop it after checking your work. Restore ignored datasets/PDFs separately, select the project kernel, and coordinate role names in the notebook headers. No merge or force-push is performed automatically.
