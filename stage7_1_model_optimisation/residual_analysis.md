# Stage 7.1 Residual Diagnostics & Error Structure Analysis

## 1. Overview & Statistical Methodology
Model residual diagnostics were conducted out-of-fold across 20 repeated 5-fold cross-validation runs ($N = 30$, 100 test fold evaluations per animal) to evaluate whether model assumptions (normality, homoscedasticity, linearity, calibration) are satisfied and whether model optimization introduced systematic bias.

Evaluated models:
1. **M1 Baseline (Ridge $\alpha = 1.0$)**: Prespecified design terms (Training Group, Sex, Baseline Physiological State).
2. **Optimized Ridge ($\alpha = 0.1$)**: Inner-CV tuned regularization.
3. **M1 OLS**: Unpenalized ordinary least squares.
4. **FE5 (Group $\times$ Sex Interaction)**: Addition of phenotypic interaction terms.
5. **Tx_M4a_PLS_Tuned**: Multi-tissue transcriptomics compressed via Partial Least Squares.

---

## 2. Quantitative Residual Summary

### Primary Outcome: $\Delta\text{VO}_{2\text{max}}$ (mL/kg/min)
| Model Specification | Mean OOF Residual | Residual SD | Shapiro-Wilk $W$ ($p$-value) | Heteroscedasticity $r$ ($p$-value) | Calibration Slope | Calibration Intercept | Outliers ($> 2\sigma$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **M1 Baseline (Ridge $\alpha=1.0$)** | $+0.044$ | $4.532$ | $W = 0.963$ ($p = 0.353$) | $r = 0.010$ ($p = 0.958$) | $1.187$ | $-0.462$ | 1 (BID 90266) |
| **Optimized Ridge ($\alpha=0.1$)** | $+0.087$ | $4.354$ | $W = 0.954$ ($p = 0.207$) | $r = -0.199$ ($p = 0.291$) | $0.970$ | $+0.167$ | 1 (BID 90266) |
| **M1 OLS (Unpenalized)** | $+0.095$ | $4.308$ | $W = 0.964$ ($p = 0.368$) | $r = -0.204$ ($p = 0.279$) | $0.935$ | $+0.268$ | 1 (BID 90266) |
| **FE5 (M1 + Group $\times$ Sex)** | $+0.048$ | $4.532$ | $W = 0.941$ ($p = 0.108$) | $r = 0.038$ ($p = 0.842$) | $1.155$ | $-0.370$ | 1 (BID 90266) |
| **Tx_M4a_PLS_Tuned** | $+0.257$ | $4.473$ | $W = 0.953$ ($p = 0.202$) | $r = -0.010$ ($p = 0.959$) | $1.114$ | $-0.028$ | 0 |

### Secondary Outcome: $\Delta\%\text{ Body Fat}$ (%)
| Model Specification | Mean OOF Residual | Residual SD | Shapiro-Wilk $W$ ($p$-value) | Heteroscedasticity $r$ ($p$-value) | Calibration Slope | Calibration Intercept | Outliers ($> 2\sigma$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **M1 Baseline (Ridge $\alpha=1.0$)** | $+0.008$ | $1.687$ | $W = 0.980$ ($p = 0.763$) | $r = 0.078$ ($p = 0.682$) | $1.112$ | $+0.067$ | 2 (90222, 90289) |
| **Optimized Ridge ($\alpha=0.5$)** | $+0.023$ | $1.672$ | $W = 0.949$ ($p = 0.160$) | $r = -0.023$ ($p = 0.903$) | $0.966$ | $+0.004$ | 2 (90222, 90289) |
| **M1 OLS (Unpenalized)** | $+0.027$ | $1.668$ | $W = 0.938$ ($p = 0.093$) | $r = -0.089$ ($p = 0.641$) | $0.913$ | $-0.022$ | 3 (90222, 90240, 90289) |
| **FE5 (M1 + Group $\times$ Sex)** | $+0.012$ | $1.545$ | $W = 0.982$ ($p = 0.823$) | $r = 0.109$ ($p = 0.565$) | $1.065$ | $+0.047$ | 2 (90222, 90289) |
| **Tx_M4a_PLS_Tuned** | $-0.042$ | $1.525$ | $W = 0.980$ ($p = 0.768$) | $r = -0.019$ ($p = 0.920$) | $0.965$ | $-0.059$ | 2 (90222, 90289) |

---

## 3. Key Findings

1. **Normality of Residuals**:
   - For all models and both outcomes, the Shapiro-Wilk test fails to reject the null hypothesis of normality at the $\alpha = 0.05$ level ($p > 0.09$ in all cases; M1 Baseline $p = 0.353$ for $\Delta\text{VO}_{2\text{max}}$ and $p = 0.763$ for $\Delta\%\text{ body fat}$).
   - The residuals do not exhibit severe skewness or heavy-tailed kurtosis.

2. **Homoscedasticity**:
   - Correlation between the absolute residuals $|y - \hat{y}|$ and predicted values $\hat{y}$ is statistically indistinguishable from zero ($p > 0.27$ across all linear models).
   - Error variance remains stable across low, medium, and high predicted response values.

3. **Calibration & Shrinkage**:
   - For M1 Baseline with default $\alpha = 1.0$, the calibration slope is $1.187$ for $\Delta\text{VO}_{2\text{max}}$ and $1.112$ for $\Delta\%\text{ body fat}$, reflecting mild over-shrinkage characteristic of Ridge regression with standardized covariates.
   - Inner-CV tuning of $\alpha$ (Ridge $\alpha = 0.1$ for $\Delta\text{VO}_{2\text{max}}$ and $\alpha = 0.5$ for $\Delta\%\text{ body fat}$) corrects this calibration slope to $0.970$ and $0.966$ respectively, bringing the calibration slope very close to the ideal $1.000$ line without inducing overfitting.

4. **Outlier Identification & Audit Retention**:
   - **Animal BID 90266** (Control female, baseline $\text{VO}_{2\text{max}} = 74.05$, post-training $\text{VO}_{2\text{max}} = 59.88$, $\Delta\text{VO}_{2\text{max}} = -14.17$ mL/kg/min): Predicted $\Delta\text{VO}_{2\text{max}} = -4.86$, residual $= -9.31$ mL/kg/min ($2.05 \times \text{SD}$). This sedentary control animal exhibited an unusually steep spontaneous decline in aerobic capacity over the 8-week sedentary period.
   - **Animal BID 90222** (8-week training male, baseline fat $= 14.8\%$, final fat $= 9.0\%$, $\Delta\%\text{ fat} = -5.8\%$): Predicted $\Delta = -2.05\%$, residual $= -3.75\%$.
   - **Animal BID 90289** (Control male, baseline fat $= 12.1\%$, final fat $= 15.3\%$, $\Delta\%\text{ fat} = +3.2\%$): Predicted $\Delta = -0.94\%$, residual $= +4.14\%$.
   - **Integrity Rule Adherence**: No outliers were trimmed, reweighted, or excluded. Removing BID 90266 would artificially inflate $R^2$ to $\sim 0.78$, but doing so would violate protocol and research integrity. All 30 animals remain in all final models.
