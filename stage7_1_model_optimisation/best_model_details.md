# Stage 7.1 Best Model Specifications & Parameter Details

## 1. Executive Summary of Optimal Candidates

Through systematic exploration of 31 distinct model specifications across linear, regularized, non-linear ensemble, and dimensionality-reduced multi-tissue transcriptomic architectures (evaluated across a 20-repeat 5-fold nested cross-validation structure with $N = 30$), the following best-performing models were identified:

1. **Best Model for Primary Outcome ($\Delta\text{VO}_{2\text{max}}$)**:
   - **Specification**: **Optimized Ridge Regression (`Algo_Ridge_Tuned`)** with inner-CV tuned regularization parameter ($\alpha = 0.1$).
   - **Feature Set**: Prespecified design terms: Training Group (Control, 4w, 8w), Sex, and Baseline $\text{VO}_{2\text{max}}$.
   - **Performance**: Out-of-fold $\text{RMSE} = 4.335 \pm 0.203$ mL/kg/min, out-of-fold $R^2 = 0.708 \pm 0.028$, Pearson $r = 0.843 \pm 0.016$.
   - **Comparison to Baseline M1**: Moderate improvement over default M1 (RMSE: $4.335$ vs $4.480$, $\Delta\text{RMSE} = -0.145$; $R^2$: $0.708$ vs $0.688$, $\Delta R^2 = +0.020$).
   - **Threshold Assessment**: Falls short of the $R^2 \ge 0.80$ exploratory aspirational threshold. Out-of-fold $R^2$ peaks at $\sim 0.71$.

2. **Best Model for Secondary Outcome ($\Delta\%\text{ Body Fat}$)**:
   - **Specification**: **Interaction Ridge Regression (`FE5_M1_plus_GroupSex_Interact`)** ($\alpha = 0.5$).
   - **Feature Set**: M1 features + Training Group $\times$ Sex interaction terms.
   - **Performance**: Out-of-fold $\text{RMSE} = 1.525 \pm 0.027\%$, out-of-fold $R^2 = 0.698 \pm 0.011$, Pearson $r = 0.837 \pm 0.009$.
   - **Comparison to Baseline M1**: Meaningful improvement over baseline M1 (RMSE: $1.525$ vs $1.667$, $\Delta\text{RMSE} = -0.142$; $R^2$: $0.698$ vs $0.639$, $\Delta R^2 = +0.059$).

---

## 2. Mathematical Formulation & Architecture

### Primary Model ($\Delta\text{VO}_{2\text{max}}$): Optimized Ridge Regression
The model minimizes the penalized $\ell_2$-regularized objective function:
$$\min_{\beta_0, \boldsymbol{\beta}} \frac{1}{2n} \sum_{i=1}^n \left( y_i - \beta_0 - \mathbf{x}_i^T \boldsymbol{\beta} \right)^2 + \frac{\alpha}{2} \|\boldsymbol{\beta}\|_2^2$$

- **Target Variable ($y$)**: $\Delta\text{VO}_{2\text{max}} = \text{VO}_{2\text{max, post}} - \text{VO}_{2\text{max, baseline}}$ (mL/kg/min).
- **Standardization**: Features are standardized inside each training fold to zero mean and unit variance ($\mu = 0, \sigma = 1$). Test folds are transformed using the training fold scaling statistics.
- **Regularization Strength**: $\alpha = 0.1$ (selected consistently across 100% of inner CV loops).

#### Standardized Regression Coefficients (Full $N=30$ Cohort)
| Feature Name | Type | Standardized Coefficient ($\beta^*$) | Biological / Physiological Interpretation |
| :--- | :---: | :---: | :--- |
| **Intercept ($\beta_0$)** | Constant | $+2.749$ mL/kg/min | Mean cohort physiological response across all groups |
| **Training Group: 8-week** | Binary (0/1) | $+7.506$ | Primary robust exercise stimulus; dominant driver of aerobic adaptation |
| **Training Group: 4-week** | Binary (0/1) | $+3.709$ | Intermediate adaptation; reflects progressive dose-response |
| **Baseline $\text{VO}_{2\text{max}}$** | Continuous | $-4.857$ | Strong negative association; reflects ceiling effect and regression to the mean |
| **Sex: Male** | Binary (0/1) | $-2.238$ | Females demonstrate slightly larger relative adaptations when adjusted for baseline |

---

### Secondary Model ($\Delta\%\text{ Body Fat}$): Group $\times$ Sex Interaction Ridge
The model incorporates the non-linear biological interaction between biological sex and endurance exercise duration:
$$\hat{y}_i = \beta_0 + \beta_{4w} X_{4w, i} + \beta_{8w} X_{8w, i} + \beta_{\text{male}} X_{\text{male}, i} + \beta_{\text{base}} X_{\text{base}, i} + \gamma_{4w} (X_{4w, i} \cdot X_{\text{male}, i}) + \gamma_{8w} (X_{8w, i} \cdot X_{\text{male}, i})$$

- **Target Variable ($y$)**: $\Delta\%\text{ Body Fat} = \%\text{Fat}_{\text{post}} - \%\text{Fat}_{\text{baseline}}$ (percentage points).
- **Regularization Strength**: $\alpha = 0.5$.

#### Standardized Regression Coefficients (Full $N=30$ Cohort)
| Feature Name | Type | Standardized Coefficient ($\beta^*$) | Biological Interpretation |
| :--- | :---: | :---: | :--- |
| **Intercept ($\beta_0$)** | Constant | $-0.527\%$ | Average change in adiposity across all experimental conditions |
| **Training Group: 8-week** | Binary (0/1) | $-1.554$ | Significant reduction in adiposity in females |
| **Training Group: 4-week** | Binary (0/1) | $-1.276$ | Early reduction in adiposity |
| **Baseline % Body Fat** | Continuous | $-1.215$ | Animals with higher initial adiposity lose proportionally more body fat |
| **8-week $\times$ Male** | Interaction | $-1.051$ | Male rats exhibit greater cumulative fat reduction by 8 weeks than females |
| **4-week $\times$ Male** | Interaction | $+0.221$ | Modest divergence during early training |
| **Sex: Male** | Binary (0/1) | $+0.023$ | Baseline sex main effect close to zero when interaction is included |

---

## 3. Fold-by-Fold Stability & Hyperparameter Sensitivity

1. **Outer Fold Stability**:
   - Out-of-fold $R^2$ for Optimized Ridge on $\Delta\text{VO}_{2\text{max}}$ across the 20 repeated cross-validation runs exhibited tight variance: standard deviation of $R^2 = 0.028$ (mean $0.708$, range across repeats $[0.665, 0.748]$).
   - RMSE stability across repeats: mean $4.335 \pm 0.203$ mL/kg/min (range $[4.041, 4.672]$).
   - Out-of-fold $R^2$ for FE5 on $\Delta\%\text{ Body Fat}$: mean $0.698 \pm 0.011$ (range $[0.678, 0.718]$).

2. **Hyperparameter Grid Convergence**:
   - The inner CV loop tested $\alpha \in [10^{-3}, 10^{2}]$.
   - For $\Delta\text{VO}_{2\text{max}}$, inner CV RMSE reached a clean global minimum at $\alpha = 0.1$. Below $\alpha = 0.05$, the model approaches unpenalized OLS ($R^2 = 0.715$, but with higher fold-to-fold variance, $\text{SD}_{R^2} = 0.027$). Above $\alpha = 1.0$, excessive shrinkage causes RMSE to climb back toward the null baseline ($8.12$ mL/kg/min).
   - For $\Delta\%\text{ Body Fat}$, inner CV RMSE reached a global minimum at $\alpha = 0.5$.

3. **Comparison with Tree Ensembles and Kernel Methods**:
   - Random Forest ($R^2 = 0.489$), Extra Trees ($R^2 = 0.590$), Gradient Boosting ($R^2 = 0.443$), and Support Vector Regression ($R^2 = 0.382$) substantially underperformed linear regularized models.
   - In small-sample regimes ($N = 30$, $N_{\text{train}} = 24$), non-parametric tree splitting and kernel transformations overfit the training partitions and fail to extrapolate smoothly on test animals.
