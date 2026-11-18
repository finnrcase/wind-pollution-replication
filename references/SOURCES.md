# Sources and access log

Current data availability — November 17, 2026: `data/raw/Valuing_the_Wind_Dataset.dta` is included unchanged in Git, alongside `references/Valuing_the_Wind_Estimates.do`. This is the only dataset currently required by the notebooks and contains the supplied Table 3 and Figure 1 variables. Its current SHA256 and byte count are recorded in `source_manifest.json`. The original README is locally available as `references/proj3.430.readme.pdf` and remains ignored. The download links below are retained for provenance and recovery; cloning or pulling the repository now supplies the dataset.

Historical access checks: November 4, 2026 (America/Los_Angeles). Preserve all downloaded originals unchanged. On November 16, the dataset, original Stata code/README, manuscript, and published paper are absent from this checkout. The user-supplied assignment is now available as `Project2 (1) (2).pdf`; all six pages were read and question wording/points transcribed into `assignment_questions.json`, with the PDF checksum recorded there. The historical records below do not establish current paper/data availability. Login requirements have not been rechecked.

- Published citation: Kevin Novan (2015), *Valuing the Wind: Renewable Energy Policies and Air Pollution Avoided*, AEJ: Economic Policy 7(3), 291–326. https://www.aeaweb.org/articles?id=10.1257/pol.20130268
- Published PDF access page: https://www.aeaweb.org/articles/pdf/doi/10.1257/pol.20130268 — requires member/institutional access; no published PDF downloaded.
- Author manuscript: https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf — downloaded November 4, 2026 as `references/manuscript_2014.pdf`; title page dated July 24, 2014, 53 pages. This is not the final published version.
- Official package V1: https://doi.org/10.3886/E114582V1 ; file listings were accessible, but the three download links below redirected to ICPSR authentication. No login HTML was saved as data or code.
- Assignment received locally as `Project2 (1) (1).pdf`; read all six pages. User-supplied original retained in place.

## Manual downloads required

Sign in through these exact official links and save the returned files at these project-relative destinations. Accept any repository terms yourself; do not rename the login page as the file.

| Download | Destination |
|---|---|
| [Dataset](https://www.openicpsr.org/openicpsr/project/114582/version/V1/download/terms?path=%2Fopenicpsr%2F114582%2Ffcr%3Aversions%2FV1%2FData_and_Code%2FValuing_the_Wind_Dataset.dta&type=file) | `data/raw/Valuing_the_Wind_Dataset.dta` |
| [Original Stata code](https://www.openicpsr.org/openicpsr/project/114582/version/V1/download/terms?path=%2Fopenicpsr%2F114582%2Ffcr%3Aversions%2FV1%2FData_and_Code%2FValuing_the_Wind_Estimates.do&type=file) | `references/Valuing_the_Wind_Estimates.do` |
| [Original README](https://www.openicpsr.org/openicpsr/project/114582/version/V1/download/terms?path=%2Fopenicpsr%2F114582%2Ffcr%3Aversions%2FV1%2FData_and_Code%2Freadme.pdf&type=file) | `references/readme.pdf` |

Record actual manual download dates here, then run `python scripts/record_sources.py`. [Question 2](../notebooks/02_question2_data_acquisition_and_description.ipynb) now contains only the assignment text; earlier audit code is recoverable from commit `9903e03`, and the shared loader remains in `scripts/project.py`. Historical SHA256 and file sizes are in `source_manifest.json`; refresh the manifest after restoring sources. Dates for unavailable files are intentionally absent. Dataset validation uses the Stata reader, PDFs require a PDF signature, and HTML is rejected. The Stata code still requires human review against its expected content.

The current assignment PDF is `Project2 (1) (2).pdf` in the project root (ignored by Git). Its checksum matches the earlier assignment record. Question notebooks now contain its verified wording and points rather than placeholders. Obtain the published paper for the required appendix, or confirm whether the clearly labelled manuscript is acceptable.

Read the original README and code before finalizing model-variable mapping, time keys, supplied transformations, or the degrees-of-freedom formula. These cannot yet be verified. Notebook model notes come from the available manuscript and the user's requested scope.

To reproduce the manuscript download in PowerShell:
```powershell
Invoke-WebRequest -Uri 'https://arefiles.ucdavis.edu/uploads/filer_public/2015/01/07/manuscript.pdf' -OutFile 'references/manuscript_2014.pdf'
```
