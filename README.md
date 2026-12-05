# Wind Generation and Avoided Emissions

How much pollution does another megawatt-hour of wind generation avoid, and how does that change with electricity demand? We replicated Kevin Novan’s hourly emissions models for Texas and the neighboring Southwest Power Pool in Python, tested how sensitive the results are, and extended the analysis to ERCOT in 2024.

## Key findings

- **The historical estimates replicate closely.** Across 43,794 hourly observations from 2007–2011, we reproduced all six of Novan’s baseline wind coefficients. In ERCOT, an additional MWh of wind was associated with about **0.63 short tons less CO₂**. Reproducing the author’s degrees-of-freedom adjustment for absorbed fixed effects reconciled five of the six reported standard errors.
- **Avoided emissions vary with demand.** The nonlinear models reproduced the main CO₂ and NOₓ patterns. Adding confidence bands showed that some estimates, especially for SO₂ at the edges of the demand range, were imprecise.
- **The 2024 wind–CO₂ association was about 21% smaller.** The estimated reduction fell from 0.628 to 0.496 short tons per MWh. The historical study uses plant-level emissions, while the 2024 EIA data estimates emissions from reported generation. The comparison is descriptive.

## Analysis notebooks

| Notebook | What it covers |
| --- | --- |
| [Research background](notebooks/research_background.ipynb) | Why the emissions benefit of wind depends on which generators reduce output. |
| [Data and historical sample](notebooks/data_and_sample.ipynb) | Source data, variable definitions, and construction of the 43,794-hour regression sample. |
| [Baseline emissions regressions](notebooks/baseline_replication.ipynb) | Six Table 3 estimates, comparison with the original, and reconciliation of standard errors. |
| [Marginal emissions and generation avoided](notebooks/marginal_emissions_and_generation.ipynb) | Recreation of Figures 1 and 2 and comparison with the nonlinear appendix estimates. |
| [Critical evaluation and robustness](notebooks/diagnostics_and_robustness.ipynb) | Inference, model sensitivity, confidence bands, and changes across demand and time. |
| [ERCOT wind and CO₂ over time](notebooks/ercot_wind_historical_comparison.ipynb) | Comparison of the 2007–2011 and 2024 estimates using hourly ERCOT data. |
| [Wind, solar, and CO₂ in 2024](notebooks/ercot_wind_and_solar.ipynb) | Separate and joint wind and solar models fit to the same hours. |
| [Findings and limitations](notebooks/conclusions_and_limitations.ipynb) | What the replication supports and what limits the historical and modern comparisons. |

## Reproduce the analysis

Install the Python dependencies from the repository root.

```bash
python -m pip install -r requirements.txt linearmodels seaborn pdfplumber
```

Save the [2014 author manuscript](https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf) as `data/raw/manuscript.pdf`, then extract the comparison tables and figures.

```bash
python scripts/extract_tables.py
python scripts/extract_figures.py
```

Run the [historical data notebook](notebooks/data_and_sample.ipynb) before the baseline, marginal-effects, and robustness notebooks. Run the historical-to-2024 comparison before the wind and solar analysis to reuse the EIA downloads. See [setup and sources](notebooks/setup_and_sources.ipynb) for the data and [source notes](references/SOURCES.md) for provenance.

**Authors** · Mehmet Kerem Arzova, Lindsey Byun, Finn Case, and Dylan Durrans. This analysis originated as a UCLA Economics 430 team project.

**Original study** · Kevin Novan (2015), [*Valuing the Wind: Renewable Energy Policies and Air Pollution Avoided*](https://www.aeaweb.org/articles?id=10.1257/pol.20130268), *American Economic Journal: Economic Policy*, 7(3), 291–326.
