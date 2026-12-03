# Wind Pollution Replication

For UCLA Econ 430, we replicated Kevin Novan’s *Valuing the Wind* to see how much air pollution wind generation avoided in Texas and how that changed with electricity demand. We used the [2014 manuscript](https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf) for the tables and figures and cross-checked overlapping results against the [2015 journal article](https://www.aeaweb.org/articles?id=10.1257/pol.20130268).

- **Q1 · [Notebook 1](notebooks/01_question1_original_study_summary.ipynb)** summarizes the paper and its main findings.
- **Q2 · [Notebook 2](notebooks/02_question2_data_acquisition_and_description.ipynb)** walks through the data, cleaning, and how we built the regression sample.
- **Q3 · [Notebook 3](notebooks/03_question3_replication_analysis.ipynb)** replicates the main Table 3 regressions. See **3(c)** for the side-by-side results and **3(e)** for the standard-error discrepancy. We went a step further in [Notebook 3.5](notebooks/03.5_question3_Marginal_effects.ipynb) and recreated Figures 1 and 2 on marginal emissions and generation avoided.
- **Q4 · [Notebook 4](notebooks/04_question4_independent_check.ipynb)** covers what held up and what we’d improve. See **Diagnostics & Robustness** for the checks we ran, including **Check 7** for the confidence bands we added to the marginal-effects curves. [Notebook 4.5](notebooks/04_5_question4_independent_check.ipynb) has additional notes.
- **Q5 · [Notebook 5](notebooks/05_question5_conclusion_and_reflection.ipynb)** wraps up what we found and what we learned from the replication.

We had two questions we wanted to explore further as a group.

- **[Notebook 6](notebooks/06_modern_ercot_extension.ipynb)** asks whether wind was associated with the same CO₂ reduction per MWh in 2024 as in 2007–2011.
- **[Notebook 7](notebooks/07_ercot_wind_vs_solar.ipynb)** compares wind and solar in ERCOT in 2024 using the same hours, first separately and then in the same model.

**To rerun**, install the dependencies with `python -m pip install -r requirements.txt linearmodels seaborn pdfplumber`, save the 2014 manuscript as `data/raw/manuscript.pdf`, and run `python scripts/extract_tables.py` and `python scripts/extract_figures.py` from the repo root. Run Notebook 2 before 3, 3.5, and 4, and run Notebook 6 before 7 to reuse the EIA downloads.
