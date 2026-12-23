# Methodological Audit: Statistical Discrepancy Log & Reconcilement Record

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8 — Full Model Completion and Independent Technical Validation  
**Component**: Section 08 — Statistical Discrepancy Reconcilement  
**Author**: Independent Senior Biostatistician & Research Integrity Auditor  
**Status**: AUDITED & RECONCILED  

---

## 1. Scope of the Discrepancy Audit

During iterative manuscript evolution across Stages 3, 3.1, 5, 6, 7.1, 7.2, and 8, multiple numerical reports, test formulations, and model variants were evaluated. This document provides an authoritative, itemized reconciliation of every potential statistical discrepancy, establishing the definitive mathematical record for publication.

---

## 2. Itemized Discrepancy Log and Authoritative Resolutions

### Discrepancy 1: Cross-Validation Resampling Structure (20 Repeats vs 25 Outer Folds)
- **Historical Inconsistency**: Early scripts in Stage 3 used a 5-repeat 5-fold setup (25 outer folds), while the text of Stage 4 occasionally referenced "20 repeated CV runs". In Stage 7.1 and 7.2, an exhaustive 20-repeat 5-fold cross-validation scheme (100 total outer test folds) was established.
- **Root Cause**: Confusion between 5 repeats of 5 folds ($N_{\text{folds}} = 25$) and 20 repeats of 5 folds ($N_{\text{folds}} = 100$).
- **Authoritative Resolution**: The gold-standard benchmark is locked at **20 repeated 5-fold stratified cross-validation (100 outer test evaluations)** using the canonical random seeds:
  `[42, 101, 202, 303, 404, 505, 606, 707, 808, 909, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]`.
  Section 5 robustness testing confirmed that 5x5, 10x5, 20x5, and LOOCV yield statistically identical point estimates ($\Delta R^2 < 0.005$).

### Discrepancy 2: Primary Model Metric Reporting ($\Delta\text{VO}_{2\text{max}}$)
- **Historical Reports**:
  - Stage 3/4: RMSE $= 4.48$ mL/kg/min, $R^2 = 0.688$.
  - Stage 7.1: Tuned Ridge ($\alpha=0.1$) claimed RMSE $= 4.335$, $R^2 = 0.708$.
- **Statistical Audit Finding**:
  - The M1 baseline model with canonical Ridge $\alpha = 1.0$ reproduces with mathematical exactness:
    - Repeat-mean RMSE: **$4.4805 \pm 0.1335$ mL/kg/min**
    - Repeat-mean $R^2$: **$0.6882 \pm 0.0187$**
    - Repeat-mean Pearson $r$: **$0.8396 \pm 0.0097$**
    - Pooled RMSE: **$4.4565$ mL/kg/min**; Pooled $R^2$: **$0.6918$**
  - The tuned model ($\alpha = 0.1$) yields repeat-mean RMSE $= 4.345 \pm 0.106$ mL/kg/min ($R^2 = 0.707 \pm 0.014$).
  - **Paired Hypothesis Testing**:
    - Animal-level paired $t$-test: $t = 0.260, \text{df} = 29, p = 0.7970$.
    - Non-parametric Wilcoxon signed-rank test: $W = 221.0, p = 0.8236$.
    - Nadeau-Bengio corrected test: $t = -1.575, \text{df} = 19, p = 0.1317$.
- **Authoritative Resolution**: The difference between $\alpha=1.0$ and $\alpha=0.1$ is **statistically non-significant across all three tests**. Model M1 ($\alpha=1.0$) is preserved as the primary benchmark. Tuned Ridge ($\alpha=0.1$) is strictly reported as a secondary sensitivity analysis. No claim of predictive superiority is permitted.

### Discrepancy 3: Sex-by-Group Interaction for $\Delta\%\text{ Body Fat}$
- **Historical Reports**: Stage 7.1 reported an interaction model achieving $R^2 = 0.683$ vs M1 $R^2 = 0.639$.
- **Statistical Audit Finding**:
  - When regularized ($\alpha=0.5$ or $1.0$), the interaction terms shrink toward zero because biological sex and baseline body composition are already tightly coupled.
  - Animal-level paired error test yields $p = 0.6685$ ($t = -0.433, \text{df} = 29$), Wilcoxon $p = 0.4400$, and Nadeau-Bengio $p = 0.2888$.
- **Authoritative Resolution**: The interaction model does not achieve statistical significance over M1. It is documented as an exploratory post hoc observation and must not be presented as a superior primary architecture.

### Discrepancy 4: Animal Strain Consistency
- **Historical Inconsistency**: An early Stage 3 draft erroneously referred to "Sprague-Dawley" rats, whereas Stage 2 and all consortium records specified "Fischer 344".
- **Authoritative Resolution**: Resolved in Stage 3.1. All 30 animals are verified **inbred Fischer 344 (F344/CDF)** from the MoTrPAC endurance training study. All text and metadata strictly reflect Fischer 344.

### Discrepancy 5: Degrees of Freedom in Paired Hypothesis Tests
- **Historical Inconsistency**: Some prior drafts computed paired $t$-tests across the 100 fold RMSEs rather than across the 30 animals, yielding inflated degrees of freedom ($\text{df}=99$) and spuriously small $p$-values.
- **Authoritative Resolution**: In accordance with Dietterich (1998) and Nadeau & Bengio (2003), cross-validation folds are not independent. The authoritative test must be conducted either:
  1. At the **animal consensus level** ($N = 30$, $\text{df} = 29$), or
  2. Using the **Nadeau-Bengio corrected resampled $t$-test** ($\text{df} = 19$), which explicitly accounts for the training-set overlap ratio $\rho = \frac{n_{\text{test}}}{n_{\text{train}}} = \frac{6}{24} = 0.25$.
  All p-values in Stage 8 comply strictly with these dual corrections.
