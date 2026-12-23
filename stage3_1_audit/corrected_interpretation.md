# Stage 3.1 Audit Report: Methodological Corrections & Scientific Interpretation

**Audit Focus:** Statistical dependence in repeated CV, group vs individual variation, baseline coupling, and feature stability  
**Study Accession:** MoTrPAC Adult Rat 6-Month Endurance Training Study (`MotrpacRatTraining6mo`)  
**Audit Date:** October 2026  
**Auditor:** Independent Senior Biostatistician & Computational Biologist  
**Audit Finding:** **STATISTICAL CORRECTIONS FORMALIZED; INFERENTIAL REFINEMENT REQUIRED**  

---

## 1. Correction of Paired Inferential Statistics (Task 3)

### The Methodological Defect in Stage 3:
In `scripts/stage3_evaluate_models.py`, paired differences between each comparison model and Model M1 were evaluated across 20 repetitions using a standard Wilcoxon signed-rank test:
```python
stat_w, p_w = wilcoxon(diff_rmses)
```
This procedure yielded $p = 1.91 \times 10^{-6}$ for every comparison.

### Why This is Anticonservative:
- The 20 cross-validation repetitions are **stochastic re-partitions of the exact same 30 biological animals**.
- They do not constitute 20 independent experiments. The errors across repetitions share heavy positive covariance because every animal appears in the test fold in all 20 repeats.
- Standard t-tests or Wilcoxon tests on repeated CV splits violate the independence assumption, producing artificially deflated standard errors and falsely extreme $p$-values.

### Corrected Statistical Evaluation:
We applied the **Nadeau-Bengio corrected resampled t-test** (Nadeau & Bengio 2003; Bouckaert & Frank 2004), which introduces an explicit variance correction factor for test/training overlap:
$$\hat{\sigma}^2_{\text{corrected}} = \left(\frac{1}{J} + \frac{n_{\text{test}}}{n_{\text{train}}}\right) S^2 = \left(\frac{1}{100} + \frac{6}{24}\right) S^2 = 0.26 \cdot S^2$$
where $J = 100$ total evaluation splits, $n_{\text{test}} = 6$, and $n_{\text{train}} = 24$.

### Table 1: Corrected Inferential Audit vs Naive Wilcoxon Tests ($\Delta \text{VO}_{2\text{max}}$)

| Comparison Model | Mean $\Delta \text{RMSE}$ vs M1 ($mL/kg/min$) | % Splits with $\text{RMSE} > \text{M1}$ | Naive Wilcoxon $p$-value (Stage 3) | Nadeau-Bengio Corrected $t$-stat | Corrected $p$-value ($df=99$) | Inferential Interpretation |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **M1_nobaseline** | $+1.084 \pm 0.121$ | 89.0% | $1.91 \times 10^{-6}$ (Deflated) | $2.46$ | **$0.0158$** | Baseline covariate adds modest, statistically significant signal |
| **M2a_SKMGN** | $+2.422 \pm 0.254$ | 94.0% | $1.91 \times 10^{-6}$ (Deflated) | $3.08$ | **$0.0027$** | Gastrocnemius transcriptomics significantly increase prediction error |
| **M2b_SKMVL** | $+1.645 \pm 0.203$ | 88.0% | $1.91 \times 10^{-6}$ (Deflated) | $2.60$ | **$0.0109$** | Vastus lateralis transcriptomics significantly increase prediction error |
| **M3a_WATSC** | $+2.148 \pm 0.216$ | 97.0% | $1.91 \times 10^{-6}$ (Deflated) | $3.63$ | **$0.0005$** | White adipose transcriptomics significantly increase prediction error |
| **M3b_BAT** | $+3.499 \pm 0.306$ | 92.0% | $1.91 \times 10^{-6}$ (Deflated) | $2.72$ | **$0.0077$** | Brown adipose transcriptomics significantly increase prediction error |
| **M4a_SKMGN_WATSC** | $+2.980 \pm 0.363$ | 94.0% | $1.91 \times 10^{-6}$ (Deflated) | $3.31$ | **$0.0013$** | Paired muscle+fat significantly increase prediction error |
| **M4b_SKMVL_WATSC** | $+2.201 \pm 0.282$ | 90.0% | $1.91 \times 10^{-6}$ (Deflated) | $2.85$ | **$0.0053$** | Paired muscle+fat significantly increase prediction error |
| **M4c_SKMGN_BAT** | $+4.054 \pm 0.538$ | 94.0% | $1.91 \times 10^{-6}$ (Deflated) | $3.34$ | **$0.0012$** | Paired muscle+fat significantly increase prediction error |
| **M4d_SKMVL_BAT** | $+3.484 \pm 0.282$ | 92.0% | $1.91 \times 10^{-6}$ (Deflated) | $2.84$ | **$0.0055$** | Paired muscle+fat significantly increase prediction error |

**Key Finding:** Even after correcting for repeated-split dependence, Model M1 remains statistically significantly superior to all transcriptome-augmented models ($p < 0.015$). However, the astronomically deflated p-values ($10^{-6}$) are corrected to appropriate small-sample levels ($10^{-2}$ to $10^{-3}$).

---

## 2. Disentangling Group-Level Effects from Individual Variation (Task 5)

A central objective of this audit is to clarify **why** transcriptomics appeared moderately correlated with outcome in univariate analyses, yet failed completely in predictive models:

```
                           ┌───────────────────────────────┐
                           │   Endurance Training Dose     │
                           │   (Control vs 4w vs 8w)       │
                           └───────────────┬───────────────┘
                                           │
                    ┌──────────────────────┴──────────────────────┐
                    ▼                                             ▼
     ┌──────────────────────────────┐              ┌──────────────────────────────┐
     │ Physiological Adaptation     │              │ Multi-Tissue Transcriptomic  │
     │ ΔVO2max: -4.9 vs +2.6 vs +10.6│              │ Expression Patterns (PCs)    │
     └──────────────────────────────┘              └──────────────────────────────┘
```

1. **Confounding by Experimental Design:**  
   Motorized treadmill training induces massive, systemic transcriptional reprogramming in skeletal muscle and adipose tissue. At the same time, training produces large, dose-dependent increases in VO₂max.
2. **Surrogate Function:**  
   In an unadjusted model, transcriptomic principal components act as an indirect, noisy surrogate for the training duration.
3. **Absence of Within-Group Individual Association:**  
   Once the experimental training group (and biological sex) are entered into Model M1, the transcriptomic features provide **no additional within-group explanatory information** about why one 8-week trained rat gained $+15 \, mL/kg/min$ while another 8-week trained rat gained only $+6 \, mL/kg/min$.
4. **Variance Inflation:**  
   Because the individual transcriptomic variation does not align with individual adaptation within groups, adding these high-dimensional components merely inflates parameter estimation error on test folds.

---

## 3. Audit of Baseline Coupling Sensitivity (Task 6)

### Mathematical Coupling in Change-Score Models:
When regressing change scores ($\Delta y = y_{\text{post}} - y_{\text{baseline}}$) on baseline values ($y_{\text{baseline}}$), negative correlation naturally arises because $y_{\text{baseline}}$ appears on both sides of the equation.

### Audit Findings:
- In Model M1, baseline VO₂max had a negative coefficient ($\beta \approx -0.42$), consistent with higher baseline animals having less residual room for aerobic expansion.
- **Sensitivity Check (M1_nobaseline):**  
  Removing baseline VO₂max entirely yielded an out-of-fold $R^2$ of **$0.519 \pm 0.013$** (RMSE = $5.564 \pm 0.076$).
- **Scientific Limitation:**  
  While M1_nobaseline proves that the majority of predictive power is driven by training group and sex, baseline-adjusted change scores cannot be interpreted causally. Future studies should report both change-score models and post-intervention ANCOVA specifications.

---

## 4. Feature Selection Stability Audit (Task 7)

- **Audit of ElasticNet Stability:**  
  The reported pairwise Jaccard similarity of **$0.1772 \pm 0.0815$** was audited across 25 independent cross-validation folds.
- **Verification of Leakage Insulation:**  
  Feature selection was executed strictly inside each training fold ($N=24$). Test-fold samples were completely insulated.
- **Independent from Primary PCA Models:**  
  The feature selection analysis was correctly isolated as an exploratory stability diagnostic and was not conflated with the primary PCA-based M1–M4 models.
- **Mandatory Reporting Guardrail:**  
  A Jaccard similarity of 0.177 confirms extreme instability. No gene list from any single fold can be claimed as a validated biomarker panel for exercise adaptation in this cohort.
