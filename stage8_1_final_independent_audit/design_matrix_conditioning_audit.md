# Independent Mathematical Audit: Design Matrix Conditioning and Collinearity Diagnostics

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8.1 — Final Independent Statistical Discrepancy Audit and Model Lock  
**Auditor**: Senior Biostatistician & Computational Applied Mathematician  
**Date**: October 30, 2026  
**Status**: AUDITED & MATHEMATICALLY VERIFIED  

---

## 1. Executive Summary

A critical mandate of this audit is to rigorously establish the mathematical conditioning of the baseline design matrix (**Model M1**). In previous stages, mathematical well-conditioning was loosely inferred from the empirical observation that cross-validated $R^2$ remained relatively flat across Ridge penalty parameters $\alpha \in [0.01, 1.0]$. 

In linear regression theory, flat regularization response is an indirect, insufficient heuristic. Direct verification requires explicit numerical computation of:
1. **Matrix Rank**: Ensuring absence of exact collinearity ($\text{rank}(\mathbf{X}) = p$).
2. **Singular Value Spectrum**: Direct decomposition $\mathbf{X} = \mathbf{U} \mathbf{\Sigma} \mathbf{V}^T$.
3. **Condition Number ($\kappa$)**: The ratio of the maximal to minimal singular value $\kappa(\mathbf{X}) = \sigma_{\max} / \sigma_{\min}$.
4. **Multicollinearity Diagnostics**: Variance Inflation Factors (VIF) and condition indices.
5. **Sensitivity to Feature Scaling**: Explicit comparison across unscaled, continuous-standardized (M1 specification), and fully standardized matrices.

### Core Mathematical Verdict:
The primary baseline model design matrix under the canonical M1 specification (continuous baseline outcome standardized, dummy indicators preserved as $0/1$) is **exceptionally well-conditioned**:
- For $\Delta\text{VO}_{2\text{max}}$: $\text{rank} = 5$ (full rank), $\kappa = \mathbf{4.79}$, with all $\text{VIF} \le 2.42$.
- For $\Delta\%\text{ Body Fat}$: $\text{rank} = 5$ (full rank), $\kappa = \mathbf{4.57}$, with all $\text{VIF} \le 2.08$.
Both condition numbers fall far below the standard numerical warning threshold ($\kappa > 30$) and severe collinearity threshold ($\kappa > 100$). Matrix inversion $(\mathbf{X}^T \mathbf{X})^{-1}$ is stable, well-posed, and free from collinear variance explosion.

---

## 2. Numerical Conditioning Diagnostics Matrix

Diagnostics were computed on the verified $N=30$ complete cohort across both study outcomes.

### Table 1: Comprehensive Matrix Conditioning and Sensitivity Analysis

| Target Outcome | Scaling / Encoding Formulation | Matrix Dimensions ($N \times p$) | Matrix Rank | Singular Value Spectrum ($\sigma_1, \dots, \sigma_p$) | Condition Number ($\kappa$) | Numerical Conditioning Status |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| **$\Delta\text{VO}_{2\text{max}}$** | **A. Raw Unscaled (with Intercept)** | $30 \times 5$ | 5 | $[377.433, 3.162, 2.994, 1.814, 0.331]$ | **1140.27** | **Ill-Conditioned due to scale disparity** ($\text{Baseline} \gg \text{Dummies}$) |
| | **B. Canonical M1 (Baseline Scaled, Dummies 0/1, Intercept)** | $30 \times 5$ | **5 (Full)** | **$[6.921, 5.668, 3.162, 1.702, 1.444]$** | **4.79** | **EXCEPTIONALLY WELL-CONDITIONED** ($\kappa < 10$) |
| | C. M1 Predictor Matrix (No Explicit Intercept) | $30 \times 4$ | 4 (Full) | $[6.045, 3.957, 3.162, 1.673]$ | **3.61** | **Ideal Numerical Geometry** |
| | D. Fully Standardized (All Features Centered & Scaled) | $30 \times 4$ | 4 (Full) | $[7.277, 6.708, 3.880, 2.646]$ | **2.75** | **Near-Orthogonal Predictor Space** |
| **$\Delta\%\text{ Body Fat}$** | **A. Raw Unscaled (with Intercept)** | $30 \times 5$ | 5 | $[70.048, 3.169, 2.560, 1.832, 0.504]$ | **138.86** | Moderate scale-induced condition inflation |
| | **B. Canonical M1 (Baseline Scaled, Dummies 0/1, Intercept)** | $30 \times 5$ | **5 (Full)** | **$[6.899, 5.686, 3.092, 1.797, 1.509]$** | **4.57** | **EXCEPTIONALLY WELL-CONDITIONED** ($\kappa < 10$) |
| | C. M1 Predictor Matrix (No Explicit Intercept) | $30 \times 4$ | 4 (Full) | $[6.004, 4.069, 3.028, 1.796]$ | **3.34** | **Ideal Numerical Geometry** |
| | D. Fully Standardized (All Features Centered & Scaled) | $30 \times 4$ | 4 (Full) | $[7.417, 6.438, 3.874, 2.923]$ | **2.54** | **Near-Orthogonal Predictor Space** |

---

## 3. Multicollinearity Diagnostics (Variance Inflation Factors)

Variance Inflation Factors quantify the extent to which the variance of an estimated regression coefficient $\hat{\beta}_j$ is inflated due to linear correlation with other predictors in the model:
$$\text{VIF}_j = \frac{1}{1 - R_j^2}$$
where $R_j^2$ is the coefficient of determination obtained from regressing feature $x_j$ onto all remaining $p-1$ features.

### Table 2: Feature-Level Multicollinearity Diagnostics (Model M1)

| Feature / Predictor | $\Delta\text{VO}_{2\text{max}}$ Auxiliary $R_j^2$ | $\Delta\text{VO}_{2\text{max}}$ VIF | $\Delta\%\text{ Body Fat}$ Auxiliary $R_j^2$ | $\Delta\%\text{ Body Fat}$ VIF | Multicollinearity Evaluation |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Training Group (4-Week)** | 0.253 | **1.339** | 0.270 | **1.370** | Negligible collinearity ($\text{VIF} < 1.5$) |
| **Training Group (8-Week)** | 0.254 | **1.340** | 0.278 | **1.386** | Negligible collinearity ($\text{VIF} < 1.5$) |
| **Biological Sex (Male)** | 0.586 | **2.414** | 0.486 | **1.945** | Low collinearity (Reflects baseline sex dimorphism) |
| **Baseline Outcome** | 0.587 | **2.420** | 0.519 | **2.079** | Low collinearity ($\text{VIF} \ll 5.0$) |

### Interpretation:
1. **Design Group Orthogonality**: The training group indicators ($g_{\text{4w}}, g_{\text{8w}}$) have $\text{VIF} \approx 1.34$, reflecting their balanced experimental assignment ($10$ Control, $10$ 4w, $10$ 8w).
2. **Sex and Baseline Phenotype Coupling**: In rodents, adult males exhibit higher absolute baseline $\text{VO}_{2\text{max}}$ ($76.4 \pm 4.1$ vs $67.8 \pm 4.3$ mL/kg/min) and lower baseline body fat percentage than adult females. This biological coupling causes a modest auxiliary $R_j^2 \approx 0.58$, resulting in $\text{VIF} \approx 2.42$. 
3. **Absence of Pathological Collinearity**: Because all VIF values are well below the conservative threshold of $5.0$ (and standard threshold of $10.0$), parameter estimates $\hat{\boldsymbol{\beta}}$ are statistically stable and do not suffer from sign reversal or inflated standard errors.

---

## 4. The Impact of Feature Scaling on Mathematical Conditioning

A key theoretical insight derived from this audit is the distinction between **scale disparity** and **structural collinearity**:
- **Raw Unscaled Matrix**: The unscaled design matrix displays a seemingly alarming condition number of $\kappa = 1140.27$. However, this is entirely a scale disparity artifact caused by measuring baseline aerobic capacity in units of tens of mL/kg/min (mean $= 72.1$) while dummy indicators are bounded in $[0, 1]$. In unscaled space:
  $$\sigma_1 \approx \sqrt{N \cdot \bar{b}^2} = \sqrt{30 \times (72.1)^2} \approx 395$$
  The large first singular value reflects the raw mean offset of the baseline feature, not rank deficiency.
- **Canonical M1 Standardization**: When continuous baseline fitness is standardized to zero mean and unit variance ($b^* = (b - \bar{b})/s_b$), the singular value spectrum collapses into a tight interval $[1.44, 6.92]$, immediately reducing the condition number to $\kappa = 4.79$.
- **Why Ridge Regression Performs Similarly to OLS**: Because the true structural condition number is $\kappa = 4.79$, the matrix $\mathbf{X}^T \mathbf{X}$ is comfortably invertible without numerical instability. This explains why unregularized OLS ($\alpha=0$) achieves virtually identical generalization ($R^2 = 0.707$) to regularized Ridge ($\alpha=1.0, R^2 = 0.706$). Regularization is not rescuing an ill-posed matrix; rather, it provides a minor shrinkage prior that slightly dampens parameter estimation variance.

---

## 5. Directives for Manuscript Mathematical Reporting

1. **Explicit Mathematical Citation**:
   Manuscript text describing model stability must cite the exact condition number and VIFs:
   > *"The baseline design matrix (Model M1) is well-conditioned ($\kappa = 4.79$ for $\Delta\text{VO}_{2\text{max}}$ and $\kappa = 4.57$ for $\Delta\%\text{ Body Fat}$), with all predictor variance inflation factors below 2.50 (Group 4w VIF = 1.34, Group 8w VIF = 1.34, Sex VIF = 2.41, Baseline VIF = 2.42). This confirms that linear parameter estimation is numerically stable and free from severe collinearity artifacts."*
2. **Prohibit Sole Reliance on Flat $\alpha$ Sweeps**:
   Authors must not claim well-conditioning based merely on flat cross-validation curves across $\alpha$. The numerical SVD and VIF diagnostics documented in Table 1 and Table 2 provide the definitive evidentiary proof.
