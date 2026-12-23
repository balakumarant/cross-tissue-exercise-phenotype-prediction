# MoTrPAC Rat Transcriptomics Stage 3: Exploratory Modeling & Statistical Evaluation

## Overview

This repository contains the complete, reproducible pipeline for Stage 3 of the research project:  
**“Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort.”**

Stage 3 evaluated whether post-training skeletal muscle (`SKMGN`, `SKMVL`) and adipose tissue (`WATSC`, `BAT`) transcriptomes provide incremental associative information regarding individual differences in exercise-induced physiological adaptations ($\Delta \text{VO}_{2\text{max}}$, $\Delta \text{\% Body Fat}$) beyond study-design and baseline phenotypic covariates.

---

## Reproduction Commands

From the workspace root directory, execute the following commands in sequence:

### Step 1: Run Stage 3 Modeling and Cross-Validation Pipeline
```bash
python scripts/stage3_evaluate_models.py
```
*Executes repeated stratified 5-fold cross-validation (20 random repeats = 100 evaluation splits) across all 11 model configurations for primary, secondary, and exploratory outcomes. Runs the 200-iteration permutation benchmark and 25-fold ElasticNet feature selection stability evaluation. Generates all CSV tables in `results/`.*

### Step 2: Generate Publication Figures
```bash
python scripts/stage3_generate_figures.py
```
*Generates publication-ready figures (Figures 1 through 9) at 300 DPI in `figures/`.*

---

## Directory Index & Deliverables

### Detailed Reports (`reports/`)
- [Stage 3 Entry Gate Audit Report](file:///c:/Users/LENOVO/Downloads/roomsplat-main/reports/stage3_entry_gate_report.md)
- [Stage 3 Modeling Report](file:///c:/Users/LENOVO/Downloads/roomsplat-main/reports/stage3_modeling_report.md)
- [Stage 3 Statistical Results Report](file:///c:/Users/LENOVO/Downloads/roomsplat-main/reports/stage3_statistical_results.md)
- [Stage 3 Robustness & Sensitivity Report](file:///c:/Users/LENOVO/Downloads/roomsplat-main/reports/stage3_robustness_report.md)
- [Stage 3 Scientific Limitations Report](file:///c:/Users/LENOVO/Downloads/roomsplat-main/reports/stage3_limitations.md)
- [Stage 3 Run Manifest](file:///c:/Users/LENOVO/Downloads/roomsplat-main/reports/stage3_run_manifest.md)

### Result Tables (`results/`)
- [Model Comparison Metrics](file:///c:/Users/LENOVO/Downloads/roomsplat-main/results/model_comparison.csv)
- [Out-of-Fold Individual Predictions](file:///c:/Users/LENOVO/Downloads/roomsplat-main/results/out_of_fold_predictions.csv)
- [Paired Model Differences Relative to M1](file:///c:/Users/LENOVO/Downloads/roomsplat-main/results/paired_model_differences.csv)
- [Permutation Null Distribution Results](file:///c:/Users/LENOVO/Downloads/roomsplat-main/results/permutation_results.csv)
- [Feature Selection Stability Summary](file:///c:/Users/LENOVO/Downloads/roomsplat-main/results/feature_stability.csv)

### High-Resolution Figures (`figures/`)
- [Figure 1: Workflow & Evaluation Framework](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig1_workflow.png)
- [Figure 2: Outcome Distributions Across Strata](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig2_outcome_distributions.png)
- [Figure 3: Baseline Covariate Correlation Heatmap](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig3_covariate_correlations.png)
- [Figure 4: RNA-Seq QC Across Tissues](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig4_expression_qc_summary.png)
- [Figure 5: Out-of-Fold Performance Comparison (M1–M4)](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig5_model_performance_comparison.png)
- [Figure 6: Paired Error Differences Relative to M1](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig6_paired_differences.png)
- [Figure 7: Observed vs Out-of-Fold Estimated Outcomes](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig7_observed_vs_predicted.png)
- [Figure 8: Sensitivity Analysis Summary](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig8_sensitivity_summary.png)
- [Figure 9: Permutation Benchmark & Feature Stability](file:///c:/Users/LENOVO/Downloads/roomsplat-main/figures/fig9_feature_stability_and_permutation.png)

---

## Core Empirical Conclusions

1. **Model M1 is the Superior Predictor:** Across both aerobic capacity ($\Delta \text{VO}_{2\text{max}}$, $R^2 = 0.688 \pm 0.018$) and adiposity change ($\Delta \text{\% Body Fat}$, $R^2 = 0.639 \pm 0.016$), standard study-design variables (training duration and sex) and baseline physiological status explain the vast majority of variation.
2. **Transcriptomics Increase Out-of-Fold Error:** Incorporating low-dimensional transcriptomic representations from skeletal muscle or adipose tissue significantly increases out-of-fold RMSE (Wilcoxon $p < 10^{-5}$) and degrades $R^2$.
3. **Biomarker Instability:** ElasticNet gene selection exhibits severe instability (Jaccard similarity = $0.177$), showing that gene-level ranking does not generalize across folds in this $N=30$ sample.
4. **Final Decision Gate: PASS (Methodologically Validated Negative Finding).**
