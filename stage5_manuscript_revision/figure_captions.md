# Manuscript Figure Captions (Revised)

### Figure 1: Comprehensive Study Design, Cohort Inclusion, and Nested Cross-Validation Workflow
**(A)** Overview of the MoTrPAC 6-month adult Fischer 344 rat endurance-training study architecture, showing the initial cohort ($N = 147$), the multi-tissue RNA-sequencing subcohort ($N = 50$, 25 females and 25 males), the exclusion of intermediate early-sacrifice groups (1-week and 2-week, $N = 20$ total) lacking post-training physiological testing, and the final validated physiological outcome cohort ($N = 30$, 10 Sedentary Control, 10 4-Week Trained, 10 8-Week Trained; 15 females, 15 males).  
**(B)** Sampling chronology illustrating progressive treadmill exercise training (5 days/week, 8.0–17.5° incline, up to 70% $\text{VO}_{2\text{max}}$) alongside pre-intervention baseline physiological testing (indirect calorimetry for $\text{VO}_{2\text{max}}$, QMR for body composition) and post-training terminal sacrifice (approximately 48 hours post-last bout to avoid acute exercise transcriptomic transients). Four target tissues (`SKMGN`, `SKMVL`, `WATSC`, `BAT`) were collected concurrently at termination.  
**(C)** Strict leakage-free $5 \times 5$-fold nested cross-validation architecture. In each fold, gene variance filtering, log-transformation, and principal component analysis (PCA) dimensionality reduction were fit strictly on the 24 training animals and projected onto the 6 held-out test animals.

---

### Figure 2: Quality Control, Normalization, and Library Sequencing Depth Across Primary Tissues
**(A)** Number of robustly expressed, filtered genes retained for downstream analysis across the four target tissues (`SKMGN`: 14,888 genes; `SKMVL`: 14,792 genes; `WATSC`: 15,640 genes; `BAT`: 15,924 genes; minimum threshold $\ge 1.0$ CPM in $\ge 10$ samples).  
**(B)** Sequencing read depth and library size distributions (mean $\pm$ standard error) across tissues, demonstrating high depth ($37.8 \pm 0.8$ million reads for `SKMGN`, $37.4 \pm 0.8$ million reads for `SKMVL`, $35.4 \pm 0.7$ million reads for `WATSC`, and $34.5 \pm 0.8$ million reads for `BAT`).  
**(C)** Tissue-specific expression clustering and multi-tissue completeness matrix confirming 100% paired sample availability ($50/50$ animals in the sequencing cohort; $30/30$ animals in the outcome modeling cohort).

---

### Figure 3: Physiological and Body Composition Adaptations Across Training Intervention Durations
**(A)** Individual participant trajectories and group distributions for continuous change in maximal oxygen uptake ($\Delta\text{VO}_{2\text{max}}$, in $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$) across Sedentary Control ($-4.90 \pm 7.14$), 4-Week Trained ($+2.56 \pm 2.15$), and 8-Week Trained ($+10.58 \pm 5.11$) groups ($p < 0.001$, one-way ANOVA; $p = 0.0003$ between Control and 8-Week). Individual points represent individual rats, color-coded by sex (circles: female; diamonds: male). Boxplots show the median, first, and third quartiles; whiskers indicate $1.5 \times \text{IQR}$.  
**(B)** Parallel trajectories for continuous change in percentage body fat ($\Delta\%\text{ body fat}$) across Sedentary Control ($+1.89 \pm 1.62\%$), 4-Week Trained ($-0.96 \pm 1.73\%$), and 8-Week Trained ($-2.51 \pm 3.00\%$) groups ($p = 0.0014$, one-way ANOVA), demonstrating robust, dose-dependent metabolic and body composition remodeling.

---

### Figure 4: Out-of-Fold Generalization Performance and Error Inflation for $\Delta\text{VO}_{2\text{max}}$
**(A)** Pooled out-of-fold Root Mean Squared Error ($\text{RMSE}_{\text{pool}}$, in $\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$) across all evaluated model tiers: Null baseline ($8.122 \pm 0.059$), Phenotypic Covariates M1 ($4.480 \pm 0.130$), M1 without baseline $\text{VO}_{2\text{max}}$ ($5.564 \pm 0.076$), single-tissue transcriptomics (M2a `SKMGN`: $6.903$; M2b `SKMVL`: $6.125$; M3a `WATSC`: $6.629$; M3b `BAT`: $7.980$), and multi-tissue combinations (M4a `SKMGN`+`WATSC`: $7.460$; M4c `SKMGN`+`BAT`: $8.534$). Horizontal dashed line denotes the optimal performance of the phenotypic covariate baseline (M1). Error bars depict the standard error across 5 cross-validation repetitions.  
**(B)** Resampled difference in RMSE ($\Delta\text{RMSE} = \text{RMSE}_{\text{candidate}} - \text{RMSE}_{\text{M1}}$). Every single-tissue and paired-tissue model incurs statistically significant error inflation ($\Delta\text{RMSE} > 0$, $p < 0.05$ via the Nadeau-Bengio corrected resampled $t$-test), demonstrating that post-training transcriptomics degrades generalization.

---

### Figure 5: Out-of-Fold Generalization Performance and Error Inflation for $\Delta\%\text{ Body Fat}$
**(A)** Pooled out-of-fold Root Mean Squared Error ($\text{RMSE}_{\text{pool}}$, in percentage points) across model tiers for secondary adiposity adaptation: Null baseline ($2.802 \pm 0.038$), Phenotypic Covariates M1 ($1.667 \pm 0.037$), single-tissue models (M2a: $1.972 \pm 0.060$; M2b: $2.103 \pm 0.039$; M3a: $2.123 \pm 0.051$; M3b: $2.744 \pm 0.125$), and paired multi-tissue models (M4a: $2.064 \pm 0.086$; M4b: $2.089 \pm 0.059$).  
**(B)** Resampled difference in RMSE ($\Delta\text{RMSE}$) relative to M1. Addition of terminal skeletal muscle or adipose transcriptomics inflates prediction error across all candidate models ($\Delta\text{RMSE} = +0.305\%$ to $+1.078\%$). Under the conservative Nadeau-Bengio corrected resampled $t$-test, statistically significant error inflation is established for M2b ($p = 0.0080$), M3a ($p = 0.0049$), and M4b ($p = 0.0382$), with strong non-significant error inflation trends observed for M4a ($t_{\text{NB}} = 1.702, p = 0.0919$), M3b ($p = 0.0644$), and M2a ($p = 0.1814$).

---

### Figure 6: High-Dimensional Feature Selection Instability Across Cross-Validation Folds
**(A)** Distribution of pairwise Jaccard similarity coefficients between gene sets selected by high-dimensional ElasticNet regression across the 25 outer cross-validation folds ($P = 2,000$ candidate genes across `SKMGN` and `WATSC`). The observed mean Jaccard coefficient ($0.1772 \pm 0.0815$, indicated by vertical dashed line; stability index: $0.1420$) reflects profound stochastic instability and absence of a stable biomarker signature.  
**(B)** Ranked gene selection recurrence frequency across folds. Only 3 genes were selected in $>50\%$ of folds, with 0 genes selected in 100% of folds, and 82.4% of selected genes appearing in fewer than 20% of folds.

---

### Figure 7: Stratified Conditional Permutation Null Distribution and Structural Variance Inflation
Distribution of out-of-fold $\text{RMSE}_{\text{pool}}$ across $B = 100$ stratified conditional permutations of transcriptomic principal components within (training group $\times$ sex) strata for the paired-tissue model (M4a). Red vertical solid line indicates the empirical unpermuted M4a model performance ($\text{RMSE} = 7.460 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$). Green vertical dashed line indicates the phenotypic baseline M1 performance ($\text{RMSE} = 4.480 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$). Permuted null distribution exhibits a mean $\text{RMSE}$ of $6.188 \pm 0.427 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, demonstrating that adding 4 uninformative transcriptomic dimensions mechanically inflates out-of-fold error by $+1.708 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ purely through estimation variance. Empirical M4a was outperformed by M1 in 100/100 permutations ($p = 0.0099$).
