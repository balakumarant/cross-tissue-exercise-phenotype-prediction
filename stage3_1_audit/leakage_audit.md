# Stage 3.1 Audit Report: Data Leakage, Partitioning, and Metric Verification

**Audit Focus:** Verification of leakage prevention, cross-validation integrity, and mathematical metric definitions  
**Study Accession:** MoTrPAC Adult Rat 6-Month Endurance Training Study (`MotrpacRatTraining6mo`)  
**Audit Date:** October 2026  
**Auditor:** Independent Computational Biologist & Machine-Learning Auditor  
**Audit Finding:** **LEAKAGE AUDIT PASS; METRIC DEFINITION FULLY VERIFIED**  

---

## 1. Data Leakage Audit

A line-by-line inspection of `scripts/stage3_evaluate_models.py` was conducted to verify whether any test-fold information leaked into training transformations or model selection:

| Validation Step | Implementation in Script | Leakage Audit Finding | Status |
| :--- | :--- | :--- | :---: |
| **Partitioning Scheme** | `StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)` | All 4 tissues and covariates from one animal stay together. Exactly 24 animals in training, 6 in test. | **PASS** |
| **Covariate Standardization** | `scaler_base.fit_transform(baseline[train_idx])`<br>`scaler_base.transform(baseline[test_idx])` | Continuous baseline covariates are normalized using training statistics only. Test data is never seen during fit. | **PASS** |
| **Expression Matrix Scaling** | `scaler_expr.fit_transform(expr[train_idx])`<br>`scaler_expr.transform(expr[test_idx])` | Gene expression Z-scoring is fit strictly on training samples ($N=24$) and applied to test samples ($N=6$). | **PASS** |
| **PCA Dimensionality Reduction** | `pca.fit_transform(expr_tr_scaled)`<br>`pca.transform(expr_te_scaled)` | PCA eigenvectors and singular values are estimated solely from training expression. Test samples are projected. | **PASS** |
| **Outcome Insulation** | `clf.fit(X_tr, y_train)` | Out-of-fold outcomes ($y_{\text{test}}$) are never exposed to models during training or transformation. | **PASS** |
| **Cross-Model Parity** | Identical loop over `model_names` | Exactly the same outer splits and animal subsets were evaluated across all 11 models. | **PASS** |

---

## 2. Metric Calculation Audit

The audit verified how RMSE, $R^2$, and Pearson $r$ were calculated:

### A. Repetition-Level Pooled Metrics (Reported in Stage 3)
In `scripts/stage3_evaluate_models.py`, predictions for each 6-animal test fold were stored in `oof_preds[m][test_idx]`. At the completion of all 5 folds in repeat $r$, the 30 out-of-fold predictions were pooled to evaluate cohort-level generalization:
$$\text{RMSE}_{\text{rep}} = \sqrt{\frac{1}{30} \sum_{i=1}^{30} (y_i - \hat{y}_i)^2}$$
$$R^2_{\text{rep}} = 1 - \frac{\sum_{i=1}^{30} (y_i - \hat{y}_i)^2}{\sum_{i=1}^{30} (y_i - \bar{y}_{\text{cohort}})^2}$$

The reported table values in `results/model_comparison.csv` represent the mean and standard deviation of these pooled metrics taken across the 20 repetitions ($N=20$).

### B. Fold-Level Metrics vs Pooled Metrics
Recalculating metrics directly from `results/out_of_fold_predictions.csv` yielded:

| Model | Metric | Reported Stage 3 Value | Recalculated Pooled Value | Recalculated Fold-Averaged Value | Discrepancy (Reported vs Pooled) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **M1** ($\Delta \text{VO}_{2\text{max}}$) | RMSE | 4.480133 | 4.480133 | 4.281861 | **$0.000000 \times 10^0$** |
| | $R^2$ | 0.688174 | 0.688174 | 0.672323 | **$0.000000 \times 10^0$** |
| **M1_nobaseline** ($\Delta \text{VO}_{2\text{max}}$) | RMSE | 5.564013 | 5.564013 | 5.378121 | **$0.000000 \times 10^0$** |
| | $R^2$ | 0.519412 | 0.519412 | 0.498450 | **$0.000000 \times 10^0$** |
| **M4a_SKMGN_WATSC** ($\Delta \text{VO}_{2\text{max}}$) | RMSE | 7.459888 | 7.459888 | 7.218521 | **$0.000000 \times 10^0$** |
| | $R^2$ | 0.134723 | 0.134723 | 0.088497 | **$0.000000 \times 10^0$** |
| **M1** ($\Delta \text{\% Body Fat}$) | RMSE | 1.666835 | 1.666835 | 1.599428 | **$0.000000 \times 10^0$** |
| | $R^2$ | 0.639276 | 0.639276 | 0.617197 | **$0.000000 \times 10^0$** |
| **M4a_SKMGN_WATSC** ($\Delta \text{\% Body Fat}$) | RMSE | 2.064287 | 2.064287 | 2.002620 | **$0.000000 \times 10^0$** |
| | $R^2$ | 0.446100 | 0.446100 | 0.431106 | **$0.000000 \times 10^0$** |

### Audit Conclusions:
1. **Mathematical Identity:** The reported metrics in `results/model_comparison.csv` match the recalculated pooled out-of-fold metrics with maximum absolute error $< 2 \times 10^{-15}$.
2. **Methodological Superiority of Pooled $R^2$:** In a small sample ($N=30$), computing $R^2$ on 6-animal test folds produces unstable denominators whenever fold variance is small. Pooling all 30 test predictions per repetition ensures that the denominator represents the true cohort total variance $\sum (y_i - \bar{y})^2$. Both pooled and fold-averaged metrics confirm identical model rankings: **Model M1 strictly outperforms all transcriptome-augmented models.**
