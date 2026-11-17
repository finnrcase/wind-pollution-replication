# Verification records

## Minimal question notebooks — November 16, 2026

This update supersedes the earlier notebook layout below at the user's request.

- Each of Questions 1–5 now has exactly two Markdown cells: its editable team header and the assignment question, including every subpart and nested bullet. Question 4 keeps only the short, separate Diagnostics & Robustness rubric entry alongside its question. Plans, checklists, response templates, code, and saved outputs below the questions were removed; they remain recoverable in commit `9903e03`.
- Found `Project2 (1) (2).pdf` in the current checkout and read all six pages. Its SHA256 matches the historical assignment checksum. Transcribed Questions 1–5 from pages 3–4 and the separate rubric category from page 5 into `assignment_questions.json`. PDF line wrapping, split words, spacing, and R² typography were normalized; wording and bullet contents were preserved. Verified the total is 120 points.
- Preserved all existing owner, assigned-reviewer, actual-reviewer, review-date, and status values. Simplified the generated templates and verifier to match the minimal layout. The shared setup remains executable, and shared helpers/planning remain in scripts/ and PLAN.md.
- All six notebooks passed schema, header/subpart/points, and code-syntax validation. The full verifier ran shared setup in a fresh kernel successfully, identified all five questions as written notebooks with no executable code, and returned exit 0. This checks the layout and available setup code; it does not claim completed answers, a data audit, or estimates.
- Confirmed every question notebook contains exactly two Markdown cells, the assignment source checksum matches, the builder preserves existing notebook bytes, generated minimal templates validate, and `git diff --check` passes.

## Question-based restructuring — November 16, 2026

- Inspected actual files, Git status, README, PLAN.md, notebook sources/outputs, and source records. The starting worktree was clean. The assignment PDF `Project2 (1) (1).pdf` is absent, as are the dataset, original Stata code, replication README, manuscript, and published PDF. Exact wording and point verification therefore remain blocked; placeholders are explicitly labelled, and provisional subpart labels come from PLAN.md. Point allocations were supplied by the user, not newly verified against the PDF.
- Created branch `restructure/assignment-question-notebooks`. Shared setup remains in 00. The data audit moved to Question 2; Table 3 and Figure 1 moved to Question 3; diagnostics, sensitivities and critical evaluation moved to Question 4; the report outline was split across the questions and its full submission checklist retained in PLAN.md. Question 1 and Question 5 are separate, with the same ownership role. No actual owner, reviewer approval, or completed analysis was invented.
- Created a local Python 3.12.12 environment and installed requirements. All six notebooks passed nbformat schema, question-header/section, and code-syntax validation.
- Ran setup and Question 2's existing executable sections in independent fresh kernels from `notebooks/`. Setup imports succeeded. Question 2's missing-data guard ran without a cell error and reported BLOCKED. This is **not a successful data audit**. Question 1 is written scaffolding; Questions 3–5 contain no executable analysis beyond comments/TODOs. No estimation or robustness results were produced.
- Repeated fresh-kernel execution from the project root using `--cwd root` after adding the assignment-transcription blocker. Both executable notebooks detected the current project root, setup imports succeeded, and Question 2 again reported missing data. The final verifier returned the documented exit code **2**, with no cell execution failures. Jupyter emitted its standard local TCP transport warning.
- Compared against Git HEAD: all original saved code outputs were preserved unchanged. Checked preservation of audit/dictionary code, the moved Stata-reading logic, Table 3 notes, Figure 1 equations and tasks, diagnostics/sensitivity notes, and the original submission checklist. Historical saved outputs retain their old project path and are explicitly labelled as historical.
- Ran the safe builder twice and compared SHA256 hashes: every existing notebook stayed byte-for-byte unchanged. Generated missing shells in an isolated temporary directory and validated them. Checked that the verifier accepts later executable analysis code and rejects a Complete status without an actual reviewer/date.
- Checked relative documentation links and `git diff --check`; both passed. References to retired notebook filenames in `migration_origin` cell metadata intentionally preserve provenance rather than link to active files.
- The verifier preserves saved outputs/review records, reports missing inputs and unimplemented sections explicitly, and distinguishes structure checks from substantive execution. Exit 2 indicates blocked verification; exit 1 is reserved for validation/execution failures.

## Historical preparation verification — November 4, 2026

The notebook numbers in this historical record refer to the former five-notebook structure. In the current structure, executable preparation code is in shared setup (00) and Question 2 (02); Questions 1, 3, 4, and 5 remain unfinished written/TODO scaffolds. Earlier local environment/PDF availability does not establish availability in this checkout.

- Created local Python 3.12.12 environment; installed requirements successfully. A OneDrive cache lock on the first install was resolved by retrying with `uv pip install --no-cache --link-mode copy`.
- Validated all five notebooks with nbformat.
- Executed 00 and 01 in separate fresh kernels from the notebooks directory, using the project interpreter. Both completed without cell errors. Notebook 00 imported every requested dependency; notebook 01 explicitly reported that the original dataset is missing. This is not verification that the data loads.
- Confirmed notebooks 02–04 contain only comments/TODOs in code cells. No regression, robustness estimation or conclusions were executed.
- Downloaded manuscript passed PDF signature validation and was parsed as 53 pages. Assignment parsed as six pages. Checksums and sizes recorded in source_manifest.json.
- Official original data/code/README download links redirected to ICPSR login. Their contents were not read. Actual data audit, time-key checks, exact dictionary, transformed-variable definitions and DF correction remain unfinished.
- No existing repository was present. Existing Git author name/email retained; no prior remotes. GitHub CLI was initially missing, then installed and authenticated as `finnrcase`. Created the private repository `finnrcase/wind-pollution-replication` and configured `origin` for the prepared project.

The first notebook run emitted IPython/matplotlib profile permission warnings in the sandbox. The verification script now directs IPython, Jupyter runtime and matplotlib configuration into `.venv`. Both notebooks were rerun successfully after this fix; profile/cache warnings were resolved. Path detection also passed from the project root. Jupyter emitted its standard local TCP transport warning; cell execution completed successfully.
