# Stage 7.2 Independent Audit of Transcriptomic Modeling & Generalisation Failure

## 1. Audit of Data Leakage & Methodological Soundness

The transcriptomic modeling pipeline executed in Stage 7.1 was audited across code lines 284–302 and 397–440 of `scripts/stage7_1_experiment.py`.

### Integrity Verification
1. **Sample Separation**:
   - In each of the 100 outer test folds, expression matrices were indexed strictly by training animals (`tr_idx`, $N=24$) and testing animals (`te_idx`, $N=6$).
2. **Standardization & Preprocessing**:
   - `StandardScaler().fit(e_raw[tr_idx])`: Gene-level centering and scaling were fit solely on the training animals. Test fold expression values were transformed using training fold column means and standard deviations.
3. **Variance-Based Feature Filtering**:
   - Gene selection using the interquartile range (IQR) to identify the top 500 variable genes was executed strictly within `e_tr_sc`. No test fold variance information was utilized.
4. **Principal Component Analysis (PCA)**:
   - PCA (`n_components=5`) was fit strictly on the training fold: `pca.fit_transform(e_tr_sc[:, top_idx])`.
   - Test fold embeddings were computed via `pca.transform(e_te_sc[:, top_idx])`.
5. **Dimensionality Reduction via Partial Least Squares (PLS)**:
   - PLS latent component extraction was fit solely on training fold residuals: `pls.fit(X_tx_tr, tr_res)`.
   - Test fold latent scores were projected via `pls.predict(X_tx_te)`.

**Verdict**: The transcriptomic modeling pipeline passed all data leakage checks. The observed lack of out-of-fold improvement is a genuine mathematical property of the models and data, not an artifact of coding defects or leakage.

---

## 2. Empirical Performance of Transcriptomic Feature Layers

| Model ID | Molecular Feature Strategy | Tissue Source | Out-of-Fold RMSE (mL/kg/min) | Out-of-Fold $R^2$ | $\Delta R^2$ vs M1 Baseline |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **M1_Baseline** | Prespecified Phenotypic Design Terms | None (Clinical) | $4.480 \pm 0.130$ | $0.688 \pm 0.018$ | Baseline ($0.000$) |
| **Tx_M2a_SKMGN_PCA1** | M1 + Gastrocnemius (PC1) | SKMGN | $6.058 \pm 0.174$ | $0.430 \pm 0.033$ | **$-0.258$** |
| **Tx_M2a_SKMGN_PCA2** | M1 + Gastrocnemius (PC1–PC2) | SKMGN | $6.632 \pm 0.196$ | $0.317 \pm 0.041$ | **$-0.371$** |
| **Tx_M2a_SKMGN_PCA3** | M1 + Gastrocnemius (PC1–PC3) | SKMGN | $6.816 \pm 0.217$ | $0.279 \pm 0.046$ | **$-0.409$** |
| **Tx_M2b_SKMVL_PCA2** | M1 + Vastus Lateralis (PC1–PC2) | SKMVL | $6.113 \pm 0.189$ | $0.420 \pm 0.036$ | **$-0.268$** |
| **Tx_M3a_WATSC_PCA2** | M1 + Subcutaneous White Adipose (PC1–PC2) | WATSC | $6.583 \pm 0.154$ | $0.327 \pm 0.032$ | **$-0.361$** |
| **Tx_M3b_BAT_PCA2** | M1 + Brown Adipose (PC1–PC2) | BAT | $7.154 \pm 0.250$ | $0.205 \pm 0.056$ | **$-0.483$** |
| **Tx_M4a_SKMGN_WATSC_PCA2ea**| M1 + Muscle + Adipose (4 PCs total) | SKMGN + WATSC | $7.235 \pm 0.266$ | $0.187 \pm 0.060$ | **$-0.501$** |
| **Tx_M4a_ElasticNet_Direct** | M1 + High-Dimensional Genes | Multi-Tissue | $6.398 \pm 0.451$ | $0.362 \pm 0.090$ | **$-0.326$** |
| **Tx_M4a_PLS_Tuned** | M1 + Latent Component on Residuals | Multi-Tissue | $4.480 \pm 0.179$ | $0.688 \pm 0.025$ | **$\pm 0.000$** |

### Key Audit Finding
1. In every direct comparison, incorporating unsupervised transcriptomic principal components substantially **worsens out-of-fold generalization**.
2. Adding just 1 principal component from skeletal muscle drops $R^2$ from $0.688$ to $0.430$ (a $37\%$ relative loss in predictive power); adding 4 multi-tissue components causes $R^2$ to collapse to $0.187$ (a $73\%$ loss).
3. The only transcriptomic architecture that avoided catastrophic degradation was Partial Least Squares (`Tx_M4a_PLS_Tuned`), which yielded $R^2 = 0.688 \pm 0.025$. However, inspection of the PLS regression weights reveals that the inner cross-validation loop shrank the transcriptomic latent component weight to zero, meaning that the model succeeded solely by reverting to M1.

---

## 3. Mathematical Mechanism: Why Transcriptomics Fails to Generalize in $N=30$

The failure of transcriptomic feature additions to improve out-of-sample prediction is explained by fundamental statistical learning theory:

### The Bias-Variance Decomposition
The expected out-of-sample test error decomposes into:
$$\mathbb{E}\left[ (y - \hat{f}(x))^2 \right] = \text{Bias}^2(\hat{f}(x)) + \text{Var}(\hat{f}(x)) + \sigma^2$$

1. **Low Bias of Phenotypic Model (M1)**:
   The simple phenotypic model (Training Group, Sex, and Baseline $\text{VO}_{2\text{max}}$) already captures the primary physiological drivers of exercise adaptation ($R^2 \approx 0.69$, Pearson $r = 0.84$). The residual unexplained variance is small ($\approx 31\%$).
2. **Variance Inflation in High Dimensions ($p \gg N$)**:
   Across the 4 tissues, there are over $60,000$ measured transcripts. When $p \gg N$, estimated coefficients have high sampling variance:
   $$\text{Var}(\hat{\boldsymbol{\beta}}) \propto \sigma^2 (X^T X)^{-1}$$
   Even when compressed via PCA to $k = 2$ or $k = 4$ components, unsupervised PCs maximize *molecular variance across samples*, which is dominated by technical batch effects, cell-type composition differences, and general transcriptional activity—not by the specific genes governing individual exercise adaptation.
3. **Net Penalty**:
   The slight potential reduction in bias achieved by adding molecular features is drastically overwhelmed by the enormous increase in estimator variance $\text{Var}(\hat{f}(x))$, resulting in a sharp net increase in out-of-sample prediction error.

---

## 4. Scientific Interpretation: Biological Relevance vs. Prognostic Utility

### Mandatory Nuance
The auditor must explicitly distinguish between **biological relevance** and **prognostic utility**:

1. **Transcriptomics IS Biologically Relevant**:
   - Consortial MoTrPAC publications have extensively demonstrated that endurance training induces thousands of statistically significant transcriptomic alterations across skeletal muscle, adipose tissue, heart, and liver.
   - The failure of transcriptomics in this specific predictive task does **NOT** imply that skeletal muscle and adipose tissues are unresponsive to exercise or that their molecular pathways are irrelevant to adaptation.
2. **Prognostic Utility is Limited by Study Timing & Sample Size**:
   - **Terminal Collection**: Tissues were harvested at sacrifice after 4 or 8 weeks of training. Because no pre-training biopsies exist, post-training transcriptomics captures an end-state physiological readout rather than a prospective baseline biomarker of trainability.
   - **Sample Constraints**: In a cohort of $N = 30$, statistical power to detect subtle incremental associations above strong clinical variables (such as 8 weeks of treadmill running and baseline aerobic capacity) is virtually zero.
   - **Conclusion**: Transcriptomics provides mechanistic insights into exercise biology, but lacks incremental prognostic utility for individual response prediction in small cohorts.
