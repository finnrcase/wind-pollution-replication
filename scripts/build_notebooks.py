"""Generate the preparation notebooks. Run from the project root."""
from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
PATHS = '''from pathlib import Path
import sys
here = Path.cwd().resolve()
ROOT = next(p for p in (here, *here.parents) if (p / 'requirements.txt').is_file())
if str(ROOT / 'scripts') not in sys.path:
    sys.path.insert(0, str(ROOT / 'scripts'))
from project import validate_source
print('Project root:', ROOT)
'''

def save(name, cells):
    nb = nbf.v4.new_notebook(cells=cells)
    nb.metadata.kernelspec = dict(display_name='Python (project .venv)', language='python', name='python3')
    nb.metadata.language_info = dict(name='python', version='3.12')
    nbf.validate(nb)
    nbf.write(nb, ROOT / 'notebooks' / name)

md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
save('00_setup_and_sources.ipynb', [md('''# Setup and sources
How much CO2, NOx, and SO2 does an additional MWh of wind generation prevent, and how does this vary with electricity demand?

Novan, Kevin (2015), *Valuing the Wind: Renewable Energy Policies and Air Pollution Avoided*, American Economic Journal: Economic Policy 7(3), 291–326. DOI: 10.1257/pol.20130268.

- [Published article](https://www.aeaweb.org/articles?id=10.1257/pol.20130268)
- [Author manuscript](https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf): July 24, 2014, 53 pages; available locally. Published PDF requires access.
- [Official replication package V1](https://www.openicpsr.org/openicpsr/project/114582/version/V1/view?path=/openicpsr/114582/fcr:versions/V1/Data_and_Code&type=folder)

Preparation only. Read `references/SOURCES.md` for manual downloads and source limitations. No regressions or conclusions are completed.'''), code(PATHS), code('''import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
import nbformat, nbclient, ipykernel
from importlib.metadata import version
for package in ['pandas', 'numpy', 'matplotlib', 'statsmodels', 'jupyter', 'ipykernel', 'nbformat', 'nbclient']:
    print(package, version(package))
'''), md('Select `.venv/Scripts/python.exe` as the VS Code notebook kernel. Continue with notebook 01. Later notebooks contain only plans.')])

save('01_data_import_audit.ipynb', [md('''# Import and audit the original data
This notebook never drops, imputes, sorts, filters, or overwrites observations. A missing source produces an explicit blocked status, not a synthetic dataset. Run again after the manual download.

The analysis reference is 2007–2011 and 43,794 estimation observations. Neither is an assertion about the raw file. Additional years and pre-transformed variables must be documented before selecting a sample.'''), code(PATHS), code('''import pandas as pd
from IPython.display import display
path = ROOT / 'data/raw/Valuing_the_Wind_Dataset.dta'
df = None
labels = {}
if not path.exists():
    print('BLOCKED: original dataset missing. See references/SOURCES.md for exact download link and destination.')
else:
    print('SHA256:', validate_source(path))
    with pd.io.stata.StataReader(path, convert_categoricals=False) as reader:
        labels = reader.variable_labels()
        df = reader.read()
    print('Raw dimensions:', df.shape)
    display(df.head())
'''), code('''if df is not None:
    dictionary = pd.DataFrame({'variable': df.columns, 'label': [labels.get(c, '') for c in df],
                               'dtype': [str(df[c].dtype) for c in df],
                               'missing': df.isna().sum().values,
                               'missing_percent': (100 * df.isna().mean()).values})
    display(dictionary)
    dictionary.to_csv(ROOT / 'data/processed/raw_variable_dictionary.csv', index=False)
    print('Exact duplicate rows:', int(df.duplicated().sum()))
    print('Time/year candidates:', [c for c in df if any(t in c.lower() for t in ['year', 'date', 'hour', 'time', 'day'])])
    year_cols = [c for c in df if c.lower() in ['year', 'yr']]
    for c in year_cols:
        print('Year coverage and counts:', c)
        display(df[c].value_counts(dropna=False).sort_index())
    if not year_cols:
        print('TODO: identify documented date variable and derive year without changing the raw data.')
'''), md('''## Time records and model dictionary
Choose the documented hour key after reading the original README and code. Do not assume repeated date values are duplicate hours: date may identify a day. Check timezone, daylight saving time, missing key fields, gaps, and ordering before HAC calculations. Exact duplicate rows alone do not establish duplicate time records.'''), code('''# Fill this list only after confirming the original time-variable definitions.
TIME_KEY = []
if df is not None and TIME_KEY:
    print('Missing time keys:', int(df[TIME_KEY].isna().any(axis=1).sum()))
    print('Repeated time keys:', int(df.duplicated(TIME_KEY, keep=False).sum()))
    display(df.loc[df.duplicated(TIME_KEY, keep=False), TIME_KEY].head(20))
elif df is not None:
    print('Time-duplicate check pending documented TIME_KEY selection.')
'''), md('''| Planned concept | Unit / role | Actual source column |
|---|---|---|
| ERCOT CO2, NOx, SO2 | tons, lbs, lbs; outcomes 1–3 | Pending original labels/code |
| ERCOT + SPP CO2, NOx, SO2 | tons, lbs, lbs; outcomes 4–6 | Pending original labels/code |
| ERCOT wind | MWh; main regressor | Pending original labels/code |
| ERCOT and SPP demand | MWh, squares and cubes; controls | Pending original labels/code |
| Calendar and daily indicators | hour × month × year × day-of-week and day FE | Pending original labels/code |
| Supplied transformed variables | confirm units, construction, absorbed FE, and sample | Pending original labels/code |

TODO: replace pending entries with verified variable names; record extra years, transformations, missingness, time gaps, and raw-to-estimation sample changes. The original README and code could not yet be read because their downloads require ICPSR login.''')])

save('02_table3_replication.ipynb', [md('''# Table 3 replication — outline only
Six models: CO2, NOx, SO2 for ERCOT, then the same pollutants for ERCOT + SPP.

The manuscript equation (2) regresses hourly emissions on ERCOT wind generation, separate cubic controls for ERCOT demand and SPP demand, hour × month × year × day-of-week fixed effects, and daily fixed effects. The wind coefficient is an emissions change; avoided emissions reverse its sign. CO2 is measured in tons and NOx/SO2 in pounds.

The manuscript specifies Newey–West standard errors with a 24-hour lag. R² in Table 3 describes explained within variation: do not compare it blindly with a full dummy-model R².

Before implementation, inspect the original `.do` file and README. Document the supplied transformed variables and exactly which fixed effects they remove; do not demean them again by assumption. The requested original-code degrees-of-freedom adjustment must be transcribed and verified, including its factor, sample, parameter count, constant treatment, and whether it adjusts variance or standard errors. These details remain unverified because source access requires login.

Compare coefficients, standard errors, R² definition, significance thresholds, sample sizes and percentage differences: 100 × (replication − original) / abs(original), with a defined missing value when the original is zero. Keep published and manuscript benchmark versions separate.'''), code('''# TODO: Read original README and code; record exact transformed-variable mapping and DF formula.
# TODO: Reconcile all sample restrictions with 2007–2011 and 43,794 observations.
# TODO: Implement the six specified models only in the later analysis phase.
# TODO: Match HAC lag 24, kernel, time ordering, gaps, finite-sample adjustment and inference.
# TODO: Build version-labelled comparison tables; investigate discrepancies before interpreting.
''')])

save('03_figure1_and_robustness.ipynb', [md('''# Figure 1, diagnostics, and robustness — outline only
The manuscript Figure 1 plots marginal emissions avoided against ERCOT demand for three pollutants at the 5th, 25th, 50th and 75th percentiles of wind output. It uses a nonlinear emissions model, not just Table 3's constant wind coefficient.

Read equations (3)–(4) and the relevant original code before constructing the wind/demand polynomial and interactions. Differentiate the fitted emissions equation with respect to wind and reverse the sign. Confirm polynomial scaling, demand range, wind quantiles, sample and plotting conventions against the version being replicated. Account for covariance across terms when computing uncertainty.

Plan residual-versus-fitted plots, residual time plots and ACF, heteroskedasticity checks and serial-correlation checks. Explain why hourly dependence matters for inference. Check influential observations and functional form without silently deleting records.

Sensitivity checks: alternative HAC lags (12, 24, 48), demand polynomial degree, calendar FE choices, year-specific/subperiod estimates, wind and demand tails, and dynamic wind leads/lags if feasible. Compare one change at a time against the exact original specification; document sample changes and computational limits. Discuss curtailment/endogeneity and omitted supply shocks as identification concerns, not findings.'''), code('''# TODO: Verify Figure 1 model and transformed interaction columns against original code.
# TODO: Estimate nonlinear model later and evaluate the negative wind derivative.
# TODO: Reproduce three pollutant panels and compare shapes, units and original curves.
# TODO: Run residual diagnostics and pre-specified sensitivity checks after estimation.
# TODO: Record coefficient/SE/sample changes and discuss limitations supported by evidence.
''')])

save('04_report_outline.ipynb', [md('''# Report outline — no results or conclusions yet
1. Study summary: question, motivation, identification and contribution.
2. Data documentation: original provenance, units, years, transformations, missingness and sample flow.
3. Descriptive comparisons: compare appropriate original summaries using the matched sample.
4. Replication results: six Table 3 columns and Figure 1, with version-labelled benchmarks.
5. Discrepancy investigation: sample, scaling, FE transformations, HAC and degrees of freedom.
6. Critical evaluation: identification, diagnostics, robustness, limitations and external validity.
7. Policy implications: interpret only after results; distinguish marginal short-run effects from broader welfare claims.
8. Conclusion: TODO after analysis.
9. Reflection: challenges, learning, reproducibility and division of work if relevant.

These regressions concern avoided power-plant emissions. Emissions from manufacturing turbines lie outside the original regression's scope.

## Submission checklist
- [ ] Final report meets the assignment's format and length requirements (see PLAN.md).
- [ ] Python code/notebooks included and reproducible in a fresh environment.
- [ ] Original paper included as the required appendix; use the published paper if obtained, otherwise clearly label the manuscript and confirm acceptability.
- [ ] References, source versions and data access instructions included.
- [ ] Tables and figures labelled; original versus replicated values distinguished.
- [ ] Diagnostics, robustness, critical discussion, conclusion and reflection completed later.
- [ ] Follow the assignment submission instructions; no data redistribution without checking terms.
'''), code('# TODO: Write report sections only after completing and evaluating the replication.\n')])
