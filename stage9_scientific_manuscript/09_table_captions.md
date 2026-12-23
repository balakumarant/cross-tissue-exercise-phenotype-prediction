# Publication Table Captions & Headnotes

**Manuscript Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Journal Target Standard**: Peer-Reviewed SCI/SCIE Exercise Physiology & Computational Biology  
**Last Updated**: October 30, 2026  

---

### Table 1. Baseline physiological and morphological characteristics of the MoTrPAC Fischer 344 rat modeling cohort.
**Caption**: Baseline phenotypic parameters measured prior to endurance exercise training intervention (Week 0) across experimental training groups and biological sexes.  
**Headnote / Footnote**: Values are presented as mean $\pm$ standard deviation. Total cohort $N=30$, with equal distribution across training groups ($n=10$ per group) and biological sexes (5 females, 5 males per group). Baseline body weight was recorded in grams (g) following acclimatization. Maximal oxygen uptake ($\text{VO}_{2\text{max}}$) was determined via indirect calorimetry during a standardized incremental treadmill test protocol and normalized to body mass (mL·kg⁻¹·min⁻¹). Baseline body fat and lean mass percentages were quantified by whole-body quantitative nuclear magnetic resonance (EchoMRI). Sex-specific comparisons for body weight and body composition were statistically significant at baseline ($p < 10^{-12}$ and $p < 0.001$, two-sample Student's $t$-test), reflecting expected sexual dimorphism in Fischer 344 rats.

---

### Table 2. Progressive physiological adaptations in aerobic capacity and adiposity across endurance training durations.
**Caption**: Pre-training, post-training, and absolute net changes ($\Delta$) in maximal oxygen consumption and body fat percentage across sedentary control, 4-week, and 8-week trained Fischer 344 rats.  
**Headnote / Footnote**: Values represent mean $\pm$ standard deviation ($n=10$ animals per experimental group; $N=30$ total). Pre-training assessments were conducted at Week 0; post-training assessments were conducted after 4 or 8 weeks of progressive treadmill endurance training, or after equivalent time in sedentary housing (Control). $\Delta\text{VO}_{2\text{max}}$ is defined as $\text{VO}_{2\text{max, post}} - \text{VO}_{2\text{max, pre}}$ in mL·kg⁻¹·min⁻¹. $\Delta\%$ Body Fat is defined as $\text{Body Fat}_{\text{post}} - \text{Body Fat}_{\text{pre}}$ in percentage points (% pts). All calculations were independently recalculated and verified against the consortium raw data tables to machine precision ($< 10^{-14}$).

---

### Table 3. Predictive performance of the primary locked physiological benchmark model (Model M1).
**Caption**: Generalization metrics for the locked primary benchmark model (Model M1) evaluated across 20 repeated runs of 5-fold stratified cross-validation (100 outer test folds) for both target physiological outcomes.  
**Headnote / Footnote**: Model M1 incorporates four linear predictors: training group 4-week indicator ($g_{\text{4w}} \in \{0, 1\}$), training group 8-week indicator ($g_{\text{8w}} \in \{0, 1\}$; sedentary control as reference), biological sex ($s_{\text{male}} \in \{0, 1\}$; female as reference), and standardized baseline outcome ($b_{\text{baseline}}$, centered and scaled strictly within each training fold). Model algorithm: Ridge regression with fixed $\ell_2$ penalty parameter $\alpha = 1.0$ and fitted intercept (`fit_intercept=True`). Metrics are reported as repeat-mean $\pm$ standard deviation across the 20 CV repetitions, alongside pooled consensus out-of-fold metrics computed across all individual animal predictions ($N=30$). Exploratory 95% prediction intervals (PI) represent empirical descriptive error margins ($\pm 1.96 \times \text{RMSE}$) and are explicitly characterized as descriptive error bands rather than distribution-free conformal guarantees. Model M1 is certified under the Stage 8.1 Model Lock as the permanent primary benchmark.

---

### Table 4. Secondary sensitivity analysis evaluating hyperparameter variation, unpenalized OLS, and leave-one-out cross-validation.
**Caption**: Generalization stability of the physiological benchmark under alternative regularization penalties ($\alpha$), ordinary least squares ($\alpha = 0$), and leave-one-out resampling schemes.  
**Headnote / Footnote**: Tuned Ridge variants were optimized via inner cross-validation within training folds ($\alpha = 0.1$ for $\Delta\text{VO}_{2\text{max}}$; $\alpha = 0.5$ for $\Delta\%$ Body Fat). Ordinary least squares (OLS, $\alpha = 0$) evaluates unregularized model fit on the exact M1 feature set. Leave-one-out cross-validation (LOOCV, $N=30$) assesses sensitivity to fold-partitioning geometry. All models maintain identical feature parameterization. Statistical comparisons against Model M1 were evaluated via animal-level paired Student's $t$-tests and Wilcoxon signed-rank tests; none reached statistical significance ($p > 0.45$ across all tests), demonstrating that tuning yields statistically indistinguishable predictive performance. These models are officially classified as secondary sensitivity analyses and must not replace Model M1.

---

### Table 5. Predictive performance of single-tissue and multi-tissue transcriptomic feature extensions against the physiological benchmark.
**Caption**: Cross-validated out-of-fold performance for transcriptomic model configurations incorporating principal component representations from skeletal muscle and adipose tissue depots.  
**Headnote / Footnote**: All transcriptomic models (M2a through M4d) augment the baseline Model M1 predictors with the first two principal components (PCs) extracted from RNA-seq expression profiles within each respective tissue depot. Principal component transformations and scaling parameters were fitted strictly on training fold observations ($N=24$) and projected onto holdout test samples ($N=6$). SKMGN = gastrocnemius skeletal muscle (13,774 genes); SKMVL = vastus lateralis skeletal muscle (13,774 genes); WATSC = subcutaneous white adipose tissue (13,774 genes); BAT = brown adipose tissue (13,774 genes). Null reference represents an intercept-only baseline predicting the training-fold sample mean. Performance metrics denote mean $\pm$ standard deviation across 20 repeated 5-fold cross-validation runs. All transcriptomic additions yielded non-positive incremental $R^2$ ($\Delta R^2 \le 0$) and statistically significant error inflation relative to Model M1.

---

### Table 6. Formal inferential statistical tests comparing model generalization errors and transcriptomic extensions.
**Caption**: Animal-level paired hypothesis tests, non-parametric Wilcoxon tests, and Nadeau–Bengio corrected resampled $t$-tests evaluating predictive error differences between candidate model configurations and the Model M1 benchmark.  
**Headnote / Footnote**: Animal-level paired tests ($N=30$ pairs, degrees of freedom $\text{df} = 29$) evaluate individual mean squared error (MSE) and mean absolute error (MAE) differences across repeated out-of-fold predictions. The Nadeau–Bengio test corrects for inter-fold dependency induced by resampling across the 100 outer test folds ($J=5$ folds, $R=20$ repeats; test/train ratio $\rho = 6/24 = 0.25$; corrected variance multiplier $1/K + \rho/(1-\rho) = 1/100 + 0.3333 = 0.3433$, $\text{df} = 19$). Significance threshold is set at two-tailed $\alpha = 0.05$. Tests confirm that hyperparameter tuning fails to achieve statistically detectable superiority over Model M1 ($p = 0.4614$ for MSE; $p = 0.5778$ for MAE; $p = 0.1317$ for Nadeau–Bengio), whereas transcriptomic additions significantly degrade generalization ($p < 0.01$).

---

### Table 7. Analytical model conditioning diagnostics, multicollinearity evaluation, and feature-selection stability metrics.
**Caption**: Mathematical conditioning of the baseline design matrix, variance inflation factors, cross-validation resampling invariance, and high-dimensional feature selection stability.  
**Headnote / Footnote**: Condition numbers ($\kappa = \sigma_{\max} / \sigma_{\min}$) were computed via singular value decomposition of the design matrix $\mathbf{X} \in \mathbb{R}^{30 \times 5}$ including intercept, group dummies, sex, and standardized baseline; values $< 30$ confirm absence of collinearity. Variance Inflation Factors (VIF) measure predictor orthogonality; values $< 5.0$ establish uninflated coefficient variances. Feature-selection stability was evaluated across 25 training folds using ElasticNet ($\alpha=0.5, \ell_1 \text{ ratio}=0.7$) on gastrocnemius expression data; the mean pairwise Jaccard index ($0.1772 \pm 0.0815$) falls far below the stability benchmark ($>0.50$), with zero genes selected across all folds. Exploratory sex interaction was evaluated via unstandardized ordinary least squares with HC3 heteroskedasticity-consistent standard errors; significance does not survive Bonferroni family-wise correction ($\alpha = 0.0071$ across 7 interaction hypotheses).
