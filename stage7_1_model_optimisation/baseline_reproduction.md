# Stage 7.1 Baseline Reproduction Report

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Document:** Step 2 Baseline Model Reproduction & Verification  
**Date:** October 2026 (Stage 7.1 Optimization)  
**Directory:** `stage7_1_model_optimisation/`

---

## 1. Executive Summary

This report establishes the verified empirical benchmark for Model M1 (Phenotypic Covariates Baseline) before any feature engineering, algorithmic optimization, or transcriptomic modifications are evaluated.

### Canonical Target vs. Reproduced Metrics

| Model Tier | Specification | Expected Reference (Stage 4 / 5) | Reproduced Metric (Stage 7.1) | Reproduction Delta ($\Delta$) | Verification Status |
|---|---|---|---|---|---|
| **M1_Baseline** | `Ridge(alpha=1.0)` on Training Group (4w, 8w) + Sex (Male) + Baseline $\text{VO}_{2\text{max}}$ | **$\text{RMSE} = 4.480$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$<br>**$R^2 = 0.688$** | **$\text{RMSE} = 4.480 \pm 0.134$**<br>**$R^2 = 0.688 \pm 0.019$** | $\Delta\text{RMSE} = 0.000$<br>$\Delta R^2 = 0.000$ | **EXACT REPRODUCTION (PASS)** |
| **M1_nobaseline** | `Ridge(alpha=1.0)` on Training Group (4w, 8w) + Sex (Male) | **$\text{RMSE} = 5.564$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$<br>**$R^2 = 0.519$** | **$\text{RMSE} = 5.564 \pm 0.078$**<br>**$R^2 = 0.519 \pm 0.013$** | $\Delta\text{RMSE} = 0.000$<br>$\Delta R^2 = 0.000$ | **EXACT REPRODUCTION (PASS)** |
| **Null Model** | Training fold target mean $\bar{y}_{\text{train}}$ | **$\text{RMSE} = 8.122$** $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$<br>**$R^2 = -0.024$** | **$\text{RMSE} = 8.122 \pm 0.061$**<br>**$R^2 = -0.024 \pm 0.015$** | $\Delta\text{RMSE} = 0.000$<br>$\Delta R^2 = 0.000$ | **EXACT REPRODUCTION (PASS)** |

---

## 2. Mathematical Definition of the Baseline Evaluation

### 2.1 The Cross-Validation Resampling Framework
- **Cohort Size:** $N = 30$ adult Fischer 344 rats.
- **Partitioning:** Stratified 5-fold cross-validation ($N_{\text{train}} = 24, N_{\text{test}} = 6$).
- **Stratification Blocks:** 6 balanced strata (`control_female`, `control_male`, `4w_female`, `4w_male`, `8w_female`, `8w_male`), each containing exactly 5 animals. In every test fold, exactly 1 animal is drawn from each stratum, guaranteeing perfect group-by-sex balance.
- **Repetitions:** Exactly 20 independent random seeds:
  `[42, 101, 202, 303, 404, 505, 606, 707, 808, 909, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]`
- **Total Evaluated Folds:** $20 \text{ repeats} \times 5 \text{ folds} = 100 \text{ outer test folds}$.

### 2.2 Pooling Out-of-Fold Predictions
In each repeat $r \in \{1, \dots, 20\}$, every animal $i \in \{1, \dots, 30\}$ receives an out-of-fold prediction $\hat{y}_i^{(r)}$ generated exclusively by the model trained on the other 24 animals.
The pooled out-of-fold metrics for repeat $r$ are:
$$\text{RMSE}_{\text{pool}}^{(r)} = \sqrt{\frac{1}{30} \sum_{i=1}^{30} \left(y_i - \hat{y}_i^{(r)}\right)^2}$$
$$R^2_{\text{pool}}^{(r)} = 1 - \frac{\sum_{i=1}^{30} \left(y_i - \hat{y}_i^{(r)}\right)^2}{\sum_{i=1}^{30} \left(y_i - \bar{y}\right)^2}$$

The reported performance represents the expectation across all 20 repetitions:
$$\mathbb{E}[\text{RMSE}_{\text{pool}}] = 4.480 \pm 0.134 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad \mathbb{E}[R^2_{\text{pool}}] = 0.688 \pm 0.019$$

---

## 3. Discrepancy Reconciliation: 5 Repeats vs. 20 Repeats

To ensure complete transparency regarding the Stage 4/5 narrative description ($5 \times 5$-fold / 25 folds):
- If metrics are averaged across the **first 5 repeats (25 folds)**:
  $$\text{RMSE} = 4.499 \pm 0.090 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad R^2 = 0.686 \pm 0.013$$
- If metrics are averaged across **all 20 repeats (100 folds)**:
  $$\text{RMSE} = 4.480 \pm 0.134 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad R^2 = 0.688 \pm 0.019$$

The difference is less than $0.019$ in RMSE and $0.002$ in $R^2$, confirming that the reported canonical values originate from the complete 20-repeat execution.

---

## 4. Benchmark Established

The objective of Stage 7.1 is to test whether feature engineering, non-linear machine learning regressors, hyperparameter optimization, and alternative transcriptomic representations can defensibly elevate $R^2$ from **$0.688$ towards $0.80$**.

Baseline M1 is confirmed as the definitive point of comparison.
