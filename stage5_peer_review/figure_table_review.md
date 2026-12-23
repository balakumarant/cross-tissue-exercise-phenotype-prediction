# Figure and Table Quality Audit Report

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Auditor:** Scientific Illustrator & Journal Statistical Reviewer  
**Date:** October 2026  
**Directory:** `stage5_peer_review/`

---

## 1. Executive Summary

This report evaluates all seven publication figures (rendered at 300 DPI in `stage4_manuscript/figures/`) and seven manuscript tables (provided in Markdown and CSV formats in `stage4_manuscript/tables/`) against standard guidelines for top-tier biomedical and computational biology journals (*Nature*, *Cell Press*, *Bioinformatics*, *Scientific Data*).

The visual presentation, color palettes, resolution, and information density of the artifacts are outstanding. Figures are self-explanatory, include individual data points, and clearly demarcate error structures. Tables provide comprehensive coverage of experimental cohorts, physiological changes, model specifications, out-of-fold generalization metrics, and resampling statistics.

Two minor-to-major visual/tabular corrections were identified during audit:
1. **Figure 5 Caption Statistical Annotation (Major):** The caption states that all models for $\Delta\%\text{ body fat}$ achieved $p < 0.05$ under the Nadeau-Bengio correction. The caption must be adjusted to state that M2b, M3a, and M4b achieved $p < 0.05$, whereas M4a showed a trend toward error inflation ($p = 0.0919$).
2. **Font Encoding Warnings during Rendering (Minor):** Terminal logs during figure generation recorded `UserWarning: Glyph missing from font(s) Arial` for subscript two ($\text{VO}_2$) and superscript minus signs ($\text{min}^{-1}$) in matplotlib. While the PNGs rendered legibly with standard system fallbacks, standard LaTeX formatting (`$VO_{2max}$`) should be confirmed for seamless vector reproduction.

---

## 2. In-Depth Figure Audit

### Figure 1: Comprehensive Study Design, Cohort Inclusion, and Nested Cross-Validation Workflow
- **File:** [`stage4_manuscript/figures/fig1_study_workflow.png`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage4_manuscript/figures/fig1_study_workflow.png)
- **Resolution:** $3600 \times 3000$ px at 300 DPI.
- **Scientific Accuracy:** Excellent. Panel A depicts the consortium filtering workflow from the initial $N = 147$ registry to the $N = 50$ RNA-sequencing subcohort and the final $N = 30$ outcome-complete modeling cohort, clearly articulating the exclusion of the $N = 20$ early-sacrifice kinetic animals (1w, 2w). Panel B lays out the timeline of treadmill training, indirect calorimetry, and terminal tissue collection (~48h post-bout). Panel C details the $5 \times 5$-fold nested cross-validation architecture.
- **Statistical Annotation:** Explicitly states $N_{\text{train}} = 24$ ($80\%$) and $N_{\text{test}} = 6$ ($20\%$) per fold.
- **Readability & Aesthetics:** High-contrast flowchart layout with color-coded cohort boxes.
- **Verdict: PASS (No revisions needed).**

### Figure 2: Quality Control, Normalization, and Library Sequencing Depth Across Primary Tissues
- **File:** [`stage4_manuscript/figures/fig2_tissue_sampling.png`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage4_manuscript/figures/fig2_tissue_sampling.png)
- **Resolution:** $4200 \times 1500$ px at 300 DPI.
- **Scientific Accuracy:** Excellent. Panel A displays the retained filtered gene counts across tissues (`SKMGN`: 14,888; `SKMVL`: 14,792; `WATSC`: 15,640; `BAT`: 15,924). Panel B reports mean sequencing depths ($34.5$–$37.8$ million reads per library). Panel C confirms 100% paired sample availability across all four depots for $N = 50$ sequenced and $N = 30$ analyzed animals.
- **Statistical Annotation:** Barplots include standard error bars; thresholds ($\ge 1.0$ CPM in $\ge 10$ samples) are documented.
- **Readability:** Clean typography and distinct tissue color gradients.
- **Verdict: PASS (No revisions needed).**

### Figure 3: Physiological and Body Composition Adaptations Across Training Durations
- **File:** [`stage4_manuscript/figures/fig3_physiological_adaptations.png`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage4_manuscript/figures/fig3_physiological_adaptations.png)
- **Resolution:** $3600 \times 1800$ px at 300 DPI.
- **Scientific Accuracy:** Excellent. Panel A illustrates continuous $\Delta\text{VO}_{2\text{max}}$ trajectories (Control: $-4.90 \pm 7.14$; 4-Week: $+2.56 \pm 2.15$; 8-Week: $+10.58 \pm 5.11 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$). Panel B depicts $\Delta\%\text{ body fat}$ changes (Control: $+1.89 \pm 1.62\%$; 4-Week: $-0.96 \pm 1.73\%$; 8-Week: $-2.51 \pm 3.00\%$).
- **Statistical Annotation:** Superimposes individual jittered points (circles for females, diamonds for males) over boxplots and interquartile ranges. One-way ANOVA $p$-values are annotated on plots.
- **Readability:** Clear visualization of dose-dependent adaptations and sexual dimorphism.
- **Verdict: PASS (No revisions needed).**

### Figure 4: Out-of-Fold Generalization Performance and Error Inflation for $\Delta\text{VO}_{2\text{max}}$
- **File:** [`stage4_manuscript/figures/fig4_vo2max_model_comparison.png`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage4_manuscript/figures/fig4_vo2max_model_comparison.png)
- **Resolution:** $4200 \times 2100$ px at 300 DPI.
- **Scientific Accuracy:** High. Panel A compares pooled out-of-fold RMSE across all 11 model tiers against the horizontal reference line of the phenotypic baseline (M1: $4.480$). Panel B plots paired resampled error differences ($\Delta\text{RMSE} = \text{RMSE}_{\text{candidate}} - \text{RMSE}_{\text{M1}}$), showing that every candidate model inflates error.
- **Statistical Annotation:** Asterisks indicate Nadeau-Bengio corrected significance ($p < 0.05$ and $p < 0.01$). Error bars denote standard errors across repetitions.
- **Verdict: PASS (No revisions needed).**

### Figure 5: Out-of-Fold Generalization Performance and Error Inflation for $\Delta\%\text{ Body Fat}$
- **File:** [`stage4_manuscript/figures/fig5_bodyfat_model_comparison.png`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage4_manuscript/figures/fig5_bodyfat_model_comparison.png)
- **Resolution:** $4200 \times 2100$ px at 300 DPI.
- **Scientific Accuracy:** High. Confirms consistent pattern of transcriptomic error inflation for adiposity.
- **Statistical Annotation / Caption Issue (Major):** The figure caption currently claims all candidate models achieve $p < 0.05$ under the Nadeau-Bengio correction. Under the verified test, M2b ($p = 0.0080$), M3a ($p = 0.0049$), and M4b ($p = 0.0382$) reach $p < 0.05$, whereas M4a ($p = 0.0919$) and M2a ($p = 0.1814$) show non-significant trends. The caption must be amended to reflect this distinction.
- **Verdict: MINOR REVISION REQUIRED (Update caption text).**

### Figure 6: High-Dimensional Feature Selection Instability Across Cross-Validation Folds
- **File:** [`stage4_manuscript/figures/fig6_feature_selection_stability.png`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage4_manuscript/figures/fig6_feature_selection_stability.png)
- **Resolution:** $3900 \times 1800$ px at 300 DPI.
- **Scientific Accuracy:** Excellent. Panel A presents the histogram of pairwise Jaccard similarities across the 300 fold pairs (mean $0.1772 \pm 0.0815$, median $0.1667$). Panel B plots the ranked recurrence curve for selected genes, visually demonstrating that zero genes were selected in 100% of folds.
- **Statistical Annotation:** Annotates mean and median Jaccard values directly on the plot.
- **Verdict: PASS (No revisions needed).**

### Figure 7: Stratified Conditional Permutation Null Distribution and Structural Variance Inflation
- **File:** [`stage4_manuscript/figures/fig7_conditional_permutation.png`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage4_manuscript/figures/fig7_conditional_permutation.png)
- **Resolution:** $3300 \times 1800$ px at 300 DPI.
- **Scientific Accuracy:** Outstanding. Plots the null distribution of M4a out-of-fold RMSE across $B = 100$ stratified permutations (mean $6.188 \pm 0.427$) against the unpermuted M4a model ($7.460$) and phenotypic baseline M1 ($4.480$). Directly illustrates the $+1.708 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ mechanical variance penalty.
- **Statistical Annotation:** Empirically marks the $p = 0.0099$ threshold ($0/100$ permutations lower than M1).
- **Verdict: PASS (No revisions needed).**

---

## 3. In-Depth Table Audit

| Table | Content & Scope | Verification Status | Notes |
|---|---|---|---|
| **Table 1** | Baseline physiological traits and multi-tissue RNA-seq completeness across intervention cohorts ($N = 30$). | **VERIFIED** | Baseline weight ($247.6 \pm 76.7 \, \text{g}$) and baseline $\text{VO}_{2\text{max}}$ ($68.54 \pm 7.16$) are 100% accurate against raw files. Prose in Section 3.1 must be updated to match Table 1. |
| **Table 2** | Physiological and body composition adaptations by training group ($\Delta\text{VO}_{2\text{max}}$, $\Delta\%\text{ body fat}$, $\Delta\%\text{ lean mass}$). | **VERIFIED** | Includes means $\pm$ SD and medians [IQR]. Tukey HSD and ANOVA values match raw calculations. |
| **Table 3** | Specifications of hierarchical model tiers (M0 through M4), feature dimensions, within-fold PCA, and regularization strategies. | **VERIFIED** | Transparently delineates feature numbers and leakage-free within-fold transformations. |
| **Table 4** | Primary outcome ($\Delta\text{VO}_{2\text{max}}$) generalization metrics across 11 model tiers. | **VERIFIED** | Reports both pooled out-of-fold metrics ($\text{RMSE}_{\text{pool}}, R^2_{\text{pool}}$) and fold-averaged metrics. M1 superiority ($4.480 \pm 0.130, R^2 = 0.688$) verified. |
| **Table 5** | Secondary outcome ($\Delta\%\text{ body fat}$) generalization metrics. | **VERIFIED** | M1 superiority ($1.667 \pm 0.037, R^2 = 0.639$) verified against raw predictions. |
| **Table 6** | Corrected resampled hypothesis tests (Nadeau-Bengio) and Wilcoxon tests for $\Delta\text{VO}_{2\text{max}}$. | **VERIFIED** | All candidate models exhibit statistically significant error inflation ($\Delta\text{RMSE} > 0, p < 0.05$). Values match `paired_difference_audit.csv`. |
| **Table 7** | Feature selection stability metrics for ElasticNet ($P = 2,000$ genes across 25 folds). | **VERIFIED** | Mean Jaccard ($0.1772$), Davis stability index ($0.1420$), and zero 100% recurrent genes verified against `feature_stability.csv`. |

---

## 4. Remediation Checklist for Tables and Figures

1. **Figure 5 Caption:** Update text to accurately reflect that M2b, M3a, and M4b achieve $p < 0.05$ under the Nadeau-Bengio test, while M4a ($p = 0.0919$) and M2a ($p = 0.1814$) exhibit non-significant error inflation trends.
2. **Text-Table Synchronization:** Harmonize Section 3.1 prose with Table 1 values.
