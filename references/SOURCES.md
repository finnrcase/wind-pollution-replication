# Data and research sources

The historical Stata dataset and estimation script come from Kevin Novan’s [official replication package](https://doi.org/10.3886/E114582V1). The [historical data notebook](../notebooks/data_and_sample.ipynb) documents the sample and variable construction. The [baseline replication](../notebooks/baseline_replication.ipynb) explains how the original script handles standard errors.

| Source | Location or use |
| --- | --- |
| [Published article](https://www.aeaweb.org/articles?id=10.1257/pol.20130268) | Kevin Novan (2015), *American Economic Journal: Economic Policy*, 7(3), 291–326. |
| [July 2014 author manuscript](https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf) | Save as `data/raw/manuscript.pdf` to extract published benchmarks used in the notebooks. |
| [Historical dataset](https://doi.org/10.3886/E114582V1) | `data/raw/Valuing_the_Wind_Dataset.dta` |
| [Original Stata estimation script and replication README](https://doi.org/10.3886/E114582V1) | The script is at `references/Valuing_the_Wind_Estimates.do`. See the official package for the original README. |
| [EIA-930 documentation](https://www.eia.gov/electricity/930-content/about.html) | The 2024 extension downloads the [ERCOT](https://www.eia.gov/electricity/gridmonitor/knownissues/xls/ERCO.xlsx) and [SPP](https://www.eia.gov/electricity/gridmonitor/knownissues/xls/SWPP.xlsx) workbooks and records their hashes. |

The original Table 3 and figure benchmarks come from the July 2014 manuscript, with overlapping results cross-checked against the 2015 article. The historical CO₂ series uses plant-level emissions. The 2024 CO₂ series uses EIA’s generation-based estimates.

File sizes and checksums are recorded in [the source manifest](source_manifest.json). From the repository root, run `python scripts/record_sources.py` to refresh the local source checks.
