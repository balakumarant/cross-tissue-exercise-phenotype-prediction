# Future Analysis Plan: Statistical & Machine Learning Protocol (Phase G)

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Status:** DRAFTED FOR NEXT STAGE (NO TRAINING PERFORMED IN STAGE 2)  
**Target Sample Size:** $N = 30$ rats (15 females, 15 males; 10 control, 10 4-week, 10 8-week)  

---

## 1. Study Framing and Epistemological Guardrails

### Crucial Methodological Reality
In the MoTrPAC rat endurance training study, all skeletal muscle and adipose tissues were collected **post-mortem at sacrifice** (approximately 48 hours after the final training bout). There were **no baseline tissue biopsies**.

Therefore:
- Any downstream model cannot be termed a "prospective baseline prediction" model.
- Models must be formulated and reported as **concurrent transcriptomic association models** that quantify the degree to which post-training molecular states reflect, correlate with, and explain individual variance in exercise-induced physiological adaptations ($\Delta \text{VO}_{2\text{max}}$ and $\Delta \text{\% Body Fat}$) beyond clinical/phenotypic covariates.

---

## 2. Model Architecture and Comparison Blocks

To evaluate the incremental value of single-tissue and paired-tissue transcriptomics, models will be evaluated in four nested tiers across both primary ($\Delta \text{VO}_{2\text{max}}$) and secondary ($\Delta \text{\% Body Fat}$) outcomes:

```
Tier 1 (M1): Phenotypic Covariates Only
  └── Predictors: Sex + Baseline Weight + Baseline Outcome Value (+ Training Group)

Tier 2 (M2): M1 + Skeletal Muscle Transcriptomics
  └── Variant M2a: M1 + Gastrocnemius (SKMGN)
  └── Variant M2b: M1 + Vastus Lateralis (SKMVL)

Tier 3 (M3): M1 + Adipose Tissue Transcriptomics
  └── Variant M3a: M1 + Subcutaneous White Adipose (WATSC)
  └── Variant M3b: M1 + Brown Adipose (BAT)

Tier 4 (M4): M1 + Paired Multi-Tissue Transcriptomics
  └── Variant M4a: M1 + SKMGN + WATSC
  └── Variant M4b: M1 + SKMVL + WATSC
  └── Variant M4c: M1 + SKMGN + BAT
  └── Variant M4d: M1 + SKMVL + BAT
```

### Scientific Justification of Tissue Combinations
1. **Hindlimb Locomotor Muscle (`SKMGN` vs `SKMVL`):**
   - Testing `SKMGN` and `SKMVL` separately tests whether fast-twitch sprint/running power muscle (`SKMGN`) or mixed oxidative stabilizing muscle (`SKMVL`) carries stronger transcriptional signatures of systemic VO₂max adaptation.
2. **Adipose Depot Specialization (`WATSC` vs `BAT`):**
   - White adipose (`WATSC`) captures systemic substrate mobilization, lipid buffering, and adipokine secretion.
   - Brown adipose (`BAT`) captures adaptive non-shivering thermogenesis and mitochondrial uncoupling activity.

---

## 3. Machine Learning Algorithms Tailored for Small $N$ ($N=30$)

Given that the feature space ($P \approx 13,700 - 32,800$ genes per tissue) vastly exceeds the sample size ($N=30$), highly flexible deep learning or unregularized non-linear estimators would suffer severe overfitting. The analytical framework will employ parsimonious, regularized linear and low-complexity ensemble architectures:

1. **Baseline / Benchmark Models:**
   - **Null Baseline:** Intercept-only predictor (predicts training-fold mean; $R^2 \equiv 0$).
   - **Ordinary Least Squares / Ridge Regression:** Linear model on M1 clinical covariates.
2. **Penalized Regularized Linear Models:**
   - **ElasticNet Regression:** Linear combination of $\ell_1$ (Lasso) and $\ell_2$ (Ridge) penalties. Handles high-dimensional multicollinearity while performing sparse feature selection.
   - **Lasso Regression:** Extreme sparse feature selection.
3. **Latent Component Projection:**
   - **Partial Least Squares Regression (PLSR):** Projects multi-thousand gene expression profiles into $K \in [1, 3]$ orthogonal latent components that maximize covariance with the physiological outcome.
4. **Constrained Tree Ensemble:**
   - **Regularized Random Forest / ExtraTrees:** Restricted max tree depth ($\le 2$), minimum samples per leaf ($\ge 5$), and severe sub-sampling to assess potential non-linear relationships without memorizing the 30 animals.

---

## 4. Cross-Validation and Data Leakage Prevention Strategy

With $N=30$, improper validation easily produces over-optimistic or spurious results. The validation scheme will enforce strict nesting:

### Resampling Strategy: Repeated Stratified K-Fold CV
- **Folds:** 5-fold cross-validation ($N_{\text{train}} = 24$, $N_{\text{test}} = 6$ per fold).
- **Stratification:** Folds will be balanced across both biological sex (3 females, 3 males per test fold) and training duration (2 controls, 2 4w, 2 8w per test fold).
- **Repetitions:** 50 independent random splits with differing random seeds (yielding 250 evaluation folds) to ensure stable point estimates and confidence intervals.

### Strict Leakage Prevention Rules
1. **Unsupervised Preprocessing Inside Folds:**
   - Feature scaling (StandardScaler/RobustScaler) must be fit *strictly* on training folds and applied to test folds.
2. **Supervised Feature Screening Inside Folds:**
   - Any univariate variance filtering, correlation screening, or mutual information ranking MUST occur strictly within the training fold.
   - Test fold outcomes must remain completely unseen.
3. **Hyperparameter Tuning via Nested CV:**
   - Inner 4-fold CV within each training fold to select ElasticNet $\alpha$ and $\ell_1$ ratio, or PLS component count.

---

## 5. Performance Metrics and Evaluation Criteria

Models will be scored on out-of-fold test samples using:
- **Root Mean Squared Error (RMSE):** In natural physiological units ($mL \cdot kg^{-1} \cdot min^{-1}$ for VO₂max; $\%$ for body fat).
- **Mean Absolute Error (MAE):** Robust linear error.
- **Out-of-Fold Coefficient of Determination ($R^2_{\text{pred}}$):**
  $$R^2_{\text{pred}} = 1 - \frac{\sum_{i=1}^N (y_i - \hat{y}_{i})^2}{\sum_{i=1}^N (y_i - \bar{y}_{\text{train}})^2}$$
- **Spearman Rank Correlation ($\rho_s$):** Non-parametric monotonic ranking of responder status.

---

## 6. Stability Assessment & Statistical Significance Testing

To rigorously answer whether omics models add genuine value beyond clinical covariates:

1. **Gene Selection Stability:**
   - Across repeated CV folds, calculate the **Jaccard Similarity Index** and **Kuncheva Index** for the subset of genes selected by ElasticNet/Lasso.
   - If feature overlap across folds is near zero, report lack of biomarker stability.
2. **Incremental Value Hypothesis Testing:**
   - Compare paired test-fold errors between M1 and M2, M1 and M3, and M1 and M4 using the **Nadeau-Bengio corrected resampled t-test** to account for non-independence of repeated CV splits.
3. **Empirical Permutation Testing (Negative Benchmark):**
   - Perform a 1,000-iteration permutation test where outcome labels ($y$) are randomly scrambled across animals while keeping gene expression matrices intact.
   - Empirical $p$-value = fraction of permuted models whose test $R^2$ exceeds the real model's $R^2$.
