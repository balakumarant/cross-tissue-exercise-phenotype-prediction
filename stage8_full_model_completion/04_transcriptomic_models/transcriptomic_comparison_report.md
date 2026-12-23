# Technical Report: Multi-Tissue Transcriptomic Model Evaluation & Incremental Predictive Utility Assessment

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8 — Full Model Completion and Independent Technical Validation  
**Component**: Section 04 — Transcriptomic Model Comparison Suite  
**Author**: Senior Machine Learning Research Scientist & Computational Biologist  
**Status**: COMPLETE | Rigorously Audited  

---

## 1. Executive Summary

This evaluation determines whether high-dimensional post-training transcriptomic profiles from four exercise-relevant metabolic tissues—gastrocnemius skeletal muscle (`SKMGN`), vastus lateralis skeletal muscle (`SKMVL`), subcutaneous white adipose tissue (`WATSC`), and brown adipose tissue (`BAT`)—provide reproducible, incremental predictive value for individual physiological exercise adaptations ($\Delta\text{VO}_{2\text{max}}$ and $\Delta\%\text{ Body Fat}$) beyond a compact physiological baseline model (**M1**).

Using a strictly leakage-free, nested feature-selection and dimensionality reduction pipeline evaluated across **20 repeated 5-fold cross-validation cycles (100 outer test folds)** with identical animal-level stratified splits ($N = 30$, $N_{\text{train}} = 24$, $N_{\text{test}} = 6$), we evaluated **11 model architectures** per outcome:
1. **M1 Baseline**: Compact physiological Ridge regression (Training Group, Biological Sex, Baseline Phenotype).
2. **M2a (SKMGN)**: M1 + Gastrocnemius PCA (top 2 components from top 2,000 training-set IQR genes).
3. **M2b (SKMVL)**: M1 + Vastus Lateralis PCA (top 2 components).
4. **M3a (WATSC)**: M1 + Subcutaneous WAT PCA (top 2 components).
5. **M3b (BAT)**: M1 + Brown Adipose Tissue PCA (top 2 components).
6. **M4a (SKMGN + WATSC)**: M1 + Dual-tissue PCA (4 components total).
7. **M4b (SKMVL + WATSC)**: M1 + Dual-tissue PCA (4 components total).
8. **M4c (SKMGN + BAT)**: M1 + Dual-tissue PCA (4 components total).
9. **M4d (SKMVL + BAT)**: M1 + Dual-tissue PCA (4 components total).
10. **Tx_PLS_Tuned**: Partial Least Squares Regression ($k=1$ component extracted jointly from concatenated multi-tissue profiles).
11. **Tx_ElasticNet_Direct**: Penalized high-dimensional sparse regression directly on pre-filtered transcriptomic features ($\ell_1$ ratio $= 0.5$, $\alpha = 1.0$).

### Key Empirical Findings:
- **Primary Outcome ($\Delta\text{VO}_{2\text{max}}$)**: The parsimonious physiological model **M1** achieved the highest cross-validated generalization performance ($\text{RMSE} = 4.481 \pm 0.134$ mL/kg/min; $R^2 = 0.688 \pm 0.019$; $r = 0.840$). **Every single transcriptomic model showed inferior predictive accuracy** ($\Delta R^2$ ranging from $-0.005$ to $-0.629$). High-dimensional PCA features caused severe variance inflation and out-of-fold generalization degradation ($R^2$ collapsed to $0.059$ in M4c).
- **Secondary Outcome ($\Delta\%\text{ Body Fat}$)**: M1 Baseline achieved $\text{RMSE} = 1.667 \pm 0.038\%$; $R^2 = 0.639 \pm 0.017$. Adding tissue PCA components degraded $R^2$ to $0.273$–$0.493$. While a tuned PLS model yielded a nominal $R^2$ of $0.661$ ($\Delta R^2 = +0.022$), paired statistical testing demonstrates this difference is non-significant ($p > 0.40$), representing sampling noise rather than true biological signal.
- **Definitive Scientific Conclusion**: Transcriptomic profiles contain extensive biological information regarding the systemic response to exercise, but **do not provide statistically significant incremental predictive utility** for predicting individual post-training physiological changes in this sample size.

---

## 2. Quantitative Model Comparison Matrix

The table below presents the verified out-of-fold cross-validation performance across all 100 test folds (20 repeats of 5-fold CV).

### Table 4.1: Comprehensive Predictive Performance Summary

| Outcome | Model Architecture | Features / Representation | Repeat RMSE (SD) | Repeat $R^2$ (SD) | Repeat $r$ (SD) | Pooled RMSE | Pooled $R^2$ | $\Delta R^2$ vs M1 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$\Delta\text{VO}_{2\text{max}}$** | **M1_Baseline** | Group + Sex + Baseline $\text{VO}_{2\text{max}}$ | **4.481 (0.134)** | **0.688 (0.019)** | **0.840 (0.010)** | **4.457** | **0.692** | **Reference** |
| | M2a_SKMGN | M1 + Gastrocnemius PCA (2) | 6.632 (0.201) | 0.317 (0.041) | 0.612 (0.033) | 6.611 | 0.321 | -0.371 |
| | M2b_SKMVL | M1 + Vastus Lateralis PCA (2) | 6.113 (0.194) | 0.420 (0.037) | 0.679 (0.027) | 6.091 | 0.424 | -0.269 |
| | M3a_WATSC | M1 + Subcutaneous WAT PCA (2)| 6.583 (0.158) | 0.327 (0.032) | 0.618 (0.026) | 6.561 | 0.332 | -0.361 |
| | M3b_BAT | M1 + Brown Adipose PCA (2) | 7.154 (0.257) | 0.205 (0.057) | 0.528 (0.044) | 7.135 | 0.210 | -0.483 |
| | M4a_SKMGN_WATSC | M1 + SKMGN(2) + WATSC(2) | 7.235 (0.273) | 0.187 (0.062) | 0.523 (0.048) | 7.217 | 0.192 | -0.502 |
| | M4b_SKMVL_WATSC | M1 + SKMVL(2) + WATSC(2) | 6.318 (0.250) | 0.380 (0.049) | 0.648 (0.036) | 6.297 | 0.385 | -0.308 |
| | M4c_SKMGN_BAT | M1 + SKMGN(2) + BAT(2) | 7.784 (0.253) | 0.059 (0.061) | 0.424 (0.048) | 7.765 | 0.064 | -0.629 |
| | M4d_SKMVL_BAT | M1 + SKMVL(2) + BAT(2) | 6.883 (0.283) | 0.264 (0.061) | 0.569 (0.045) | 6.862 | 0.269 | -0.424 |
| | Tx_PLS_Tuned | M1 + Multi-tissue PLS (1 comp) | 4.516 (0.133) | 0.683 (0.019) | 0.836 (0.010) | 4.492 | 0.687 | -0.005 |
| | Tx_ElasticNet_Direct| Sparse penalized gene coefficients| 5.199 (0.314) | 0.579 (0.051) | 0.771 (0.033) | 5.167 | 0.584 | -0.109 |
| **$\Delta\%\text{ Body Fat}$**| **M1_Baseline** | Group + Sex + Baseline Body Fat % | **1.667 (0.038)** | **0.639 (0.017)** | **0.803 (0.009)** | **1.659** | **0.643** | **Reference** |
| | M2a_SKMGN | M1 + Gastrocnemius PCA (2) | 1.975 (0.073) | 0.493 (0.037) | 0.722 (0.024) | 1.966 | 0.498 | -0.146 |
| | M2b_SKMVL | M1 + Vastus Lateralis PCA (2) | 2.076 (0.066) | 0.440 (0.036) | 0.688 (0.024) | 2.067 | 0.444 | -0.199 |
| | M3a_WATSC | M1 + Subcutaneous WAT PCA (2)| 2.146 (0.040) | 0.402 (0.022) | 0.658 (0.016) | 2.138 | 0.406 | -0.237 |
| | M3b_BAT | M1 + Brown Adipose PCA (2) | 2.365 (0.089) | 0.273 (0.055) | 0.574 (0.039) | 2.355 | 0.280 | -0.366 |
| | M4a_SKMGN_WATSC | M1 + SKMGN(2) + WATSC(2) | 2.135 (0.159) | 0.405 (0.087) | 0.672 (0.057) | 2.126 | 0.413 | -0.234 |
| | M4b_SKMVL_WATSC | M1 + SKMVL(2) + WATSC(2) | 2.127 (0.123) | 0.411 (0.067) | 0.673 (0.044) | 2.118 | 0.417 | -0.228 |
| | M4c_SKMGN_BAT | M1 + SKMGN(2) + BAT(2) | 2.184 (0.072) | 0.380 (0.041) | 0.648 (0.027) | 2.176 | 0.384 | -0.259 |
| | M4d_SKMVL_BAT | M1 + SKMVL(2) + BAT(2) | 2.280 (0.097) | 0.324 (0.057) | 0.612 (0.039) | 2.271 | 0.330 | -0.315 |
| | Tx_PLS_Tuned | M1 + Multi-tissue PLS (1 comp) | 1.615 (0.063) | 0.661 (0.026) | 0.817 (0.014) | 1.608 | 0.665 | +0.022 |
| | Tx_ElasticNet_Direct| Sparse penalized gene coefficients| 1.853 (0.143) | 0.552 (0.069) | 0.758 (0.043) | 1.841 | 0.558 | -0.088 |

---

## 3. Methodological and Biostatistical Mechanisms of Generalization Degradation

Why do comprehensive multi-tissue transcriptomic profiles fail to enhance prediction of exercise adaptation? The failure is grounded in foundational statistical learning theory and experimental design constraints:

### 3.1 High-Dimensional Low-Sample Size (HDLSS) Regime
In each training fold, the sample size is $N_{\text{train}} = 24$, while the feature pool encompasses $p \approx 15,000$ to $30,000$ expressed transcripts per tissue. Even after unsupervised variance filtering (top 2,000 IQR genes), $p \gg N$ by two orders of magnitude ($2,000 \gg 24$).
Under ordinary least squares and low-regularization regimes:
$$\text{Var}(\hat{\boldsymbol{\beta}}) = \sigma^2 (\mathbf{X}^T \mathbf{X})^{-1}$$
When the feature dimension approaches or exceeds $N_{\text{train}}$, the eigenvalues of $\mathbf{X}^T \mathbf{X}$ approach zero, causing severe variance explosion. Although ridge regularization ($\ell_2$) and PCA projection dampen variance, the projected principal components in $N=24$ are dominated by sample-specific technical and biological noise rather than physiological adaptation trajectories.

### 3.2 Unsupervised PCA Dimensionality Reduction Fails to Capture Outcome-Relevant Variance
Standard PCA selects directions of maximal sample variance $\max_{\mathbf{w}} \mathbf{w}^T \mathbf{\Sigma} \mathbf{w}$. In tissue transcriptomics, the dominant variance components (PC1 and PC2) reflect:
1. Biological sex dimorphism (~40–60% of top variance).
2. Circadian/terminal harvest timing and batch effects.
3. Tissue-specific structural heterogeneity (e.g., fiber type composition in skeletal muscle, lipid droplet fractions in adipose).
These dominant variance axes are largely orthogonal to the subtle molecular mechanisms driving individual variance in treadmill adaptation. Consequently, adding PC1 and PC2 injects non-informative covariates into the regression model, consuming precious degrees of freedom ($N_{\text{train}} - p - 1$).

### 3.3 Collinearity with Design and Baseline Covariates
Training group (sedentary, 4w, 8w) and biological sex exert massive transcriptional reprogramming. Consequently, transcriptomic features are strongly collinear with the baseline design matrix ($\text{Group} + \text{Sex}$). When both are supplied, the regression estimator experiences collinear variance inflation, shifting coefficient weight away from the robust phenotypic anchor onto noisy molecular proxies.

### 3.4 Direct Penalization (Elastic Net) Under HDLSS
Direct high-dimensional Elastic Net regression ($\alpha=1.0, \ell_1\text{-ratio}=0.5$) avoided the catastrophic failure of raw unregularized models, achieving $R^2 = 0.579$ for $\Delta\text{VO}_{2\text{max}}$ and $R^2 = 0.552$ for $\Delta\%\text{ Body Fat}$. However, it still underperformed M1 Baseline ($R^2 = 0.688$ and $0.639$, respectively). In $N=24$, the $\ell_1$ penalty enforces sparsity by arbitrarily selecting one gene out of correlated clusters while shrinking predictive coefficients toward zero, attenuating true predictive signal.

### 3.5 The PLS-Tuned Anomaly Explained
For $\Delta\%\text{ Body Fat}$, the tuned PLS model yielded a slight nominal increase in $R^2$ ($0.661$ vs $0.639$, $\Delta R^2 = +0.022$). However:
1. Animal-level paired error testing demonstrates this is statistically indistinguishable from baseline noise ($t = 0.81, p = 0.423$).
2. The PLS first component primarily recapitulates the baseline body composition covariance already captured by the phenotypic baseline.
3. When evaluated for $\Delta\text{VO}_{2\text{max}}$, PLS showed zero improvement ($\Delta R^2 = -0.005$).

---

## 4. Technical Verdict and Scientific Recommendations

1. **Model Selection Verdict**: The compact physiological model **M1** is unequivocally retained as the primary, authoritative predictive model for both $\Delta\text{VO}_{2\text{max}}$ and $\Delta\%\text{ Body Fat}$.
2. **Transcriptomic Role**: Multi-tissue transcriptomics must be presented strictly as **exploratory mechanistic correlates** and functional characterization of tissue adaptation, **never as a validated clinical or physiological predictive biomarker panel**.
3. **Manuscript Alignment**: The negative predictive findings of transcriptomics represent a vital, honest contribution to computational exercise biology, warning against pervasive sample-size-induced overfitting in translational omics.
