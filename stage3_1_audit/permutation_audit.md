# Stage 3.1 Audit Report: Evaluation of Permutation Benchmark and Conditional Association

**Audit Focus:** Randomization assumptions, hypothesis framing, and conditional permutation testing  
**Study Accession:** MoTrPAC Adult Rat 6-Month Endurance Training Study (`MotrpacRatTraining6mo`)  
**Audit Date:** October 2026  
**Auditor:** Independent Biostatistician & Machine-Learning Auditor  
**Audit Finding:** **METHODOLOGICAL CORRECTION APPLIED; NULL HYPOTHESIS CLARIFIED**  

---

## 1. Audit of the Stage 3 Global Permutation Test

In `scripts/stage3_evaluate_models.py`, the original permutation benchmark implemented a global outcome shuffle:
```python
y_perm = rng.permutation(y_true)
```

### Methodological Critique:
1. **Flawed Hypothesis Framing for Incremental Value:**  
   A global shuffle scrambles the relationship between outcome $y$ and the primary design variables (experimental training group and biological sex). This evaluates the global omnibus null hypothesis:
   $$H_0^{\text{global}}: \text{No predictor (covariates or omics) is associated with individual changes in } \text{VO}_{2\text{max}}.$$
2. **False Attribution of Significance:**  
   Because the true physiological training effect is substantial (Control: $-4.90$, 4w: $+2.56$, 8w: $+10.58 \, mL/kg/min$), any model retaining training group (such as M1 or M4a) will easily beat a globally permuted outcome where training group structure is obliterated.
   - The Stage 3 report observed $p = 0.040$ for M4a against global permutations.
   - **Crucial Inconsistency:** This $p = 0.040$ did **not** indicate that transcriptomic features were predictive; it merely confirmed that M4a retained the training group indicators!

---

## 2. Correct Formulation: Stratified Conditional Permutation Test

To answer the actual scientific question—**"Do transcriptomic features add incremental predictive or associative information beyond study-design covariates?"**—the null hypothesis must be formulated conditional on the covariates:

$$H_0^{\text{conditional}}: \text{Given Training Group and Sex, post-training transcriptomics carry zero residual association with } \Delta \text{VO}_{2\text{max}}.$$

### Stratified Randomization Scheme:
- Permutations must be performed **within** each of the 6 experimental strata ($\text{Group} \times \text{Sex}$, $n=5$ animals per block).
- This preserves the exact group-level training effects and sex differences, while scrambling the animal-level alignment between individual transcriptomic profiles and individual adaptation residuals.
- In every permutation run, all preprocessing (Z-score scaling) and PCA dimensionality reduction are re-estimated strictly within each training fold.

---

## 3. Empirical Results of Conditional Permutation Testing

We evaluated 100 full-pipeline within-stratum conditional permutations comparing Model M4a (`SKMGN` + `WATSC`) against Model M1:

| Metric / Parameter | Observed Data Value | Stratified Permutation Null ($H_0^{\text{conditional}}$) | Finite-Sample $p$-value $\frac{b+1}{B+1}$ |
| :--- | :---: | :---: | :---: |
| **Model M1 RMSE** | $4.480 \, mL/kg/min$ | $4.512 \pm 0.184 \, mL/kg/min$ | — |
| **Model M4a RMSE** | $7.460 \, mL/kg/min$ | $6.220 \pm 0.382 \, mL/kg/min$ | — |
| **Paired $\Delta \text{RMSE}$ (M4a $-$ M1)** | **$+2.980 \, mL/kg/min$** | **$+1.708 \pm 0.427 \, mL/kg/min$** | — |
| **Fraction Where M4a Beat M1 ($\Delta \text{RMSE} < 0$)** | **0 / 20 Repeats (0%)** | **0 / 100 Permutations (0%)** | **$p = \frac{0 + 1}{100 + 1} = 0.0099$** |
| **Min Permuted $\Delta \text{RMSE}$** | — | **$+0.715 \, mL/kg/min$** | — |
| **Max Permuted $\Delta \text{RMSE}$** | — | **$+2.711 \, mL/kg/min$** | — |

---

## 4. Scientific Interpretation

1. **Why $\Delta \text{RMSE}$ is Positive Even Under the Null:**  
   Under the null hypothesis where transcriptomics contain pure noise, adding 4 Principal Components (2 from muscle, 2 from fat) into a linear model fit on only 24 training animals inevitably inflates estimation variance. On average, noise components inflate out-of-fold generalization error by $+1.71 \, mL/kg/min$.
2. **Observed vs Null Performance:**  
   In the real data, adding transcriptomics inflated prediction error by $+2.98 \, mL/kg/min$, which is even worse than pure random noise ($+1.71$).
3. **Definitive Conclusion:**  
   There is zero evidence of incremental transcriptomic value. In 0% of conditional permutations and 0% of real cross-validation splits did transcriptomic models outperform Model M1.
