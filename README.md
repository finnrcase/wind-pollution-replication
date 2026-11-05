# Wind and pollution replication — preparation

UCLA Econ 430 replication of Kevin Novan (2015), *Valuing the Wind*, AEJ: Economic Policy 7(3), 291–326. Planned scope: Table 3's six emissions regressions and Figure 1. See [sources](references/SOURCES.md) and [assignment mapping](PLAN.md).

## Install and open

Python 3.12 is recommended. A project-local `.venv` has been created. In VS Code install the Python and Jupyter extensions if needed and select `.venv/Scripts/python.exe` as the notebook kernel.

For a new checkout, from the project root in PowerShell:
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/record_sources.py
.\.venv\Scripts\python.exe scripts/verify_notebooks.py
```
If Python is unavailable but `uv` is installed, use `uv venv --python 3.12 .venv` followed by `uv pip install --python .venv/Scripts/python.exe -r requirements.txt`. Activation is optional. On macOS/Linux use `.venv/bin/python`. Notebook paths work from the project root or `notebooks/`.

Open notebooks in order:
1. `00_setup_and_sources.ipynb` — question, citation, imports and paths.
2. `01_data_import_audit.ipynb` — actual data loader and non-destructive audit.
3. `02_table3_replication.ipynb` — model and comparison plan only.
4. `03_figure1_and_robustness.ipynb` — figure, diagnostics and sensitivity plan only.
5. `04_report_outline.ipynb` — report and submission checklist.

## Current status

Preparation scaffold complete. Available paper is the July 24, 2014 author manuscript; the published PDF requires access. Official dataset, Stata code and README require ICPSR login and have not been downloaded or read. Follow the exact links and destinations in SOURCES.md. Actual data dimensions, years, missingness, duplicates, variable mapping, transformed variables and original DF formula remain unverified. Notebook 01 reports this blocked state explicitly. No simulated data, regressions, robustness results or conclusions have been added.

`data/raw/` preserves originals; `data/processed/` holds derived audit files. Generated tables/figures belong in `outputs/`. PDFs, datasets, environments, caches and outputs are excluded from Git. Source checksums are in `references/source_manifest.json`. Do not rerun `build_notebooks.py` after editing notebooks: it regenerates their outlines.

Git author settings were already configured and retained. GitHub CLI is missing, so authentication could not be checked and no repository was created or pushed. To finish after installing the CLI:
```powershell
winget install --id GitHub.cli --exact
# Open a new terminal, then:
gh auth login --hostname github.com --web
gh auth status
gh repo create wind-pollution-replication --private --source . --remote origin --push
```
Confirm `gh api user --jq .login` is your personal account before creating the repository. Existing local commits can be pushed with these commands; no force push is needed.
