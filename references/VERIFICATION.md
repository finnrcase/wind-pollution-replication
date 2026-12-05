# Replication checks

- [Historical sample audit](../notebooks/data_and_sample.ipynb) documents how the original 52,578 rows become 43,794 regression hours and traces the one missing observation within the study period.
- [Baseline replication](../notebooks/baseline_replication.ipynb) compares estimates, R² and significance with the original Table 3. It traces the degrees-of-freedom adjustment to the supplied Stata code and documents the remaining standard-error discrepancy.
- [Critical evaluation and robustness](../notebooks/diagnostics_and_robustness.ipynb) checks residual dependence, inference, influential observations, stability over time and uncertainty in the nonlinear effects.
- [Historical-to-2024 comparison](../notebooks/ercot_wind_historical_comparison.ipynb) aligns the outcomes in short tons per MWh and distinguishes hourly timestamp alignment from the elapsed-time covariance calculation.

Run `python scripts/verify_notebooks.py --validate-only` from the repository root to check notebook structure and code syntax. The full verifier executes available code in fresh kernels and reports missing inputs.
