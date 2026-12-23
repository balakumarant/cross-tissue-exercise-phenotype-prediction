# Corrected Results Section: Harmonised Findings & Statistical Evidence

## 1. Analysis Cohort Provenance and Physiological Baseline

From the publicly available Molecular Transducers of Physical Activity Consortium (MoTrPAC) adult rat endurance-training cohort, an outcome-complete analysis sample of $N = 30$ inbred Fischer 344 (F344/CDF) rats was validated. The cohort comprises 10 sedentary control animals, 10 4-week trained animals, and 10 8-week trained animals, with complete 1:1 balance by biological sex (15 females and 15 males; 5 females and 5 males per experimental group). All 30 animals possess complete, paired RNA-sequencing profiles across four metabolically active tissues: gastrocnemius (`SKMGN`), vastus lateralis (`SKMVL`), subcutaneous white adipose tissue (`WATSC`), and brown adipose tissue (`BAT`) (120 sequencing libraries total).

Baseline and post-intervention physiological measurements demonstrated substantial, dose-dependent adaptations (Table 1 & Table 2). Baseline maximal oxygen uptake averaged $68.54 \pm 7.16$ mL/kg/min, and baseline body fat percentage averaged $12.63 \pm 1.62\%$. Over the intervention, individual changes in aerobic capacity ($\Delta\text{VO}_{2\text{max}}$) ranged from $-14.17$ to $+20.65$ mL/kg/min (cohort mean: $+2.75 \pm 8.17$ mL/kg/min), while changes in adiposity ($\Delta\%\text{ Body Fat}$) ranged from $-5.80\%$ to $+4.14\%$ (cohort mean: $-0.53 \pm 2.82\%$).

---

## 2. Primary Outcome Prediction: Aerobic Capacity ($\Delta\text{VO}_{2\text{max}}$)

### A. Primary Prespecified Benchmark (Baseline M1)
In 20 repeated runs of stratified 5-fold cross-validation ($100$ outer test folds), the prespecified linear regularized model (M1: Ridge $\alpha = 1.0$) incorporating training group (Control, 4w, 8w), biological sex, and baseline aerobic capacity established a strong prognostic benchmark:
- **Repeat-Mean Out-of-Fold Performance**: $\text{RMSE} = 4.480 \pm 0.130$ mL/kg/min; $R^2 = 0.688 \pm 0.018$; Pearson $r = 0.840 \pm 0.009$; Mean Absolute Error (MAE) $= 3.488 \pm 0.089$ mL/kg/min.
- **Pooled Out-of-Fold Performance** (averaged consensus prediction per animal): $\text{RMSE}_{\text{pooled}} = 4.457$ mL/kg/min; $R^2_{\text{pooled}} = 0.692$; Pearson $r = 0.841$.
- **Covariate Contribution**: Removing baseline $\text{VO}_{2\text{max}}$ from M1 (`M1_nobaseline`) severely degraded performance ($\text{RMSE} = 5.564 \pm 0.076$ mL/kg/min; $R^2 = 0.519 \pm 0.013$), demonstrating that baseline physiological state accounts for approximately $17\%$ of out-of-fold outcome variance beyond exercise duration and sex alone.

### B. Regularization Sensitivity Analysis (Tuned Ridge)
To evaluate sensitivity to the regularization parameter, Ridge regression with inner-CV tuned regularization (`Algo_Ridge_Tuned`, optimal $\alpha = 0.1$) was evaluated on identical outer test partitions:
- **Performance**: $\text{RMSE} = 4.335 \pm 0.203$ mL/kg/min; $R^2 = 0.708 \pm 0.028$; Pearson $r = 0.843 \pm 0.016$; $\text{RMSE}_{\text{pooled}} = 4.281$ mL/kg/min; $R^2_{\text{pooled}} = 0.716$.
- **Repeat-Level Consistency**: Tuned Ridge achieved a lower RMSE than M1 in 18 out of 20 cross-validation repeats ($90\%$, mean $\Delta\text{RMSE} = -0.146 \pm 0.135$ mL/kg/min; $\Delta R^2 = +0.020 \pm 0.019$). Under the Nadeau-Bengio corrected repeated-CV test ($\text{df} = 19$), this split-level consistency reached nominal significance ($t_{\text{NB}} = -2.113, p = 0.0481$).
- **Animal-Level Statistical Comparison**: Crucially, when prediction errors were evaluated at the individual animal unit level ($N = 30$, $\text{df} = 29$), the mean reduction in squared error was $+1.261 \pm 2.371$ ($95\%\text{ CI: } [-3.589, +6.111]$), which was **statistically indistinguishable from zero** ($t = 0.5318, p = 0.5989$; Wilcoxon signed-rank $p = 0.6702$). Paired absolute error reduction was likewise non-significant ($t = 0.3410, p = 0.7355$).
- **Analytical Decision**: Relaxing regularization contracts shrinkage bias toward unpenalized OLS ($\text{RMSE} = 4.278, R^2 = 0.715$), but the $+0.020$ difference in $R^2$ reflects sampling variability across the 30 animals. Baseline M1 is maintained as the primary, robust benchmark.

---

## 3. Secondary Outcome Prediction: Adiposity Changes ($\Delta\%\text{ Body Fat}$)

### A. Primary Prespecified Benchmark (Baseline M1)
For adiposity changes, the prespecified M1 model (Ridge $\alpha = 1.0$) achieved:
- **Repeat-Mean Out-of-Fold Performance**: $\text{RMSE} = 1.667 \pm 0.037\%$; $R^2 = 0.639 \pm 0.016$; Pearson $r = 0.803 \pm 0.011$; $\text{MAE} = 1.341 \pm 0.033\%$; $\text{RMSE}_{\text{pooled}} = 1.659\%$; $R^2_{\text{pooled}} = 0.643$.
- In the absence of baseline fat percentage, prediction error increased to $\text{RMSE} = 1.985 \pm 0.024\%$ ($R^2 = 0.489 \pm 0.013$).

### B. Exploratory Group $\times$ Sex Interaction Model
Exploratory feature screening evaluated whether non-linear interactions between endurance training duration and biological sex improved prediction (`FE5_M1_plus_GroupSex_Interact`, Ridge $\alpha = 0.5$):
- **Cross-Validation Performance**: $\text{RMSE} = 1.525 \pm 0.027\%$; $R^2 = 0.698 \pm 0.011$; Pearson $r = 0.837 \pm 0.009$; $\text{RMSE}_{\text{pooled}} = 1.519\%$; $R^2_{\text{pooled}} = 0.701$.
- **Split Consistency**: The interaction model yielded a lower RMSE than M1 in 20 out of 20 repeats ($100\%$, mean $\Delta\text{RMSE} = -0.142 \pm 0.029\%$; $\Delta R^2 = +0.059 \pm 0.012$; Nadeau-Bengio $t_{\text{NB}} = -9.660, p < 0.0001$).
- **Animal-Level Paired Inference**: Across the 30 individual animals, the mean paired MSE reduction was $+0.453 \pm 0.315$ ($95\%\text{ CI: } [-0.191, +1.097]$), which did not achieve formal statistical significance ($t = 1.4377, p = 0.1612$; Wilcoxon $p = 0.1909$).
- **Regression Parameter Inference (Full Cohort, $\text{df}_{\text{res}} = 23$)**:
  In the full-sample OLS model, the interaction between 8-week training and male sex was:
  $$\hat{\gamma}_{8w \times \text{male}} = -2.75\% \quad (\text{SE} = 1.20\%, \ 95\%\text{ CI: } [-5.23\%, -0.27\%], \ t = -2.30, \ p = 0.0310)$$
  Under heteroscedasticity-robust HC3 estimation, $\text{SE}_{\text{HC3}} = 1.27\%$ ($z = -2.17, p = 0.0298, 95\%\text{ CI: } [-5.23\%, -0.27\%]$). Expressed in standardized units (z-score covariates), the coefficient was $\beta^* = -1.025$ ($\text{SE} = 0.446, p = 0.0310$). Under standardized Ridge ($\alpha = 0.5$), $\beta^*_{\text{Ridge}} = -1.051$.
- **Exploratory Status**: Under Bonferroni correction for the 7 tested feature engineering specifications ($\alpha_{\text{adj}} = 0.05 / 7 = 0.0071$), this term fails to reach significance. It is designated as an exploratory hypothesis requiring prospective validation.

---

## 4. Failure of Multi-Tissue Transcriptomic Feature Representations ($p \gg N$)

To evaluate whether molecular profiling provides incremental prognostic value beyond baseline phenotypic variables, 10 distinct transcriptomic feature representations were evaluated across identical cross-validation partitions:

| Model ID | Molecular Feature Architecture | Out-of-Fold RMSE (mL/kg/min) | Out-of-Fold $R^2$ | $\Delta R^2$ vs Baseline M1 |
| :--- | :--- | :---: | :---: | :---: |
| **M1_Baseline** | Phenotypic Baseline (No Transcriptomics) | $4.480 \pm 0.130$ | $0.688 \pm 0.018$ | Reference ($0.000$) |
| **Tx_M2a_SKMGN_PCA1** | M1 + Gastrocnemius (PC1) | $6.058 \pm 0.174$ | $0.430 \pm 0.033$ | **$-0.258$** |
| **Tx_M2a_SKMGN_PCA2** | M1 + Gastrocnemius (PC1–PC2) | $6.632 \pm 0.196$ | $0.317 \pm 0.041$ | **$-0.371$** |
| **Tx_M2a_SKMGN_PCA3** | M1 + Gastrocnemius (PC1–PC3) | $6.816 \pm 0.217$ | $0.279 \pm 0.046$ | **$-0.409$** |
| **Tx_M2b_SKMVL_PCA2** | M1 + Vastus Lateralis (PC1–PC2) | $6.113 \pm 0.189$ | $0.420 \pm 0.036$ | **$-0.268$** |
| **Tx_M3a_WATSC_PCA2** | M1 + Subcutaneous White Adipose (PC1–PC2) | $6.583 \pm 0.154$ | $0.327 \pm 0.032$ | **$-0.361$** |
| **Tx_M3b_BAT_PCA2** | M1 + Brown Adipose (PC1–PC2) | $7.154 \pm 0.250$ | $0.205 \pm 0.056$ | **$-0.483$** |
| **Tx_M4a_SKMGN_WATSC_PCA2ea** | M1 + Muscle + Adipose (4 PCs total) | $7.235 \pm 0.266$ | $0.187 \pm 0.060$ | **$-0.501$** |
| **Tx_M4a_ElasticNet_Direct** | M1 + All Multi-Tissue Genes (Direct ENet) | $6.398 \pm 0.451$ | $0.362 \pm 0.090$ | **$-0.326$** |
| **Tx_M4a_PLS_Tuned** | M1 + Latent Component on Residuals | $4.480 \pm 0.179$ | $0.688 \pm 0.025$ | **$\pm 0.000$** |

### Key Biological & Statistical Observations:
1. Incorporating unsupervised principal components from skeletal muscle or adipose tissues severely degraded out-of-fold generalization. Adding just 1 component from gastrocnemius caused $R^2$ to fall from $0.688$ to $0.430$; adding 4 multi-tissue components caused $R^2$ to collapse to $0.187$.
2. The only transcriptomic architecture that avoided catastrophic degradation was Partial Least Squares (`Tx_M4a_PLS_Tuned`), which yielded $R^2 = 0.688 \pm 0.025$. However, inspection of inner-CV regularization weights confirmed that the algorithm shrank the molecular latent component to zero, successfully predicting solely by reverting to M1.
3. This failure is mathematically governed by high-dimensional variance inflation ($\text{Var}(\hat{\boldsymbol{\beta}}) \propto \sigma^2 (X^T X)^{-1}$) in small-sample regimes ($p > 60,000 \gg N_{\text{train}} = 24$).

---

## 5. Machine Learning Algorithm Comparison

Evaluating 10 distinct regression algorithms on the prespecified M1 feature set demonstrated that linear regularized models strictly outperformed non-linear and tree ensemble methods:
- **Tuned Regularized Models**: Tuned Ridge ($R^2 = 0.708$), Tuned Lasso ($R^2 = 0.708$), and Tuned ElasticNet ($R^2 = 0.706$) exhibited nearly identical, optimal out-of-fold generalization.
- **Ensemble & Kernel Regressors Underperformed**: Extra Trees ($R^2 = 0.590$), Random Forest ($R^2 = 0.489$), Gradient Boosted Trees ($R^2 = 0.443$), SVR RBF ($R^2 = 0.382$), and SVR Linear ($R^2 = 0.267$) underperformed linear models. In small cohorts ($N_{\text{train}} = 24$), non-parametric tree splitting and kernel projections overfit training partitions and fail to interpolate smoothly on test animals.

---

## 6. Model Diagnostics, Normality, and Outlier Analysis

Residual diagnostics across the 30 animals demonstrated sound statistical properties:
- **Normality**: The Shapiro-Wilk test on out-of-fold residuals failed to reject the null hypothesis of normality for all linear models ($W = 0.963, p = 0.3533$ for M1 Baseline $\Delta\text{VO}_{2\text{max}}$; $W = 0.954, p = 0.2065$ for Tuned Ridge; $W = 0.980, p = 0.7625$ for M1 Body Fat).
- **Homoscedasticity**: Absolute residuals showed no correlation with predicted values ($r = 0.010, p = 0.9576$ for M1; $r = -0.199, p = 0.2910$ for Tuned Ridge), confirming homoscedasticity across the response range.
- **Calibration**: Baseline M1 exhibited slight over-shrinkage (calibration slope $= 1.187$), whereas Tuned Ridge achieved near-ideal calibration (slope $= 0.970$, intercept $= +0.167$).
- **Outlier Audit**: Only one animal exceeded 2.0 standard deviations of residual error in $\Delta\text{VO}_{2\text{max}}$: sedentary Control female BID 90266 (observed change $-14.17$ mL/kg/min; predicted $-4.86$ mL/kg/min; residual $-9.31$ mL/kg/min, $2.05 \times \text{SD}$). In accordance with pre-registered integrity protocols, no animals were removed.
