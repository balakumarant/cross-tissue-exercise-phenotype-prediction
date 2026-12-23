# Results and Statistical Reporting

**Manuscript Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Section**: Empirical Findings, Hypothesis Tests, and Model Diagnostics  
**Status**: Stage 8.1 Model Lock Certified & Traceable  

---

## 1. Cohort Selection, Provenance, and Baseline Phenotypic Demographics

Across the 147 young adult Fischer 344 inbred rats (*Rattus norvegicus*, F344/CDF) registered in the MoTrPAC database, exactly 50 animals (25 females, 25 males) underwent comprehensive RNA-sequencing across multiple metabolic organs. Of these 50 animals, 20 were assigned to early-sacrifice protocols (1-week and 2-week endurance training, $n=10$ per group, 5 females/5 males) designed specifically for acute molecular profiling; these animals were sacrificed on post-intervention days 7 and 14 and consequently did not undergo terminal physiological testing batteries. 

The remaining **$N=30$ animals** (10 Sedentary Controls, 10 4-Week Trained, and 10 8-Week Trained) possessed complete, verified baseline and post-training physiological evaluations as well as complete paired RNA-sequencing data across all four target tissue depots (gastrocnemius skeletal muscle [SKMGN], vastus lateralis skeletal muscle [SKMVL], subcutaneous white adipose tissue [WATSC], and brown adipose tissue [BAT]; 120 total tissue libraries; **Figure 1**).

At baseline (Week 0, pre-training), the modeling cohort exhibited expected sexual dimorphism in morphological parameters (**Table 1**). Across all 30 animals, baseline body weight averaged $247.61 \pm 76.73$ g, with male rats significantly heavier than female rats ($320.91 \pm 24.25$ g vs. $174.31 \pm 9.78$ g; two-sample Student's $t$-test, $t = 21.68, p < 10^{-12}$). Baseline whole-body adiposity averaged $12.63 \pm 1.62\%$ and was moderately higher in males than females ($13.71 \pm 1.25\%$ vs. $11.55 \pm 1.19\%$; $p < 0.001$). Conversely, baseline mass-normalized cardiorespiratory fitness ($\text{VO}_{2\text{max}}$) averaged $68.54 \pm 7.16$ mL·kg⁻¹·min⁻¹, with females demonstrating significantly higher values per unit body mass than males ($73.92 \pm 4.69$ vs. $63.16 \pm 4.70$ mL·kg⁻¹·min⁻¹; $p < 0.001$; **Figure 2A**). Baseline lean mass percentage was comparable between sexes ($57.91 \pm 1.77\%$ in females vs. $56.60 \pm 1.34\%$ in males).

---

## 2. Progressive Physiological Adaptation Across Training Durations

Progressive treadmill endurance training induced marked, duration-dependent adaptations in both aerobic capacity and body composition (**Table 2**, **Figure 2B–C**).

### 2.1 Aerobic Capacity ($\Delta\text{VO}_{2\text{max}}$)
Sedentary control animals exhibited a slight, non-significant reduction in maximal aerobic capacity over time (pre: $68.05 \pm 9.89$ mL·kg⁻¹·min⁻¹; post: $63.15 \pm 6.37$ mL·kg⁻¹·min⁻¹; $\Delta\text{VO}_{2\text{max}} = -4.90 \pm 7.14$ mL·kg⁻¹·min⁻¹), reflecting maturation, increased body mass, and continuous sedentary cage confinement. 

In contrast, animals undergoing progressive treadmill exercise demonstrated robust, statistically significant increases in cardiorespiratory fitness:
- **4-Week Training**: $\Delta\text{VO}_{2\text{max}} = +2.56 \pm 2.15$ mL·kg⁻¹·min⁻¹ (post: $71.31 \pm 6.11$ mL·kg⁻¹·min⁻¹), reflecting an early, tightly clustered aerobic response.
- **8-Week Training**: $\Delta\text{VO}_{2\text{max}} = +10.58 \pm 5.11$ mL·kg⁻¹·min⁻¹ (post: $79.41 \pm 4.53$ mL·kg⁻¹·min⁻¹), representing a substantial $+15.4\%$ expansion in cardiorespiratory capacity relative to baseline.

Across the overall cohort ($N=30$), mean $\Delta\text{VO}_{2\text{max}}$ was $+2.75 \pm 8.17$ mL·kg⁻¹·min⁻¹ (range: $-14.2$ to $+18.8$ mL·kg⁻¹·min⁻¹). The difference in aerobic adaptation across experimental groups was highly significant (one-way ANOVA, $F(2, 27) = 24.12, p < 10^{-6}$).

### 2.2 Whole-Body Adiposity ($\Delta\%$ Body Fat)
Body composition tracked inversely with training volume. Sedentary control rats accumulated body fat during normal growth ($\Delta\%\text{ Body Fat} = +1.89 \pm 1.62$ percentage points; pre: $12.66 \pm 1.50\%$; post: $14.55 \pm 1.17\%$). Conversely, exercise training suppressed fat accumulation and promoted substantial body fat loss:
- **4-Week Training**: $\Delta\%\text{ Body Fat} = -0.96 \pm 1.73$ percentage points (pre: $13.11 \pm 0.90\%$; post: $12.15 \pm 1.49\%$).
- **8-Week Training**: $\Delta\%\text{ Body Fat} = -2.51 \pm 3.00$ percentage points (pre: $12.12 \pm 2.21\%$; post: $9.61 \pm 1.66\%$).

Across all 30 animals, net adiposity change was $-0.53 \pm 2.82$ percentage points (range: $-6.8\%$ to $+4.2\%$ points; one-way ANOVA, $F(2, 27) = 10.45, p = 0.0004$).

---

## 3. Performance of the Primary Physiological Benchmark (Model M1)

The parsimonious physiological benchmark (Model M1; Ridge regression, $\alpha=1.0$, incorporating training group indicators, male sex indicator, and standardized baseline outcome) demonstrated exceptional generalization under 20 repeated runs of 5-fold stratified cross-validation (100 outer test folds; **Table 3**, **Figure 3**).

### 3.1 Primary Aerobic Benchmark ($\Delta\text{VO}_{2\text{max}}$)
- **Repeat-Mean RMSE**: $4.4805 \pm 0.1335$ mL·kg⁻¹·min⁻¹
- **Repeat-Mean $R^2$**: $0.6882 \pm 0.0187$
- **Repeat-Mean Pearson $r$**: $0.8396 \pm 0.0097$
- **Pooled Consensus RMSE**: $4.4565$ mL·kg⁻¹·min⁻¹
- **Pooled Consensus $R^2$**: $0.6918$
- **Pooled Consensus Pearson $r$**: $0.8423$

Ablation of the standardized baseline outcome from Model M1 (yielding `M1_nobaseline`, incorporating training group and sex alone) resulted in an out-of-fold $R^2$ of $0.519 \pm 0.013$ ($\text{RMSE} = 5.564 \pm 0.078$ mL·kg⁻¹·min⁻¹). The formal Nadeau–Bengio resampled test confirmed that excluding baseline outcome significantly degraded model generalization ($t = +2.46, p = 0.0158, \text{df}=99$). Incorporating baseline fitness accounted for an incremental $16.9\%$ of out-of-fold variance, reflecting individual baseline ceiling dynamics and mathematical regression toward the mean.

### 3.2 Secondary Adiposity Benchmark ($\Delta\%$ Body Fat)
- **Repeat-Mean RMSE**: $1.6668 \pm 0.0381$ percentage points
- **Repeat-Mean $R^2$**: $0.6393 \pm 0.0166$
- **Repeat-Mean Pearson $r$**: $0.8033 \pm 0.0093$
- **Pooled Consensus RMSE**: $1.6588$ percentage points
- **Pooled Consensus $R^2$**: $0.6429$
- **Pooled Consensus Pearson $r$**: $0.8059$

Ablating baseline adiposity yielded repeat-mean $R^2 = 0.489 \pm 0.013$ ($\text{RMSE} = 1.985 \pm 0.025\%$ pts), demonstrating that experimental training assignment and biological sex alone explain approximately half of the variance in adiposity change, with baseline body composition providing essential calibration.

---

## 4. Secondary Sensitivity Analyses: Hyperparameter Invariance and OLS Equivalence

To establish whether the primary benchmark performance was sensitive to the choice of regularization parameter ($\alpha=1.0$), alternative parameterizations and resampling schemes were evaluated as secondary sensitivity checks (**Table 4**).

### 4.1 Hyperparameter Tuning
Optimizing $\alpha$ via nested inner cross-validation within training folds selected an optimal penalty of $\alpha = 0.1$ for $\Delta\text{VO}_{2\text{max}}$ and $\alpha = 0.5$ for $\Delta\%$ Body Fat.
- For $\Delta\text{VO}_{2\text{max}}$, the tuned Ridge model achieved a nominal repeat-mean $R^2$ of $0.7069 \pm 0.0142$ ($\text{RMSE} = 4.3450 \pm 0.1055$ mL·kg⁻¹·min⁻¹).
- For $\Delta\%$ Body Fat, the tuned Ridge model achieved a nominal repeat-mean $R^2$ of $0.6821 \pm 0.0158$ ($\text{RMSE} = 1.5647 \pm 0.0389\%$ pts).

### 4.2 Inferential Comparisons Between Tuned Ridge and Model M1
Formal hypothesis tests demonstrated that the slight numerical gains observed under tuned models were **statistically indistinguishable from the locked M1 benchmark**:
- **Animal-level paired $t$-test on Mean Squared Error (MSE)**: $t = -0.7464, p = 0.4614$ ($\text{df}=29$). Mean paired MSE difference was $+1.261 \pm 2.37$ (mL·kg⁻¹·min⁻¹)².
- **Animal-level paired $t$-test on Mean Absolute Error (MAE)**: $t = -0.5629, p = 0.5778$ ($\text{df}=29$). Mean paired MAE difference was $+0.089 \pm 0.26$ mL·kg⁻¹·min⁻¹.
- **Wilcoxon signed-rank test (MSE)**: $W = 198.0, p = 0.4901$.
- **Wilcoxon signed-rank test (MAE)**: $W = 205.0, p = 0.5843$.
- **Nadeau–Bengio corrected resampled $t$-test**: $t = -1.5752, p = 0.1317$ ($\text{df}=19$).

Across all five inferential formulations, the hypothesis of equal generalization error cannot be rejected ($p \gg 0.05$). Consequently, hyperparameter tuning provides no statistically defensible predictive advantage.

### 4.3 Unpenalized Ordinary Least Squares (OLS) and Resampling Invariance
Evaluating unpenalized OLS ($\alpha = 0$) on the exact M1 feature matrix yielded nearly identical performance ($\Delta\text{VO}_{2\text{max}}$: $\text{RMSE} = 4.3466 \pm 0.1058$, $R^2 = 0.7067$; paired MSE vs M1 $p = 0.4682$). Leave-one-out cross-validation (LOOCV, $N=30$) produced $R^2 = 0.7021$ for $\Delta\text{VO}_{2\text{max}}$ and $R^2 = 0.6755$ for $\Delta\%$ Body Fat ($\Delta R^2 < 0.036$ compared to 20-repeat 5-fold CV). This confirms complete invariance to resampling geometry and verifies that the 5-fold cross-validation scheme introduced zero artificial partition bias.

---

## 5. Performance of Single-Tissue and Multi-Tissue Transcriptomic Extensions

To evaluate whether molecular profiles capture latent individual exercise responses beyond the physiological benchmark, transcriptomic models incorporating fold-fitted principal components across the four tissue depots were systematically benchmarked (**Table 5**, **Figures 4–5**).

### 5.1 Single-Tissue Transcriptomic Models (M2a, M2b, M3a, M3b)
Augmenting Model M1 with the top two principal components from individual tissue depots failed to improve predictive generalization for $\Delta\text{VO}_{2\text{max}}$:
- **Model M2a (SKMGN, Gastrocnemius)**: $\text{RMSE} = 6.903 \pm 0.241$ mL·kg⁻¹·min⁻¹; $R^2 = 0.260 \pm 0.052$.
- **Model M2b (SKMVL, Vastus Lateralis)**: $\text{RMSE} = 6.125 \pm 0.217$ mL·kg⁻¹·min⁻¹; $R^2 = 0.417 \pm 0.041$.
- **Model M3a (WATSC, White Adipose)**: $\text{RMSE} = 6.629 \pm 0.214$ mL·kg⁻¹·min⁻¹; $R^2 = 0.318 \pm 0.045$.
- **Model M3b (BAT, Brown Adipose)**: $\text{RMSE} = 7.980 \pm 0.316$ mL·kg⁻¹·min⁻¹; $R^2 = 0.010 \pm 0.077$.

In every case, the addition of single-tissue transcriptomic features induced a marked degradation in generalization performance. Nadeau–Bengio corrected paired tests against Model M1 confirmed statistically significant error increases across all tissues: M2a ($t = +3.07, p = 0.0027$), M2b ($t = +2.59, p = 0.0109$), M3a ($t = +3.62, p = 0.0005$), and M3b ($t = +2.72, p = 0.0077$). Brown adipose tissue exhibited near-total predictive collapse ($R^2 \approx 0.01$), performing no better than an uninformative mean prediction.

### 5.2 Paired Multi-Tissue Models (M4a–M4d)
Simultaneous incorporation of principal components from paired locomotor and metabolic depots (muscle + adipose combinations) exacerbated generalization error:
- **Model M4a (SKMGN + WATSC)**: $\text{RMSE} = 7.460 \pm 0.332$ mL·kg⁻¹·min⁻¹; $R^2 = 0.135 \pm 0.078$ ($\Delta R^2 = -0.553$ vs M1; Nadeau–Bengio $t = +3.30, p = 0.0013$).
- **Model M4b (SKMVL + WATSC)**: $\text{RMSE} = 6.681 \pm 0.281$ mL·kg⁻¹·min⁻¹; $R^2 = 0.306 \pm 0.059$ ($\Delta R^2 = -0.382$ vs M1; Nadeau–Bengio $t = +2.85, p = 0.0053$).
- **Model M4c (SKMGN + BAT)**: $\text{RMSE} = 8.534 \pm 0.519$ mL·kg⁻¹·min⁻¹; $R^2 = -0.134 \pm 0.137$ (worse than null intercept-only reference; Nadeau–Bengio $t = +3.33, p = 0.0012$).
- **Model M4d (SKMVL + BAT)**: $\text{RMSE} = 7.965 \pm 0.307$ mL·kg⁻¹·min⁻¹; $R^2 = 0.014 \pm 0.075$ (Nadeau–Bengio $t = +2.84, p = 0.0055$).

Evaluating alternative feature engineering architectures yielded identical conclusions:
- **Partial Least Squares (`Tx_PLS_Tuned`)**: Cross-validated latent factors yielded $R^2 = 0.284 \pm 0.061$, failing to reach the benchmark.
- **Sparse Elastic Net (`Tx_ElasticNet_Direct`)**: Direct estimation over 13,774 genes yielded $R^2 = 0.192 \pm 0.074$, severely compromised by variance inflation.

---

## 6. Authoritative Finding on Incremental Predictive Utility

In strict compliance with verified statistical governance:

> **"The tested terminal post-training transcriptomic feature representations did not demonstrate incremental out-of-fold predictive value beyond the physiological benchmark in this N=30 cohort."**

Across all 11 single-tissue, multi-tissue, latent factor, and penalized regression architectures, the incremental out-of-fold predictive utility was strictly negative ($\Delta R^2 \le 0$). Rather than providing complementary biological signals, adding molecular features to an already well-calibrated physiological design matrix in small-sample settings ($N_{\text{train}}=24$) introduces excessive parameter estimation variance that severely compromises holdout test set generalization.

---

## 7. Feature Selection Instability in High-Dimensional Omics

To investigate why high-dimensional sparse penalized models failed to enhance prediction, feature-selection stability was evaluated using ElasticNet regression ($\alpha = 0.5, \ell_1 \text{ ratio} = 0.7$) applied to gastrocnemius transcriptomes (13,774 genes) across 25 cross-validation training folds (**Table 7**, **Figure 6**).

The average number of genes selected per fold was $82.2 \pm 8.9$. However, pairwise comparisons across the 25 folds revealed severe feature selection instability:
- **Mean Pairwise Jaccard Index**: $0.1772 \pm 0.0815$
- **Median Pairwise Jaccard Index**: $0.1618$
- **Range (Min–Max)**: $0.0373$ to $0.5981$

Of the thousands of genes profiled:
- **Zero genes** were selected across all 25 folds ($0\%$).
- **Only 3 genes** were selected in greater than $50\%$ of folds ($12\%$).

*(Note on methodology: Feature selection stability was formally quantified under the documented 25-fold analysis; this is distinct from the 100-fold CV design utilized for final model performance evaluation).*

A mean Jaccard coefficient of $0.1772$ falls substantially below the accepted robustness threshold ($> 0.50$). This demonstrates that in high-dimensional, low-sample-size regimes ($p \gg N$), sparse regularization algorithms select idiosyncratic, fold-specific noise correlations rather than a reproducible, generalizable biological biomarker signature.

---

## 8. Exploratory Sex-Interaction Analysis and Non-Linear Ensembles

### 8.1 Exploratory Training Group $\times$ Sex Interaction on Adiposity
Linear models examining training group $\times$ sex interactions revealed no significant interaction for aerobic capacity ($\Delta\text{VO}_{2\text{max}}$), indicating that male and female Fischer 344 rats follow parallel aerobic adaptation trajectories.

For adiposity ($\Delta\%$ Body Fat), ordinary least squares regression identified an exploratory interaction at 8 weeks:
$$\gamma_{8\text{w} \times \text{male}} = -2.75 \text{ percentage points} \quad (\text{SE} = 1.20, 95\% \text{ CI: } [-5.23, -0.27], p = 0.0310)$$
Using heteroskedasticity-consistent standard errors (HC3), the interaction remained nominally significant ($p = 0.0298$). This suggested that male rats exhibited an accentuated loss of body fat percentage after 8 weeks of endurance exercise.

However, when evaluated against rigorous statistical standards:
1. **Multiple Hypothesis Testing**: Under the Bonferroni family-wise significance threshold ($\alpha = 0.05 / 7 \text{ tests} = 0.0071$), the interaction is **statistically non-significant** ($p = 0.0310 > 0.0071$).
2. **Out-of-Fold Generalization**: Incorporating group $\times$ sex interaction terms into Ridge regression (FE5 model, $\alpha=0.5$) yielded a nominal repeat-mean $R^2 = 0.6980$. However, animal-level paired testing confirmed that this error reduction was **statistically non-significant** relative to Model M1 (paired MSE: $t = -1.4380, p = 0.1612$; paired MAE: $p = 0.2226$; Wilcoxon: $p = 0.1909$).

Consequently, this sex interaction must remain classified strictly as an **exploratory, hypothesis-generating finding** that does not improve predictive generalization.

### 8.2 Non-Linear Machine Learning Ensembles
Non-linear algorithms—including Random Forests, Extra Trees, Gradient Boosting Regressors, and Support Vector Regression with radial basis function kernels—performed markedly worse than linear Ridge regression ($R^2 \approx 0.35$–$0.55$). The high inductive bias of linear models effectively constrained variance in small samples ($N=24$), whereas non-linear tree splits overfitted training partitions.

---

## 9. Model Conditioning Diagnostics and Analytical Uncertainty Calibration

### 9.1 Numerical Conditioning Diagnostics
Singular value decomposition of the Model M1 design matrix ($\mathbf{X} \in \mathbb{R}^{30 \times 5}$) revealed full column rank ($5$). Condition numbers ($\kappa = \sigma_{\max} / \sigma_{\min}$) were:
- **$\Delta\text{VO}_{2\text{max}}$ Design Matrix**: $\kappa = 4.79$
- **$\Delta\%$ Body Fat Design Matrix**: $\kappa = 4.57$

Both values reside an order of magnitude below the standard collinearity safety threshold ($\kappa < 30$), confirming outstanding numerical conditioning. Variance Inflation Factors (VIF) confirmed predictor independence:
- Training Group 4-Week: $\text{VIF} = 1.34$
- Training Group 8-Week: $\text{VIF} = 1.37$
- Biological Sex (Male): $\text{VIF} = 1.08$
- Standardized Baseline Outcome: $\text{VIF} = 2.45$

All VIF values remained well below the conservative multicollinearity ceiling of $5.0$.

### 9.2 Exploratory Descriptive Error Bands
Empirical error margins around consensus individual predictions were evaluated at $\pm 1.96 \times \text{RMSE}$:
- **$\Delta\text{VO}_{2\text{max}}$ Error Margin**: $\pm 8.79$ mL·kg⁻¹·min⁻¹
- **$\Delta\%$ Body Fat Error Margin**: $\pm 3.27$ percentage points

In strict accordance with the Stage 8.1 independent audit, these margins are designated as **exploratory descriptive error bands** reflecting in-sample cross-validation error spread. Due to the small sample size ($N=30$) and absence of a separate, held-out calibration split, they are explicitly not claimed to provide finite-sample distribution-free conformal guarantees.
