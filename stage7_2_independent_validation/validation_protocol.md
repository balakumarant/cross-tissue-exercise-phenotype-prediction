# Stage 7.2 Independent Statistical Validation Protocol

**Study Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Audit Purpose**: Independent Verification and Generalisation Audit of Stage 7.1 Model Optimisation Claims  
**Lead Auditor**: Independent Biostatistical & Computational Biology Research Auditor  
**Date**: October 30, 2026  

---

## 1. Scope & Audit Objectives

The objective of Stage 7.2 is to conduct an independent, rigorous, and evidence-based statistical audit of the model performance improvement claims produced in Stage 7.1.

Specifically, the audit evaluates:
1. **Model Reproduction**: Independent re-execution and mathematical verification of the 5 canonical model specifications:
   - Original $\Delta\text{VO}_{2\text{max}}$ M1 Baseline (Ridge $\alpha = 1.0$).
   - Optimised $\Delta\text{VO}_{2\text{max}}$ Ridge ($\alpha = 0.1$).
   - Optimised $\Delta\%\text{ Body Fat}$ Group $\times$ Sex Interaction (Ridge $\alpha = 0.5$).
   - Unpenalized Ordinary Least Squares (OLS) comparison benchmark.
   - Multi-tissue transcriptomic comparison models (`Tx_M4a_PLS_Tuned` and `Tx_M2a_SKMGN_PCA1`).
2. **Cross-Validation Integrity & Leakage Verification**:
   - Verification of the 20-repeat 5-fold cross-validation scheme ($100$ total test folds).
   - Strict animal-level separation ($N_{\text{train}} = 24$, $N_{\text{test}} = 6$ per fold).
   - Preservation of training-group $\times$ sex stratification ($3 \times 2 = 6$ strata).
   - Verification that all continuous scaling, IQR feature selection, PCA decompositions, and inner hyperparameter tuning were strictly isolated within training partitions without data leakage.
3. **Statistical Uncertainty & Clustered Degrees of Freedom**:
   - Paired test of squared error and absolute error at the **animal level** ($N = 30$) to prevent pseudo-replication bias.
   - Evaluation using both parametric (paired t-test, Nadeau-Bengio corrected repeated CV t-test) and non-parametric (Wilcoxon signed-rank test) methods.
4. **Statistical Inference on Sex Interaction**:
   - Verification of the exploratory vs. prespecified nature of the Training Group $\times$ Sex interaction.
   - Calculation of unstandardized and standardized effect sizes, standard errors, 95% confidence intervals, and exact p-values under classical OLS and HC3 heteroscedasticity-robust covariance estimation.
5. **Critique of Experimental Measurement Noise Floor**:
   - Evaluation of whether the cited 5–8% treadmill test-retest coefficient of variation justifies an empirical prediction floor for $\Delta\text{VO}_{2\text{max}}$.
6. **Transcriptomic Added-Value Audit**:
   - Verification of the mathematical root causes underlying the failure of multi-tissue transcriptomics to improve out-of-sample generalization.

---

## 2. Statistical Criteria & Formal Hypotheses

### Primary Comparative Hypothesis ($\Delta\text{VO}_{2\text{max}}$)
- **Null Hypothesis ($H_{0,\text{VO2}}$)**: The expected out-of-fold squared prediction error of the Optimised Ridge model ($\alpha = 0.1$) is identical to that of the Baseline M1 model ($\alpha = 1.0$) across the population of F344 rats:
  $$H_0: \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{Tuned}})^2 \right] = \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{M1}})^2 \right]$$
- **Alternative Hypothesis ($H_{1,\text{VO2}}$)**: The Optimised Ridge model achieves a true reduction in expected squared prediction error:
  $$H_1: \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{Tuned}})^2 \right] < \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{M1}})^2 \right]$$

### Secondary Comparative Hypothesis ($\Delta\%\text{ Body Fat}$)
- **Null Hypothesis ($H_{0,\text{Fat}}$)**: Inclusion of the Training Group $\times$ Sex interaction term does not reduce expected out-of-fold squared prediction error:
  $$H_0: \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{FE5}})^2 \right] = \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{M1}})^2 \right]$$
- **Alternative Hypothesis ($H_{1,\text{Fat}}$)**: The interaction model achieves a true reduction in expected squared prediction error:
  $$H_1: \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{FE5}})^2 \right] < \mathbb{E}\left[ (y_i - \hat{y}_{i, \text{M1}})^2 \right]$$

---

## 3. Data Integrity & Codebase Standards

- All audits are conducted directly against the primary processed data (`data/processed/analysis_cohort.csv`, `data/processed/phenotype_validated.csv`, and normalized RNA-seq parquets).
- No data points are excluded, winsorized, or transformed outside prespecified pipelines.
- Evaluation strictly distinguishes between:
  1. **Pooled Out-of-Fold (OOF) Metrics**: Performance computed across the averaged out-of-fold predictions for each of the $N = 30$ animals.
  2. **Repeat-Level Metrics**: Metrics computed per 30-animal test set in each of the 20 CV repeats, summarized as mean $\pm$ standard deviation.
  3. **Fold-Level Metrics**: Metrics computed on individual 6-animal test partitions ($100$ total folds).
