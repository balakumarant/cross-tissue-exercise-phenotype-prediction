# Stage 7.2 Statistical Verification of the Sex Interaction Model

## 1. Context & Model Specification

In Stage 7.1, feature engineering variant `FE5_M1_plus_GroupSex_Interact` yielded an apparent improvement in out-of-fold performance for the secondary outcome ($\Delta\%\text{ Body Fat}$):
- Baseline M1 (Ridge $\alpha = 1.0$): Out-of-fold $\text{RMSE} = 1.667 \pm 0.037\%$, $R^2 = 0.639 \pm 0.016$.
- Interaction Model (`FE5`, Ridge $\alpha = 0.5$): Out-of-fold $\text{RMSE} = 1.525 \pm 0.027\%$, $R^2 = 0.698 \pm 0.011$.

The full linear regression model specification is:
$$\Delta\%\text{Fat}_i = \beta_0 + \beta_{4w} X_{4w, i} + \beta_{8w} X_{8w, i} + \beta_{\text{male}} X_{\text{male}, i} + \beta_{\text{base}} X_{\text{base}, i} + \gamma_{4w} (X_{4w, i} \cdot X_{\text{male}, i}) + \gamma_{8w} (X_{8w, i} \cdot X_{\text{male}, i}) + \epsilon_i$$

Where:
- $X_{4w, i} \in \{0, 1\}$ (4-week endurance training indicator)
- $X_{8w, i} \in \{0, 1\}$ (8-week endurance training indicator; reference group is Sedentary Control)
- $X_{\text{male}, i} \in \{0, 1\}$ (Biological sex indicator; reference group is Female)
- $X_{\text{base}, i}$ (Continuous pre-training % body fat, measured via EchoMRI)
- $\gamma_{4w}, \gamma_{8w}$ (Interaction coefficients between training duration and male sex)

---

## 2. Statistical Inference Table

The model was fitted on the complete analysis cohort ($N = 30$, $\text{df}_{\text{res}} = 23$) using both standard Ordinary Least Squares (OLS) and White-Huber heteroscedasticity-robust covariance estimation (MacKinnon & White HC3).

### Unstandardized Parameter Estimates
| Term | Parameter | Estimate ($\hat{\beta}$) | Standard Error (OLS) | Robust SE (HC3) | $t$-statistic | Exact $p$-value (OLS) | Exact $p$-value (HC3) | 95% Confidence Interval (OLS) | 95% Confidence Interval (HC3) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Intercept** | $\beta_0$ | $+11.8035$ | $2.739$ | $4.169$ | $4.309$ | $0.0002$ | $0.0046$ | $[+6.137, +17.470]$ | $[+3.632, +19.975]$ |
| **Group: 4-week** | $\beta_{4w}$ | $-2.8500$ | $0.888$ | $0.887$ | $-3.209$ | $0.0039$ | $0.0013$ | $[-4.687, -1.013]$ | $[-4.589, -1.111]$ |
| **Group: 8-week** | $\beta_{8w}$ | $-3.4492$ | $0.861$ | $0.968$ | $-4.005$ | $0.0006$ | $0.0004$ | $[-5.231, -1.668]$ | $[-5.346, -1.553]$ |
| **Sex: Male** | $\beta_{\text{male}}$ | $+0.0370$ | $1.031$ | $1.163$ | $+0.036$ | $0.9717$ | $0.9746$ | $[-2.097, +2.171]$ | $[-2.242, +2.316]$ |
| **Baseline % Fat** | $\beta_{\text{base}}$ | $-0.7845$ | $0.234$ | $0.354$ | $-3.346$ | $0.0028$ | $0.0269$ | $[-1.270, -0.299]$ | $[-1.479, -0.090]$ |
| **4-week $\times$ Male** | $\gamma_{4w}$ | $+0.7060$ | $1.241$ | $1.268$ | $+0.569$ | $0.5749$ | $0.5775$ | $[-1.862, +3.274]$ | $[-1.780, +3.192]$ |
| **8-week $\times$ Male** | $\gamma_{8w}$ | **$-2.7490$** | **$1.198$** | **$1.266$** | **$-2.295$** | **$0.0310$** | **$0.0298$** | **$[-5.227, -0.271]$** | **$[-5.230, -0.268]$** |

### Standardized Parameter Estimates (Zero Mean, Unit Variance Covariates)
| Term | Standardized Coefficient ($\beta^*$) | Standard Error | $t$-statistic | Exact $p$-value | 95% Confidence Interval |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Intercept** | $-0.5267$ | $0.244$ | $-2.158$ | $0.0416$ | $[-1.032, -0.022]$ |
| **Group: 4-week** | $-1.3435$ | $0.419$ | $-3.209$ | $0.0039$ | $[-2.210, -0.477]$ |
| **Group: 8-week** | $-1.6260$ | $0.406$ | $-4.005$ | $0.0006$ | $[-2.466, -0.786]$ |
| **Sex: Male** | $+0.0185$ | $0.516$ | $+0.036$ | $0.9717$ | $[-1.048, +1.085]$ |
| **Baseline % Fat** | $-1.2526$ | $0.374$ | $-3.346$ | $0.0028$ | $[-2.027, -0.478]$ |
| **4-week $\times$ Male** | $+0.2631$ | $0.463$ | $+0.569$ | $0.5749$ | $[-0.694, +1.220]$ |
| **8-week $\times$ Male** | **$-1.0245$** | **$0.446$** | **$-2.295$** | **$0.0310$** | **$[-1.948, -0.101]$** |

---

## 3. Prespecified vs. Exploratory Designation

### Critical Methodological Audit
1. **Nature of Analysis**:
   - The original study design (Stage 2 and Stage 3 pre-registration) defined baseline M1 as main effects only: $\text{Training Group} + \text{Sex} + \text{Baseline}$.
   - The interaction terms ($\text{Group} \times \text{Sex}$) were evaluated in Stage 7.1 as part of an exploratory screen of 7 feature engineering permutations (`FE1` through `FE7`).
   - **Conclusion**: The `Group × Sex` interaction term is strictly **exploratory and post hoc**.

2. **Multiple Hypothesis Testing**:
   - When evaluating multiple interaction terms across several outcomes without a family-wise error rate (FWER) or False Discovery Rate (FDR) adjustment, nominal p-values near the $\alpha = 0.05$ threshold ($p = 0.031$) are subject to inflated false positive risks.
   - If a standard Bonferroni correction for the 7 feature engineering candidate models is applied ($\alpha_{\text{adjusted}} = 0.05 / 7 \approx 0.0071$), the interaction term $\gamma_{8w}$ ($p = 0.031$) **fails to achieve statistical significance**.
   - Even under Benjamini-Hochberg FDR control across the 7 feature sets, the term remains exploratory.

---

## 4. Scientific & Physiological Caution

### Prohibition on Mechanistic Over-Interpretation
- While male rats in the 8-week training group exhibited a greater reduction in percentage body fat relative to females after adjusting for initial baseline fat ($\hat{\gamma}_{8w} = -2.75\%$), **a statistical interaction coefficient does not establish a causal physiological or endocrinological mechanism**.
- Possible confounding factors in small rodent cohorts ($5$ animals per cell) include:
  - Divergent baseline energy intake / caloric consumption patterns between sexes.
  - Differential changes in lean body mass or hydration status impacting EchoMRI percent fat calculations.
  - Test-retest variability within a 5-animal subgroup.
- **Reporting Rule**: The finding must be presented as an **exploratory statistical association requiring independent replication in larger prospective cohorts**, not as proven sexual dimorphism in exercise lipolysis.
