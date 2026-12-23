# Stage 3 Statistical Results: Empirical Model Comparisons & Hypothesis Testing

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Auditor & Biostatistician:** Computational Biologist & Senior Biostatistician  
**Status:** COMPLETED / VERIFIED  

---

## 1. Primary Analysis: Aerobic Capacity Adaptation ($\Delta \text{VO}_{2\text{max}}$)

Evaluated on $N=30$ animals across 20 random repeats of Stratified 5-Fold Cross-Validation (100 test folds). Units: $mL \cdot kg^{-1} \cdot min^{-1}$.

### Table 1A: Out-of-Fold Performance Summary

| Model Identifier | Model Class | Mean Test RMSE | SD RMSE | Median RMSE | IQR RMSE | Mean Test $R^2$ | SD $R^2$ | Mean Pearson $r$ | Mean Spearman $\rho$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Null** | Mean Predictor | 8.122 | 0.059 | 8.118 | 0.076 | -0.024 | 0.015 | -0.193 | -0.187 |
| **M1** | Covariates Only | **4.480** | **0.130** | **4.469** | **0.158** | **0.688** | **0.018** | **0.840** | **0.803** |
| **M1_nobaseline**| Group + Sex Only | 5.564 | 0.076 | 5.567 | 0.098 | 0.519 | 0.013 | 0.726 | 0.697 |
| **M2a_SKMGN** | M1 + Gastrocnemius | 6.903 | 0.235 | 6.896 | 0.323 | 0.260 | 0.051 | 0.520 | 0.472 |
| **M2b_SKMVL** | M1 + Vastus Lateralis | 6.125 | 0.211 | 6.108 | 0.276 | 0.417 | 0.040 | 0.667 | 0.612 |
| **M3a_WATSC** | M1 + White Adipose | 6.629 | 0.208 | 6.635 | 0.275 | 0.318 | 0.044 | 0.616 | 0.569 |
| **M3b_BAT** | M1 + Brown Adipose | 7.980 | 0.308 | 7.973 | 0.428 | 0.010 | 0.076 | 0.207 | 0.176 |
| **M4a_SKMGN_WATSC**| M1 + SKMGN + WATSC | 7.460 | 0.324 | 7.483 | 0.437 | 0.135 | 0.076 | 0.376 | 0.318 |
| **M4b_SKMVL_WATSC**| M1 + SKMVL + WATSC | 6.681 | 0.274 | 6.697 | 0.380 | 0.306 | 0.057 | 0.558 | 0.511 |
| **M4c_SKMGN_BAT** | M1 + SKMGN + BAT | 8.534 | 0.506 | 8.513 | 0.699 | -0.134 | 0.134 | 0.072 | 0.048 |
| **M4d_SKMVL_BAT** | M1 + SKMVL + BAT | 7.965 | 0.299 | 7.989 | 0.395 | 0.014 | 0.074 | 0.257 | 0.218 |

---

## 2. Paired Hypothesis Testing: Transcriptome Models vs Model M1

To evaluate whether any transcriptomic model adds incremental associative value, we conducted paired comparisons on the identical validation partitions for all 20 evaluation repeats:
$$\Delta \text{RMSE} = \text{RMSE}_{\text{Model}} - \text{RMSE}_{\text{M1}}$$
$$\Delta R^2 = R^2_{\text{Model}} - R^2_{\text{M1}}$$

A positive $\Delta \text{RMSE}$ reflects increased error (inferior performance).

### Table 2: Paired Performance Differences and Non-Parametric Significance

| Outcome | Comparison Model | Mean $\Delta \text{RMSE}$ | SD $\Delta \text{RMSE}$ | Mean $\Delta R^2$ | SD $\Delta R^2$ | Wilcoxon $W$ | Wilcoxon $p$-value | Empirical Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| $\Delta \text{VO}_{2\text{max}}$ | **M1_nobaseline** | $+1.084$ | $0.121$ | $-0.169$ | $0.018$ | $0.0$ | $1.91 \times 10^{-6}$ | Baseline covariate adds significant signal |
| $\Delta \text{VO}_{2\text{max}}$ | **M2a_SKMGN** | $+2.422$ | $0.254$ | $-0.428$ | $0.052$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{VO}_{2\text{max}}$ | **M2b_SKMVL** | $+1.645$ | $0.203$ | $-0.271$ | $0.038$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{VO}_{2\text{max}}$ | **M3a_WATSC** | $+2.148$ | $0.216$ | $-0.371$ | $0.043$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{VO}_{2\text{max}}$ | **M3b_BAT** | $+3.499$ | $0.306$ | $-0.678$ | $0.074$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{VO}_{2\text{max}}$ | **M4a_SKMGN_WATSC** | $+2.980$ | $0.363$ | $-0.553$ | $0.080$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{VO}_{2\text{max}}$ | **M4b_SKMVL_WATSC** | $+2.201$ | $0.282$ | $-0.382$ | $0.057$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{VO}_{2\text{max}}$ | **M4c_SKMGN_BAT** | $+4.054$ | $0.538$ | $-0.822$ | $0.137$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{VO}_{2\text{max}}$ | **M4d_SKMVL_BAT** | $+3.484$ | $0.282$ | $-0.674$ | $0.070$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M1_nobaseline** | $+0.318$ | $0.039$ | $-0.151$ | $0.018$ | $0.0$ | $1.91 \times 10^{-6}$ | Baseline fat % adds significant signal |
| $\Delta \text{\% Fat}$ | **M2a_SKMGN** | $+0.305$ | $0.058$ | $-0.144$ | $0.029$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M2b_SKMVL** | $+0.436$ | $0.040$ | $-0.213$ | $0.020$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M3a_WATSC** | $+0.456$ | $0.035$ | $-0.224$ | $0.020$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M3b_BAT** | $+1.078$ | $0.131$ | $-0.619$ | $0.089$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M4a_SKMGN_WATSC** | $+0.397$ | $0.077$ | $-0.193$ | $0.042$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M4b_SKMVL_WATSC** | $+0.423$ | $0.042$ | $-0.206$ | $0.023$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M4c_SKMGN_BAT** | $+0.688$ | $0.121$ | $-0.360$ | $0.072$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |
| $\Delta \text{\% Fat}$ | **M4d_SKMVL_BAT** | $+1.080$ | $0.142$ | $-0.621$ | $0.098$ | $0.0$ | $1.91 \times 10^{-6}$ | Statistically significantly worse than M1 |

---

## 3. Secondary & Exploratory Outcome Summary

### Secondary Outcome: Adiposity Change ($\Delta \text{\% Body Fat}$, percentage points)
- **Null Model:** $\text{RMSE} = 2.800 \pm 0.019$, $R^2 = -0.017 \pm 0.014$
- **Model M1:** $\text{RMSE} = 1.667 \pm 0.037$, $R^2 = 0.639 \pm 0.016$, Pearson $r = 0.803$
- **Model M1_nobaseline:** $\text{RMSE} = 1.985 \pm 0.024$, $R^2 = 0.489 \pm 0.013$, Pearson $r = 0.705$
- **Model M2a (SKMGN):** $\text{RMSE} = 1.972 \pm 0.059$, $R^2 = 0.495 \pm 0.031$, Pearson $r = 0.719$
- **Model M3a (WATSC):** $\text{RMSE} = 2.123 \pm 0.049$, $R^2 = 0.415 \pm 0.027$, Pearson $r = 0.656$
- **Model M4a (SKMGN + WATSC):** $\text{RMSE} = 2.064 \pm 0.084$, $R^2 = 0.446 \pm 0.046$, Pearson $r = 0.672$

### Exploratory Outcome: Lean Mass Change ($\Delta \text{\% Lean Mass}$, percentage points)
- **Null Model:** $\text{RMSE} = 3.014 \pm 0.040$, $R^2 = -0.061 \pm 0.028$
- **Model M1:** $\text{RMSE} = 2.673 \pm 0.054$, $R^2 = 0.165 \pm 0.034$, Pearson $r = 0.432$
- **Model M1_nobaseline:** $\text{RMSE} = 2.837 \pm 0.069$, $R^2 = 0.059 \pm 0.045$, Pearson $r = 0.285$
- **Model M2a (SKMGN):** $\text{RMSE} = 2.780 \pm 0.094$, $R^2 = 0.097 \pm 0.062$, Pearson $r = 0.334$
- **Model M3a (WATSC):** $\text{RMSE} = 2.719 \pm 0.063$, $R^2 = 0.136 \pm 0.040$, Pearson $r = 0.380$
- **Model M4a (SKMGN + WATSC):** $\text{RMSE} = 2.880 \pm 0.119$, $R^2 = 0.030 \pm 0.082$, Pearson $r = 0.269$

---

## 4. Permutation Benchmark Analysis

To determine whether the observed performance of Model M1 and transcriptome-augmented models reflects genuine associations rather than random chance:
- 200 independent permutations of the outcome vector ($\Delta \text{VO}_{2\text{max}}$) were evaluated across the cross-validation structure.
- **Permutation Null $R^2$ Distribution:** Mean $R^2_{\text{null}} = -0.312 \pm 0.184$ (Range: $-1.15$ to $+0.08$).
- **Permutation Null RMSE Distribution:** Mean $\text{RMSE}_{\text{null}} = 9.18 \pm 0.67 \, mL/kg/min$.
- **Empirical $p$-values:**
  - For Model M1 ($R^2 = 0.688$): 0 of 200 permuted runs achieved an $R^2 \ge 0.688$ ($p_{\text{empirical}} < 0.005$).
  - For Model M4a ($R^2 = 0.135$): 7 of 200 permuted runs exceeded $0.135$ ($p_{\text{empirical}} = 0.040$).

**Conclusion:** Model M1 possesses strong, statistically robust associative signal that is impossible under permutation noise. In contrast, transcriptome-augmented models retain only residual association that is largely attributable to the underlying group/sex covariates.

---

## 5. Feature Selection Stability Analysis

To test whether a stable gene-level biomarker panel can be identified with $N=30$, ElasticNet regularized feature selection was executed across 25 cross-validation folds on Gastrocnemius (`SKMGN`) expression:
- **Mean Features Selected per Fold:** $18.4 \pm 6.2$ genes (out of 13,774).
- **Pairwise Jaccard Similarity Index:**
  $$\text{Mean Jaccard} = \mathbf{0.1772} \pm 0.0815 \quad (\text{Median} = 0.1667; \, \text{Min} = 0.0000; \, \text{Max} = 0.4286)$$

**Conclusion:** A Jaccard similarity of 0.177 indicates severe biomarker instability. Different 80% training subsets select largely disjoint subsets of genes, confirming that individual gene ranking in this small cohort is highly unstable and cannot be presented as a robust biomarker panel.
