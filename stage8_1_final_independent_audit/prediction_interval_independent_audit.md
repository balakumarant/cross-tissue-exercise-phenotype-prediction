# Independent Biostatistical Audit: Prediction Interval Construction and Coverage Validity

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8.1 — Final Independent Statistical Discrepancy Audit and Model Lock  
**Auditor**: Senior Biostatistician & Independent Machine Learning Validation Auditor  
**Date**: October 30, 2026  
**Status**: AUDITED & CLASSIFICATION FORMALLY CORRECTED  

---

## 1. Executive Summary

This independent biostatistical audit evaluates the prediction interval methodology implemented in Stage 8 ([`stage8_full_model_completion/07_uncertainty_calibration/run_calibration_analysis.py`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage8_full_model_completion/07_uncertainty_calibration/run_calibration_analysis.py)) and reported in `calibration_analysis.csv` and `prediction_interval_analysis.md`.

In Stage 8, empirical coverage rates of **90.00%** (nominal 90%) and **95.67%** (nominal 95%) were reported based on 600 cross-validated predictions. Our audit critically examined whether this calibration pipeline supports valid out-of-sample coverage claims for prospective unseen animals.

### Critical Audit Finding:
The Stage 8 prediction intervals **do not satisfy the formal requirements of inductive or split-conformal prediction for independent prospective subjects**. Specifically:
1. **Self-Referential Calibration**: The quantile thresholds ($q_{0.90}, q_{0.95}$) and residual standard error ($\hat{\sigma}$) were computed from the aggregated pool of 600 out-of-fold residuals, and coverage was subsequently evaluated **on that exact same set of 600 residuals**. By mathematical definition, the empirical $\alpha$-quantile of any sample of size $M$ contains exactly $\lceil M\alpha \rceil / M$ of the observations. The reported 90.00% coverage was an algebraic artifact of evaluating a quantile against its own sample.
2. **Pseudoreplication of Resampled Residuals**: The 600 evaluations represent **30 unique animals evaluated 20 times each** across different cross-validation splits. Because out-of-fold predictions for the same animal across repeats are strongly correlated ($\text{ICC} > 0.85$), the 600 evaluation points are **not statistically independent**.
3. **Absence of Disjoint Inner Calibration Split**: Calibration was performed post-hoc across the resampled test outputs rather than through a strictly disjoint calibration set held out inside each training fold.

### Remediation Directive:
All reported prediction intervals must be formally relabeled as **exploratory descriptive prediction intervals** reflecting the empirical spread of cross-validation residuals. Claims of certified distribution-free out-of-sample coverage guarantees must be expunged from the manuscript.

---

## 2. Technical Audit of the Prediction Interval Implementation

### Table 1: Independent Methodological Evaluation of Prediction Interval Components

| Audit Dimension | Stage 8 Implementation (`run_calibration_analysis.py`) | Formal Biostatistical Standard | Compliance Status | Defect & Remediation Analysis |
| :--- | :--- | :--- | :---: | :--- |
| **Interval Construction Method** | Parametric: $\hat{y} \pm z \cdot \hat{\sigma}_{\text{pooled}}$<br>Empirical: $\hat{y} \pm \text{quantile}(|e_{1..600}|, 1-\alpha)$ | Inductive Conformal: Non-conformity scores computed on an independent calibration fold disjoint from training and testing. | **EXPLORATORY ONLY** | The empirical margin was computed post-hoc from the pooled test set errors, functioning as an empirical residual quantile rather than a conformal predictor. |
| **Calibration Data Independence** | Computed on the pool of 600 test-fold residuals ($20 \text{ repeats} \times 5 \text{ folds} \times 6 \text{ animals}$). | Disjoint dataset $\mathcal{D}_{\text{cal}} \cap \mathcal{D}_{\text{eval}} = \emptyset$. | **FAILED (Dependent)** | Calibration and evaluation were performed on the exact same observations ($\mathcal{D}_{\text{cal}} = \mathcal{D}_{\text{eval}}$). Evaluating coverage on the calibration pool is self-referential. |
| **Fold-Level Nested Calibration** | Calibration was NOT performed within each individual training fold. | Split-conformal calibration within each fold: train on $N_{\text{tr}}$, calibrate on $N_{\text{cal}}$, test on $N_{\text{te}}$. | **ABSENT** | In each fold ($N=30$), partitioning into train ($N=18$), calibration ($N=6$), and test ($N=6$) would starve the training set, causing severe estimator instability. |
| **Subject Repeated Contributions** | The 30 animals contribute exactly 20 predictions each to the 600 evaluations. | Unique, independent subjects per calibration and test point ($N_{\text{subjects}} = N_{\text{obs}}$). | **PSEUDOREPLICATION** | The effective degrees of freedom is $N=30$, not $N=600$. Standard errors on coverage are underestimated by a factor of $\sqrt{20} \approx 4.47$. |
| **Evaluations Statistical Independence** | Assumed 600 independent evaluations ($n = 600$). | Observations must be exchangeable and independent: $\text{Cov}(e_i, e_j) = 0 \quad \forall i \neq j$. | **VIOLATED** | Predictions for the same animal across repeats share biological identity and have high covariance. Only 30 independent units of observation exist. |
| **Animal-Level Consensus Coverage** | Also evaluated on consensus residuals: $|\bar{y}_i - \bar{\hat{y}}_i| \le z \cdot \hat{\sigma}_{\text{pooled}}$ for $N=30$. | Empirical coverage over $N=30$ unique animal consensus errors. | **PARTIALLY VALID (Descriptive)** | Over unique animals, 90% parametric coverage is $27/30 = 90.0\%$, and 95% coverage is $29/30 = 96.7\%$ ($\Delta\text{VO}_{2\text{max}}$). Must be labeled descriptive due to small $N$. |

---

## 3. Mathematical Analysis of the Calibration Failure

In `run_calibration_analysis.py`, lines 35–45:
```python
# 1. Residual pool across all 20 repeats (N = 600)
residuals = sub_folds['residual'].values
sigma_hat = np.sqrt(np.mean(residuals**2))

# 2. Empirical quantile computed from residuals
q_emp = np.quantile(np.abs(residuals), alpha_nom)

# 3. Coverage evaluated on the SAME residuals
covered_empirical = (np.abs(sub_folds['residual']) <= q_emp).mean()
```

### Why this is mathematically invalid for out-of-sample claims:
Let $Z = \{|e_1|, |e_2|, \dots, |e_M|\}$ be any arbitrary set of positive real numbers. By definition of the sample quantile function, for $\alpha \in (0, 1)$:
$$q_\alpha = \inf \left\{ x : \frac{1}{M} \sum_{k=1}^M \mathbb{I}(|e_k| \le x) \ge \alpha \right\}$$
Consequently:
$$\frac{1}{M} \sum_{k=1}^M \mathbb{I}(|e_k| \le q_\alpha) \approx \alpha$$
The fact that `covered_empirical` equaled **exactly 0.9000** for $\alpha = 0.90$ was an inevitable mathematical tautology of evaluating the quantile function on its own generating data. It provides **zero evidence** regarding the coverage of an unobserved future animal.

### The Sample Size Barrier to True Conformal Prediction in $N = 30$:
To execute valid split-conformal prediction with a $(1-\alpha) = 0.90$ coverage guarantee on finite samples:
The conformal quantile requires:
$$p = \frac{\lceil (n_{\text{cal}} + 1)(1 - \alpha) \rceil}{n_{\text{cal}}}$$
If $N = 30$ is partitioned in each fold into:
- $N_{\text{train}} = 18$
- $N_{\text{cal}} = 6$
- $N_{\text{test}} = 6$

Then for $\alpha = 0.10$ (90% interval):
$$p = \frac{\lceil 7 \times 0.90 \rceil}{6} = \frac{7}{6} > 1.0$$
**It is mathematically impossible to construct a finite-sample 90% or 95% conformal prediction interval with a calibration set of size $N_{\text{cal}} = 6$**, because $N_{\text{cal}}$ must be at least $\lceil 1/\alpha \rceil - 1 = 9$ observations to define a single 90% upper bound, and at least $19$ observations for a 95% bound.

---

## 4. Corrected Biostatistical Interpretation and Manuscript Guidelines

To ensure scientific honesty and methodological accuracy in the research manuscript:

1. **Expunge Conformal Coverage Guarantees**:
   The manuscript must **not** claim that the modeling pipeline generates "statistically guaranteed conformal prediction intervals" or "empirically calibrated 90.00% out-of-sample coverage".
2. **Label Intervals as Exploratory Empirical Margins**:
   The intervals must be explicitly presented as **exploratory empirical prediction bands** derived from the pooled out-of-fold cross-validation residual standard deviation:
   - For individual $\Delta\text{VO}_{2\text{max}}$: $\hat{y}_* \pm 8.79\ \text{mL/kg/min}$ ($95\%$ descriptive error band, reflecting $\pm 1.96 \cdot \text{RMSE}_{\text{OOF}}$).
   - For individual $\Delta\%\text{ Body Fat}$: $\hat{y}_* \pm 3.27\%$ ($95\%$ descriptive error band).
3. **Explicit Methodological Disclosure in Manuscript Limitations**:
   The manuscript must include the following formal statement:
   > *"Prediction intervals reported for individual animals (±8.79 mL/kg/min for $\Delta\text{VO}_{2\text{max}}$ and ±3.27% for $\Delta\%\text{ Body Fat}$) represent exploratory descriptive spreads computed from pooled out-of-fold cross-validation residuals. Due to the cohort size constraint ($N=30$), a separate, disjoint calibration cohort could not be held out without degrading training sample size ($N_{\text{train}}=24$). Consequently, these intervals do not carry formal distribution-free finite-sample coverage guarantees and must be validated in prospective cohorts."*
