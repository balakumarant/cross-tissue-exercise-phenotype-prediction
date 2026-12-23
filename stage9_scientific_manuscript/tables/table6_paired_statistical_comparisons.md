| Comparison Target | Statistical Test Formulation | Test Statistic | Degrees of Freedom | p-value | Significance Threshold | Inferential Conclusion |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Tuned Ridge (alpha=0.1) vs M1 | Animal-level paired t-test on MSE | t = -0.7464 | 29 | 0.4614 | alpha = 0.05 | Fail to reject H0; no statistically detectable error reduction |
| Tuned Ridge (alpha=0.1) vs M1 | Animal-level paired t-test on MAE | t = -0.5629 | 29 | 0.5778 | alpha = 0.05 | Fail to reject H0; no absolute error reduction |
| Tuned Ridge (alpha=0.1) vs M1 | Wilcoxon Signed-Rank Test on MSE | W = 198.0 | N/A (N=30 pairs) | 0.4901 | alpha = 0.05 | Fail to reject H0; non-parametric median difference null |
| Tuned Ridge (alpha=0.1) vs M1 | Wilcoxon Signed-Rank Test on MAE | W = 205.0 | N/A (N=30 pairs) | 0.5843 | alpha = 0.05 | Fail to reject H0; non-parametric absolute difference null |
| Tuned Ridge (alpha=0.1) vs M1 | Nadeau-Bengio Corrected Resampled t-test | t = -1.5752 | 19 | 0.1317 | alpha = 0.05 | Fail to reject H0; resampling correlation correction confirms null |
| FE5 Interaction Ridge (alpha=0.5) vs M1 | Animal-level paired t-test on MSE (Delta %BF) | t = -1.4380 | 29 | 0.1612 | alpha = 0.05 | Fail to reject H0; group x sex interaction lacks out-of-fold generalization |
| M2a SKMGN vs M1 | Nadeau-Bengio Corrected Resampled t-test | t = +3.07 | 99 | 0.0027 | alpha = 0.05 | Reject H0; gastrocnemius omics causes significant error increase |
| M3a WATSC vs M1 | Nadeau-Bengio Corrected Resampled t-test | t = +3.62 | 99 | 0.0005 | alpha = 0.05 | Reject H0; white fat omics causes significant error increase |
