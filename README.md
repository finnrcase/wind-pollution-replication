# Wind generation and power-sector emissions

We replicated Kevin Novan’s study of how wind generation affects power-sector emissions for our UCLA Economics 430 project. The question matters because the pollution avoided by an additional MWh of wind depends on which generators reduce their output, shaping the environmental value of renewable energy policy.

## Results we can verify

**Our six Table 3 wind coefficients differ from the original estimates by less than 0.04%.** Using 43,794 hourly observations from 2007–2011, we reproduce the negative signs and 1% significance of the CO₂, NOₓ, and SO₂ estimates for ERCOT and ERCOT plus SPP. Our comparison uses the **July 24, 2014 author manuscript** of *Valuing the Wind: Renewable Energy Policies and Air Pollution Avoided*, subsequently published in *AEJ: Economic Policy* (2015); we have not verified these comparisons against the final published tables.

Accounting for absorbed fixed effects in the degrees-of-freedom correction brings five of six Newey–West standard errors within the manuscript’s rounding precision, while ERCOT-plus-SPP CO₂ remains unresolved at approximately 0.0097 versus 0.009. The estimates and checks are visible in [Notebook 3](notebooks/03_question3_replication_analysis.ipynb) and [our independent replication](notebooks/03_5_question3_independent_check.ipynb).

**Our 2024 extension is also executed and verified:** the ERCOT-only wind coefficient is −0.4958 short tons CO₂/MWh (SE 0.0099; N = 8,783), compared with −0.6281 (SE 0.0079; N = 43,794) historically. [Notebook 6](notebooks/06_modern_ercot_extension.ipynb) follows through on Question 4(c), using public EIA-930 data, matched mass units, sample-specific fixed-effect corrections, and a 24-hour Newey–West lag measured in elapsed UTC hours. The modern coefficient is about 21% smaller in magnitude; EIA’s generation-based CO₂ estimates differ from Novan’s plant emissions data, and this comparison cannot establish that changes in the generation mix caused the coefficient to move.

## Explore the notebooks

| Notebook | What we document |
| --- | --- |
| [00 — Setup and sources](notebooks/00_setup_and_sources.ipynb) | Environment checks and original source links. |
| [01 — Study summary](notebooks/01_question1_original_study_summary.ipynb) | Research question, economic motivation, methods, and variables; written analysis in progress. |
| [02 — Data preparation](notebooks/02_question2_data_acquisition_and_description.ipynb) | Sample restrictions, missing-value and timestamp audits, descriptive statistics, and the historical regression sample. |
| [03 — Replication analysis](notebooks/03_question3_replication_analysis.ipynb) | Six Table 3 regressions, comparison tables, and investigation of the standard-error discrepancy. |
| [03.5 — Independent replication](notebooks/03_5_question3_independent_check.ipynb) | Rebuilds the historical sample, repeats all six regressions, and checks the correction against Novan’s Stata code. |
| [04 — Critical evaluation](notebooks/04_question4_critical_evaluation_and_robustness.ipynb) / [04.5 — Independent check](notebooks/04_5_question4_independent_check.ipynb) | Evaluation and robustness prompts; discussion scaffolds rather than completed robustness results. |
| [05 — Conclusion and reflection](notebooks/05_question5_conclusion_and_reflection.ipynb) | Findings notes and reflection prompts; draft, not an executable analysis. |
| [06 — Modern ERCOT extension](notebooks/06_modern_ercot_extension.ipynb) | Completed historical/2024 CO₂ comparison, cleaning audit, confidence intervals, and generation-mix context for Question 4(c). |

**Figure 1 remains unimplemented.** The current figures show regression comparison tables; they do not reproduce Novan’s Figure 1 on heterogeneous emissions offsets.

## Reproduce the results

Use Python 3.12 or later. From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter notebook
```

Select the project `.venv` kernel. On macOS/Linux, use `.venv/bin/python` in place of `.\.venv\Scripts\python.exe`.

For the shortest reproduction path, restart the kernel and run all cells in **Notebook 3.5**, then do the same in **Notebook 6**. Both load their own inputs. The original [Stata dataset](data/raw/Valuing_the_Wind_Dataset.dta) and [estimation code](references/Valuing_the_Wind_Estimates.do) are included; Notebook 6 downloads and caches the public EIA workbooks on its first run, so internet access is required. Its saved run includes covariance checks against statsmodels and exact timestamp pairs. Raw sources remain intact; derived datasets and tables are written to `data/processed/` and are ignored by Git.

To rerun Notebook 3’s full comparison workflow, run Notebook 2 first, install the additional imports below, and save the linked author manuscript as `data/raw/manuscript.pdf` before extracting its tables:

```powershell
.\.venv\Scripts\python.exe -m pip install linearmodels pdfplumber
.\.venv\Scripts\python.exe src/extract_tables.py --pdf data/raw/manuscript.pdf
```

Notebook 3 reads the resulting Table 3 CSV from `data/processed/Extracted_tables/`. The extracted tables and paper PDF are not included in Git. The repository-wide notebook validator still targets an older notebook layout; it is not the verification route for the current notebook set.

## Paper and data

- [Published article — Novan (2015), *AEJ: Economic Policy* 7(3), 291–326](https://www.aeaweb.org/articles?id=10.1257/pol.20130268).
- [July 24, 2014 author manuscript — our comparison version](https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf).
- [Official AEA/openICPSR replication package, V1](https://doi.org/10.3886/E114582V1), drawing on ERCOT generation, EPA emissions monitoring, and FERC demand data; [historical source checksums](references/source_manifest.json).
- [EIA-930 documentation](https://www.eia.gov/electricity/930-content/about.html) and public balancing-authority workbooks for [ERCOT](https://www.eia.gov/electricity/gridmonitor/knownissues/xls/ERCO.xlsx) and [SPP](https://www.eia.gov/electricity/gridmonitor/knownissues/xls/SWPP.xlsx). Notebook 6 records download times, hashes, units, and time-zone conventions.

## Contributors

We developed this project as a UCLA Economics 430 team and share equal credit for the work presented here.
