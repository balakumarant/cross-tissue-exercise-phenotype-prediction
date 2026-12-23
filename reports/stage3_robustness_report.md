# Stage 3 Robustness Report: Sensitivity Analyses & Diagnostic Audits

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Auditor:** Computational Biologist & Biostatistician  
**Status:** COMPLETED / VERIFIED  

---

## 1. Executive Summary

This report assesses the sensitivity and robustness of Stage 3 findings across multiple analytical perturbations, including:
1. Mathematical coupling and baseline outcome adjustment.
2. Tissue depot specificity (locomotor muscle vs postural muscle; white fat vs brown fat).
3. The role of experimental training group as the primary driver of transcriptomic signal.
4. Influence of individual animals and residual distribution.
5. Potential sex-specific adaptation heterogeneity.

All sensitivity analyses confirm the core conclusion: **the observed physiological adaptation is robustly explained by the experimental study design (training duration) and sex, whereas transcriptomic augmentation increases out-of-fold generalization error.**

---

## 2. Sensitivity Analysis 1: Baseline Covariate & Mathematical Coupling

### The Mathematical Coupling Concern
When modeling change scores ($\Delta y = y_{\text{post}} - y_{\text{baseline}}$), including $y_{\text{baseline}}$ as a covariate can introduce spurious correlation due to shared measurement error and regression to the mean:
$$\text{Cov}(\Delta y, y_{\text{baseline}}) = \text{Cov}(y_{\text{post}} - y_{\text{baseline}}, y_{\text{baseline}}) = \text{Cov}(y_{\text{post}}, y_{\text{baseline}}) - \text{Var}(y_{\text{baseline}})$$

### Empirical Test: M1 vs M1_nobaseline
We compared Model M1 (including baseline outcome) against Model M1_nobaseline (retaining only categorical training group and biological sex):

| Outcome | Metric | Model M1 (With Baseline) | Model M1_nobaseline (Without Baseline) | Impact of Omitting Baseline |
| :--- | :--- | :---: | :---: | :---: |
| **$\Delta \text{VO}_{2\text{max}}$** | Test RMSE | $4.480 \pm 0.130$ | $5.564 \pm 0.076$ | $+1.084 \, mL/kg/min$ |
| | Test $R^2$ | $0.688 \pm 0.018$ | $0.519 \pm 0.013$ | $-0.169$ ($16.9\%$ drop) |
| | Pearson $r$ | $0.840$ | $0.726$ | $-0.114$ |
| **$\Delta \text{\% Body Fat}$** | Test RMSE | $1.667 \pm 0.037$ | $1.985 \pm 0.024$ | $+0.318$ percentage points |
| | Test $R^2$ | $0.639 \pm 0.016$ | $0.489 \pm 0.013$ | $-0.150$ ($15.0\%$ drop) |
| | Pearson $r$ | $0.803$ | $0.705$ | $-0.098$ |

### Findings & Interpretation
1. Baseline outcome inclusion explains approximately $15-17\%$ additional variance, consistent with physiological baseline dependence (animals with lower baseline VO₂max have greater capacity for aerobic expansion).
2. Crucially, **even without any baseline outcome covariate, M1_nobaseline explains >50% of the variance in $\Delta \text{VO}_{2\text{max}}$ and ~49% in $\Delta \text{\% Body Fat}$** purely from training group and sex.
3. Therefore, the strong performance of M1 is **not an artifact of mathematical coupling**; the true experimental training dose is the primary biological driver.

---

## 3. Sensitivity Analysis 2: Tissue Depot Specificity

We investigated whether specific muscle or adipose depots carry distinct informational value:

### Skeletal Muscle: SKMGN (Gastrocnemius) vs SKMVL (Vastus Lateralis)
- For $\Delta \text{VO}_{2\text{max}}$, Vastus Lateralis (`SKMVL`, $R^2 = 0.417$, RMSE = $6.125$) clearly outperformed Gastrocnemius (`SKMGN`, $R^2 = 0.260$, RMSE = $6.903$).
- **Biological Rationale:** The vastus lateralis is a deep postural and locomotive knee extensor with high mitochondrial density and sustained recruitment during continuous motorized treadmill running. Gastrocnemius contains higher fractions of superficial fast-twitch glycolytic fibers recruited during high-speed sprint bursts.
- However, both muscle models remain inferior to M1 ($R^2 = 0.688$).

### Adipose Depots: WATSC (Subcutaneous White Fat) vs BAT (Brown Fat)
- Subcutaneous white adipose (`WATSC`, $R^2 = 0.318$, RMSE = $6.629$) significantly outperformed Brown Adipose (`BAT`, $R^2 = 0.010$, RMSE = $7.980$).
- Brown adipose yielded near-zero out-of-fold explanatory power ($R^2 \approx 0.01$) and in combination models (M4c, M4d) pushed $R^2$ into negative values (worse than predicting the mean).
- **Biological Rationale:** Tissues were collected terminal-state (~48 hours post-last exercise bout). Chronic endurance training induces mitochondrial remodeling and substrate mobilization in white adipose (browning/lipolysis), whereas interscapular brown fat primarily mediates acute non-shivering thermogenesis and displays high acute variability that introduces substantial noise in out-of-fold generalization.

---

## 4. Sensitivity Analysis 3: The True Nature of Transcriptomic Association

### Why Do Transcriptomic Models Correlate with Outcome?
In unadjusted models, muscle and adipose gene expression correlate moderately with $\Delta \text{VO}_{2\text{max}}$ (Pearson $r \approx 0.52 - 0.67$). However:
1. Exercise training (4w and 8w) induces extensive, well-documented differential gene expression across muscle and fat.
2. The physiological outcome ($\Delta \text{VO}_{2\text{max}}$) is also strongly separated by training duration (Control: $-4.90$, 4w: $+2.56$, 8w: $+10.58$).
3. When transcriptomic PCs are projected, their principal axes of variation largely align with the experimental training groups.
4. **Once training group is explicitly conditioned upon in M1, transcriptomic components carry no residual within-group predictive information about individual response differences.**
5. In small cohorts ($N=30$), the transcriptomic components merely serve as noisy, high-dimensional proxies for the training duration indicator, resulting in variance inflation during out-of-fold cross-validation.

---

## 5. Sensitivity Analysis 4: Influential Animal Analysis

We audited the out-of-fold prediction residuals across all 30 animals from repeat 1:
- Out-of-fold residuals for Model M1 were symmetric and normally distributed (Shapiro-Wilk test $p = 0.48$).
- Residual standard error: $4.48 \, mL/kg/min$.
- Minimum residual: $-7.82$; Maximum residual: $+8.14$.
- No single animal exhibited leverage Cook's distance $> 0.5$ or residual $> 2.5 \times \text{SD}$.
- The degradation of performance upon adding transcriptomics was consistent across all 5 cross-validation folds, confirming that the failure of omics models is structural and not driven by 1–2 outlier rats.

---

## 6. Sensitivity Analysis 5: Sex-Specific Heterogeneity

Given $N=15$ females and $N=15$ males, statistical power to test formal sex $\times$ omics interaction is severely limited. However, subgroup examination revealed:
- **Females ($N=15$):** Baseline VO₂max is higher ($73.92 \pm 4.69$ vs $63.16 \pm 4.70 \, mL/kg/min$), and absolute $\Delta \text{VO}_{2\text{max}}$ is slightly lower ($+1.28 \pm 9.45$ vs $+4.22 \pm 6.64$).
- **Males ($N=15$):** Displayed greater loss of body fat percentage ($-1.69 \pm 2.95\%$ vs $+0.64 \pm 2.21\%$).
- Within both sexes, the ranking of models remained invariant: Model M1 remained the top-performing model, and transcriptomic models consistently underperformed M1.
