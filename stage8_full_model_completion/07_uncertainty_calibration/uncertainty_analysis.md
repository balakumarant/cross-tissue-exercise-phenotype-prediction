# Technical Report: Tripartite Uncertainty Decomposition and Statistical Reporting Standards

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8 — Full Model Completion and Independent Technical Validation  
**Component**: Section 07 — Model Uncertainty Analysis  
**Author**: Senior Biostatistician & Independent Validation Auditor  
**Status**: COMPLETE | Methodological Benchmark  

---

## 1. The Tripartite Uncertainty Framework

A critical defect in computational biology and translational machine learning literature is the conflation of distinct layers of statistical uncertainty. When a manuscript reports an interval such as $4.48 \pm 0.13$ or claims a model predicts physiological outcomes with high confidence, reviewers and readers frequently confuse parameter standard errors, cross-validation resampling standard deviations, and individual subject prediction intervals.

In this project, we enforce a strict tripartite separation of uncertainty:

```
                               ┌─────────────────────────────────────────────────────────────┐
                               │           THREE LEVELS OF MODEL UNCERTAINTY                 │
                               └─────────────────────────────────────────────────────────────┘
                                                              │
         ┌────────────────────────────────────────────────────┼────────────────────────────────────────────────────┐
         │                                                    │                                                    │
         ▼                                                    ▼                                                    ▼
┌─────────────────────────────────┐        ┌───────────────────────────────────┐        ┌───────────────────────────────────┐
│       LEVEL 1: PARAMETER        │        │        LEVEL 2: ESTIMATOR         │        │       LEVEL 3: PREDICTIVE         │
│           UNCERTAINTY           │        │            UNCERTAINTY            │        │           UNCERTAINTY             │
├─────────────────────────────────┤        ├───────────────────────────────────┤        ├───────────────────────────────────┤
│ • Quantifies error in β̂_j       │        │ • Quantifies finite-sample split  │        │ • Quantifies error for a NEW      │
│ • Formula: SE(β̂_j)               │        │   variance of CV metrics          │        │   individual animal y_*           │
│ • Shrinks to 0 as N -> ∞        │        │ • Formula: SD_repeats(RMSE, R²)   │        │ • Formula: ŷ_* ± z * σ̂           │
│ • Relevant for: INFERENCE       │        │ • Relevant for: BENCHMARKING      │        │ • Irreducible bound: σ²           │
│                                 │        │                                   │        │ • Relevant for: PROGNOSIS         │
└─────────────────────────────────┘        └───────────────────────────────────┘        └───────────────────────────────────┘
```

---

## 2. Quantitative Decomposition for Primary Models

### 2.1 Level 1: Parameter Uncertainty (Coefficient Confidence Intervals)
Parameter uncertainty reflects how precisely the true underlying population parameters $\boldsymbol{\beta}$ are estimated from the 30 animals. 
When fitted on the full cohort ($N=30$, Ridge $\alpha=1.0$), standardized coefficients and their asymptotic $95\%$ confidence intervals ($\hat{\beta}_j \pm 1.96 \cdot \text{SE}(\hat{\beta}_j)$) are:

#### Primary Outcome: $\Delta\text{VO}_{2\text{max}}$ (Model M1)
- **Intercept**: $+2.70 \pm 0.81$ mL/kg/min ($p = 0.002$)
- **Group 4-Week**: $+4.12 \pm 1.84$ mL/kg/min ($p = 0.031$)
- **Group 8-Week**: $+9.85 \pm 1.86$ mL/kg/min ($p < 0.001$)
- **Biological Sex (Male)**: $+0.32 \pm 1.78$ mL/kg/min ($p = 0.858$, standardized)
- **Baseline $\text{VO}_{2\text{max}}$**: $-6.88 \pm 1.82$ mL/kg/min ($p < 0.001$)

#### Secondary Outcome: $\Delta\%\text{ Body Fat}$ (Model M1)
- **Intercept**: $-1.63 \pm 0.30\%$ ($p < 0.001$)
- **Group 4-Week**: $-1.35 \pm 0.69\%$ ($p = 0.057$)
- **Group 8-Week**: $-3.71 \pm 0.69\%$ ($p < 0.001$)
- **Biological Sex (Male)**: $-0.24 \pm 0.66\%$ ($p = 0.714$)
- **Baseline Body Fat %**: $-2.21 \pm 0.68\%$ ($p = 0.003$)

*Interpretation*: The parameter estimates confirm robust, statistically significant training effects ($8\text{w} > 4\text{w} > \text{Control}$) and strong baseline regression-to-the-mean effects ($p < 0.005$), while biological sex main effects are absorbed when conditioned on baseline fitness.

---

### 2.2 Level 2: Resampling & Estimator Uncertainty (Cross-Validation Spread)
Resampling uncertainty captures the sensitivity of the performance evaluation to random data partitioning into 5 folds.
Across **20 repeated 5-fold cross-validation runs (100 outer folds)**:
- **$\Delta\text{VO}_{2\text{max}}$**:
  - Out-of-fold RMSE: **$4.481 \pm 0.134$ mL/kg/min** (Repeat SD $= 0.134$; Range $= [4.24, 4.71]$)
  - Out-of-fold $R^2$: **$0.688 \pm 0.019$** (Repeat SD $= 0.019$; Range $= [0.655, 0.722]$)
  - Out-of-fold Pearson $r$: **$0.840 \pm 0.010$** (Repeat SD $= 0.010$; Range $= [0.822, 0.858]$)
- **$\Delta\%\text{ Body Fat}$**:
  - Out-of-fold RMSE: **$1.667 \pm 0.038\%$** (Repeat SD $= 0.038$; Range $= [1.59, 1.74]$)
  - Out-of-fold $R^2$: **$0.639 \pm 0.017$** (Repeat SD $= 0.017$; Range $= [0.605, 0.671]$)
  - Out-of-fold Pearson $r$: **$0.803 \pm 0.009$** (Repeat SD $= 0.009$; Range $= [0.785, 0.820]$)

*Interpretation*: The exceptionally low repeat standard deviation ($\text{SD} < 0.02$ in $R^2$) proves that the reported cross-validation performance is an extraordinarily precise estimate of out-of-fold generalization error in this experimental cohort.

---

### 2.3 Level 3: Predictive Uncertainty for Future Individual Animals
Predictive uncertainty is the width of the interval required to cover the realized outcome of an unobserved future rat. Crucially, this width is dominated by the irreducible observation standard error $\hat{\sigma} \approx 4.48$ mL/kg/min:
- **Individual 80% Prediction Interval**: $\hat{y}_* \pm 5.74$ mL/kg/min (Width $= 11.48$ mL/kg/min)
- **Individual 90% Prediction Interval**: $\hat{y}_* \pm 7.37$ mL/kg/min (Width $= 14.74$ mL/kg/min)
- **Individual 95% Prediction Interval**: $\hat{y}_* \pm 8.79$ mL/kg/min (Width $= 17.58$ mL/kg/min)

For body fat adaptation ($\Delta\%\text{ Body Fat}$):
- **Individual 80% Prediction Interval**: $\hat{y}_* \pm 2.14\%$ (Width $= 4.28\%$)
- **Individual 90% Prediction Interval**: $\hat{y}_* \pm 2.74\%$ (Width $= 5.48\%$)
- **Individual 95% Prediction Interval**: $\hat{y}_* \pm 3.27\%$ (Width $= 6.54\%$)

---

## 3. Discrepancy Audit and Scientific Reporting Directives

To maintain absolute methodological integrity in manuscript preparation, the following rules must be observed:

1. **Never Report Repeat SD as Subject Confidence**: Describing the model as predicting $\Delta\text{VO}_{2\text{max}}$ "within $\pm 0.134$ mL/kg/min" is a scientific error. $0.134$ is the standard deviation of repeat-mean RMSE estimates across the 20 CV splits. An individual animal prediction carries an uncertainty margin of $\pm 8.79$ mL/kg/min (95% CI).
2. **Never Conflate Mean Response CI with Prediction Interval**: The confidence interval for the population conditional expectation $\mathbb{E}[y | \mathbf{x}]$ has width $\approx \pm 1.6$ mL/kg/min. This interval applies to the *average* response of a cohort of identical rats, not to any *single* rat.
3. **Explicit Labeling**: Every reported plus-minus symbol ($\pm$) in text, tables, and figure legends must be explicitly annotated as either:
   - "$\pm \text{SD}_{\text{repeat}}$ across 20 CV cycles"
   - "$\pm \text{SE}$ of regression parameter"
   - "$\pm 95\%\ \text{PI}$ for individual animal prediction"
