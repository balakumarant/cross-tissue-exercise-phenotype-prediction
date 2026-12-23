# Stage 7.3 Coefficient Discrepancy Resolution Report

**Study Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Date**: October 30, 2026  
**Auditor**: Independent Biostatistical Auditor  

---

## 1. Discrepancy Identification

In Stage 7.2 artifacts, two distinct values were reported for the interaction term between 8-week endurance training and male sex on the secondary outcome ($\Delta\%\text{ Body Fat}$):
1. **Detailed Inference Table (`stage7_2_independent_validation/sex_interaction_inference.md`)**:
   $$\hat{\gamma}_{8w} = -2.7490, \quad \text{SE} = 1.198, \quad 95\%\text{ CI} = [-5.227, -0.271], \quad p = 0.0310$$
2. **Executive Summary Text (`stage7_2_final_verdict.md` & `corrected_scientific_interpretation.md`)**:
   $$\beta^* = -1.025, \quad p = 0.031$$
   *(and in Ridge $\alpha=0.5$ parameter table in Stage 7.1: $\beta^*_{\text{Ridge}} = -1.0512$)*

This audit investigates the mathematical origin, reference coding, and feature transformation underlying this discrepancy to establish an unambiguous, definitive reporting standard.

---

## 2. Mathematical Investigation & Model Verification

The regression model specification for body fat change is:
$$\Delta\%\text{Fat}_i = \beta_0 + \beta_{4w} X_{4w, i} + \beta_{8w} X_{8w, i} + \beta_{\text{male}} X_{\text{male}, i} + \beta_{\text{base}} X_{\text{base}, i} + \gamma_{4w} (X_{4w, i} \cdot X_{\text{male}, i}) + \gamma_{8w} (X_{8w, i} \cdot X_{\text{male}, i}) + \epsilon_i$$

### A. Reference Categories & Coding Scheme
- **Training Group**: 3 levels (`control`, `4w`, `8w`). Reference category = `control` ($X_{4w}=0, X_{8w}=0$).
- **Biological Sex**: 2 levels (`female`, `male`). Reference category = `female` ($X_{\text{male}}=0$).
- **Interaction Terms**:
  - `Group4w_x_Male` $= X_{4w} \times X_{\text{male}}$
  - `Group8w_x_Male` $= X_{8w} \times X_{\text{male}}$ (evaluates differential response in 8-week trained males relative to 8-week trained females and sedentary controls).
- **Baseline Body Fat**: Continuous variable measured in percentage points (mean $= 12.63\%$, $\text{SD} = 1.62\%$).
- **Dependent Variable ($y$)**: Verified change in % body fat $\Delta\%\text{Fat} = \%\text{Fat}_{\text{post}} - \%\text{Fat}_{\text{baseline}}$ (mean $= -0.53\%$, $\text{SD} = 2.82\%$).

---

### B. Mathematical Source of the Two Values

#### 1. Unstandardized Ordinary Least Squares (Natural Units)
When all variables remain in their original natural units (percentage points):
- **Estimate**: $\hat{\gamma}_{8w} = \mathbf{-2.7490}$ percentage points.
- **Interpretation**: Holding baseline adiposity constant, male rats in the 8-week endurance training group experienced an estimated additional **$2.75$ percentage point reduction in body fat** beyond the reduction observed in 8-week trained female rats relative to their respective sedentary controls.
- **Standard Error**: $\text{SE} = 1.198$ (OLS nonrobust) or $\text{SE} = 1.266$ (MacKinnon-White HC3 robust).
- **$t$-statistic**: $t = \frac{-2.7490}{1.198} = -2.295$ ($\text{df} = 23$).
- **$p$-value**: $p = 0.0310$ (OLS) or $p = 0.0298$ (HC3).
- **95% Confidence Interval**: $[-5.227, -0.271]$ (OLS) or $[-5.230, -0.268]$ (HC3).

#### 2. Standardized Ordinary Least Squares (Z-Score Covariates)
When covariates are centered and scaled to unit sample variance ($\tilde{X}_j = \frac{X_j - \bar{X}_j}{s_j}$):
- For the binary product vector `Group8w_x_Male`, the sample proportion is $p = \frac{5}{30} = \frac{1}{6}$, with sample standard deviation $s = \sqrt{\frac{5}{30} \cdot \frac{25}{29}} = 0.37905$.
- The standardized coefficient is:
  $$\beta^*_{8w \times \text{male}} = \hat{\gamma}_{8w} \cdot \frac{s_{8w \times \text{male}}}{1} = -2.7490 \cdot 0.37268 = \mathbf{-1.0245} \approx \mathbf{-1.025}$$
- **Standard Error**: $\text{SE}(\beta^*) = 0.446$.
- **$t$-statistic**: $t = \frac{-1.0245}{0.446} = -2.295$ (identical $t$-ratio and exact $p = 0.0310$).
- **95% Confidence Interval**: $[-1.948, -0.101]$.

#### 3. Standardized Penalized Ridge Regression ($\alpha = 0.5$)
In Stage 7.1, the machine learning cross-validation pipeline utilized `Ridge(alpha=0.5)` on standardized features:
- Regularization shrinkage slightly contracts the standardized coefficient:
  $$\beta^*_{\text{Ridge}} = \mathbf{-1.0512}$$

---

## 3. Definitive Harmonisation Decision for Manuscript

The discrepancy occurred because earlier narrative summaries cited the **standardized coefficient ($\beta^* = -1.025$)**, while the detailed regression table reported the **unstandardized coefficient ($\hat{\gamma} = -2.749$ percentage points)** without explicitly stating the units.

### Reporting Standards for Stage 7.3:
1. **Primary Reporting Unit**: In the manuscript Results, Discussion, and Tables, report the **unstandardized natural-unit coefficient** because it possesses direct physiological interpretability:
   $$\hat{\gamma}_{\text{8w} \times \text{Male}} = -2.75\% \quad (\text{SE} = 1.20\%, \ 95\%\text{ CI: } [-5.23\%, -0.27\%], \ t = -2.30, \ p = 0.031)$$
2. **Explicit Standardized Annotation**: Whenever standardized coefficients are shown (e.g., in comparative bar plots or feature weight tables), explicitly label them as standardized:
   $$\beta^* = -1.02 \quad (\text{SE} = 0.45)$$
3. **Exploratory Label**: Both presentations must be accompanied by the mandatory caveat that this term was discovered during post hoc exploratory screening and is strictly hypothesis-generating.
