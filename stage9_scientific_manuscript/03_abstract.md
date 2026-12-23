# Structured Abstract

**Manuscript Title**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Word Count**: 290 words  

---

**Background:**  
Endurance exercise induces widespread systemic adaptations in aerobic capacity and adiposity, yet the utility of post-intervention multi-tissue transcriptomics for predicting individual adaptation beyond standard physiological covariates remains unclear.

**Objective:**  
To determine whether terminal post-training transcriptomic profiles from skeletal muscle and adipose depots provide incremental out-of-fold predictive value for individual exercise adaptation beyond training duration, sex, and baseline physiological measurements.

**Methods:**  
We analyzed adult Fischer 344 rats from the Molecular Transducers of Physical Activity Consortium (MoTrPAC). Thirty animals with complete physiological follow-up across sedentary control, 4-week, and 8-week treadmill training ($n=10$ per group, 5 females/5 males) had paired RNA sequencing across four tissues: gastrocnemius, vastus lateralis, subcutaneous white adipose, and brown adipose. Primary outcomes were change in maximal oxygen consumption ($\Delta\text{VO}_{2\text{max}}$) and change in body fat percentage ($\Delta\%$ body fat). A physiological benchmark (Model M1; Ridge regression, $\alpha=1.0$) was evaluated via 20 repeated 5-fold stratified cross-validation runs (100 outer test folds) with training-fold-only preprocessing, against which transcriptomic principal components were compared.

**Results:**  
The physiological benchmark achieved robust out-of-fold generalization for $\Delta\text{VO}_{2\text{max}}$ (repeat-mean $\text{RMSE} = 4.4805 \pm 0.1335$ mL·kg⁻¹·min⁻¹, repeat-mean $R^2 = 0.6882 \pm 0.0187$; pooled $R^2 = 0.6918$) and $\Delta\%$ body fat (repeat-mean $\text{RMSE} = 1.6668 \pm 0.0381$ percentage points, repeat-mean $R^2 = 0.6393 \pm 0.0166$; pooled $R^2 = 0.6429$). Sensitivity analyses confirmed that hyperparameter tuning was statistically indistinguishable from benchmark performance (paired MSE $p = 0.4614$; paired MAE $p = 0.5778$). The tested terminal post-training transcriptomic feature representations did not demonstrate incremental out-of-fold predictive value beyond the physiological benchmark in this N=30 cohort.

**Conclusion:**  
Individual endurance adaptation in adult rats is strongly predicted by training exposure, sex, and baseline physiological states. High-dimensional post-training transcriptomic profiles reflect molecular exercise responses but do not enhance individual-level predictive precision in small-sample cohorts.
