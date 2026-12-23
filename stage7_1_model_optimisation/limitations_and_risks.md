# Stage 7.1 Limitations, Methodological Risks & Sample Constraints

## 1. High-Dimension, Low-Sample-Size (HDLSS) Structural Ceiling

1. **Fundamental Sample Boundary**:
   - The verified eligible cohort is strictly limited to $N = 30$ animals ($10$ sedentary controls, $10$ 4-week trained, $10$ 8-week trained; $15$ females, $15$ males).
   - In 5-fold cross-validation, each training partition contains only $N_{\text{train}} = 24$ animals, and each testing partition contains $N_{\text{test}} = 6$ animals.
   - For an outcome with residual variance $\sigma^2 \approx 18.5$ (RMSE $\sim 4.3$ mL/kg/min), individual biological fluctuations, non-linear exercise responsiveness, and measurement error in maximal oxygen uptake testing place a theoretical upper bound on out-of-fold explainable variance around $R^2 \approx 0.70 - 0.75$.
   - **Achieving out-of-fold $R^2 \ge 0.80$ on this cohort is mathematically and statistically infeasible without data leakage, metric distortion, or artificial sample trimming.**

2. **Transcriptomic Dimensionality & Generalization Degradation**:
   - Across the four profiled tissues (gastrocnemius `SKMGN`, vastus lateralis `SKMVL`, subcutaneous white adipose `WATSC`, and brown adipose `BAT`), over $15,000$ expressed genes were quantified per tissue ($> 60,000$ molecular features total).
   - Evaluating $p \gg N$ ($60,000 \gg 24$) in small cohorts introduces massive variance inflation.
   - When principal components (PCA 1–3) or direct ElasticNet gene features are added to baseline predictors, test-set prediction error substantially increases:
     - Baseline M1 OOF $R^2 = 0.688 \rightarrow$ SKMGN PCA2 $R^2 = 0.317$
     - Baseline M1 OOF $R^2 = 0.688 \rightarrow$ WATSC PCA2 $R^2 = 0.327$
     - Baseline M1 OOF $R^2 = 0.688 \rightarrow$ Multi-tissue PCA $R^2 = 0.187$
     - Baseline M1 OOF $R^2 = 0.688 \rightarrow$ Direct ElasticNet $R^2 = 0.362$
   - Only when Partial Least Squares (PLS) is tuned with aggressive shrinkage does performance recover to $R^2 = 0.688$, precisely because the algorithm zeroes out transcriptomic contributions and falls back to phenotypic terms.
   - **Conclusion**: Post-intervention multi-tissue transcriptomics cannot reliably improve out-of-sample prediction of physiological changes in $N = 30$ animals.

---

## 2. Risk of Cross-Validation Dredging & Optimism Bias

1. **Hyperparameter and Feature Dredging**:
   - Testing 31 model architectures and multiple feature subsets on the same 30 animals carries the risk of "CV overfitting" (selecting a model that happens to perform well by chance on the specific cross-validation splits).
   - To counteract this:
     - 20 independent repeated runs of 5-fold CV (100 total test evaluations) were averaged to prevent single-split anomalies.
     - Hyperparameter tuning for $\alpha$ and $\ell_1$-ratio was strictly isolated inside an inner 4-fold cross-validation loop on the training fold only, never touching the outer test fold.
   - Unpenalized OLS nominally reached $R^2 = 0.715$, but had wider fold-to-fold error variance ($\text{SD}_{R^2} = 0.027$) and poor calibration slope ($0.935$). Tuned Ridge ($\alpha = 0.1$) provides a more stable, generalizable architecture ($R^2 = 0.708 \pm 0.028$).

2. **Negative Association with Baseline $\text{VO}_{2\text{max}}$**:
   - Baseline $\text{VO}_{2\text{max}}$ has a large negative coefficient ($\beta^* \approx -4.86$).
   - In exercise physiology and clinical biostatistics, this represents a combination of:
     1. **Ceiling effect / physiological adaptation limits**: Animals with already high baseline aerobic capacity have less headroom for percentage improvement under endurance training.
     2. **Regression to the mean**: Animals testing unusually high on day 0 tend to test closer to the population average on follow-up due to test-retest measurement variance.
   - Models relying heavily on baseline values are prone to predicting large gains for lower-baseline animals, which must be clearly documented as an associative characteristic rather than a purely molecular mechanism.

---

## 3. Study Design & Data Provenance Constraints

1. **Terminal Post-Training Biopsies Only**:
   - All transcriptomic profiles in MoTrPAC adult rat cohort were harvested at sacrifice (terminal collection) after 4 or 8 weeks of training.
   - There are **no baseline biopsies** prior to exercise training.
   - Therefore, molecular models are measuring *post-training correlative molecular states*, NOT *pre-training predictive biomarkers*. True prospective prediction of trainability requires pre-exercise baseline biopsies.

2. **Strain and Phenotype Homogeneity**:
   - The animals are inbred Fischer 344 (F344/CDF) rats.
   - Inbred strains exhibit reduced genetic heterogeneity compared to outbred heterogeneous stocks (e.g., N/NIH heterogeneous stock rats) or human populations.
   - Physiological adaptations observed here cannot be directly extrapolated to human clinical cohorts without external outbred validation.
