# Stage 3 Run Manifest & Technical Environment

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Auditor & Reproducibility Engineer:** Computational Biology Pipeline Lead  
**Status:** FULLY DOCUMENTED & REPRODUCIBLE  

---

## 1. Computational Environment

- **Operating System:** Microsoft Windows 11 (build architecture x86_64)
- **Python Runtime:** Python 3.13.2
- **Core Library Versions:**
  - `scikit-learn`: 1.9.0
  - `scipy`: 1.18.0
  - `pandas`: 2.2.3
  - `numpy`: 2.2.3
  - `pyarrow`: 19.0.1
  - `matplotlib`: 3.11.0
  - `seaborn`: 0.13.2
  - `rdata`: 1.1.0
  - `xarray`: 2026.9.0

---

## 2. Experimental Execution Parameters

- **Analysis Cohort:** Exactly 30 unique animals ($N=30$) with complete baseline and follow-up physiological testing (10 control, 10 4-week, 10 8-week; 15 female, 15 male).
- **Validation Scheme:** Repeated Stratified 5-Fold Cross-Validation.
- **Stratification Variable:** Joint block of training group and sex (`training_group_sex`, 6 strata, 5 animals per stratum).
- **Random Seeds (20 Independent Repeats = 100 Folds):**
  `[42, 101, 202, 303, 404, 505, 606, 707, 808, 909, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]`
- **Fold Partitions:** Exactly 24 training animals and 6 test animals per fold (1 animal from each of the 6 strata per test fold).
- **Permutation Benchmark:** 200 full-pipeline permutations of the outcome vector across the identical cross-validation splits.
- **Feature Selection Stability:** 25 cross-validation folds using ElasticNet ($\alpha = 0.5, \ell_1 = 0.7$).

---

## 3. Manifest of Generated Artifacts

### Runnable Scripts
- `scripts/stage3_evaluate_models.py`: Complete modeling, cross-validation, paired statistical testing, permutation analysis, and feature stability evaluation.
- `scripts/stage3_generate_figures.py`: Publication-ready visualization pipeline generating Figures 1 through 9.

### Output Result Tables (`results/`)
- `results/model_comparison.csv`: Out-of-fold performance metrics (RMSE, MAE, R², Pearson r, Spearman rho, and SDs) across 11 models and 3 outcomes.
- `results/out_of_fold_predictions.csv`: Animal-level out-of-fold predictions for every repeat, fold, outcome, and model.
- `results/paired_model_differences.csv`: Paired per-split differences relative to M1 ($\Delta \text{RMSE}, \Delta R^2$) with Wilcoxon signed-rank tests.
- `results/permutation_results.csv`: Empirical null distribution of RMSE and R² across 200 outcome permutations.
- `results/feature_stability.csv`: Jaccard similarity metrics across 25 folds for ElasticNet feature selection.

### High-Resolution Figures (`figures/`)
- `figures/fig1_workflow.png`: Cohort and modeling workflow flowchart.
- `figures/fig2_outcome_distributions.png`: Outcome distributions by training group and sex.
- `figures/fig3_covariate_correlations.png`: Baseline covariate correlation heatmap.
- `figures/fig4_expression_qc_summary.png`: Tissue-specific gene counts and zero fractions.
- `figures/fig5_model_performance_comparison.png`: Out-of-fold RMSE and R² comparison across M1–M4.
- `figures/fig6_paired_differences.png`: Paired error differences ($\Delta \text{RMSE}$) relative to M1.
- `figures/fig7_observed_vs_predicted.png`: Observed vs out-of-fold predicted scatter plots (M1 vs M4a).
- `figures/fig8_sensitivity_summary.png`: Sensitivity analysis (baseline covariate and tissue depot impact).
- `figures/fig9_feature_stability_and_permutation.png`: Permutation benchmark and feature selection stability.

### Comprehensive Reports (`reports/`)
- `reports/stage3_entry_gate_report.md`: Verification of Stage 2 artifacts and approval to proceed.
- `reports/stage3_modeling_report.md`: Complete modeling architecture and performance synthesis.
- `reports/stage3_statistical_results.md`: Empirical tables, paired Wilcoxon tests, and permutation results.
- `reports/stage3_robustness_report.md`: Five formal sensitivity analyses and diagnostic audits.
- `reports/stage3_limitations.md`: Comprehensive study limitations and scientific guardrails.
- `reports/stage3_run_manifest.md`: Technical execution environment and file index.
