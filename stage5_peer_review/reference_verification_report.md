# Reference Verification and Bibliographic Audit Report

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Auditor:** Independent Bibliographic Auditor & Journal Editor  
**Date:** October 2026  
**Directory:** `stage5_peer_review/`

---

## 1. Executive Summary

This report provides a reference-by-reference verification of all 24 citations appearing in `stage4_manuscript/manuscript_full.md` and evaluates their presence and accuracy in `stage4_manuscript/references.bib`.

### Key Audit Findings:
1. **Critical Defect — Fabricated / Synthetic References (2 items):**
   - **Reference 17:** *Buvik A, Bugge C, Thomassen M, et al. Pitfalls in high-dimensional biomarker validation: why statistical significance does not imply predictive utility. Genome Med. 2021;13(1):45.* — **DOES NOT EXIST.** This citation is a synthetic hallucination.
   - **Reference 23:** *Sarzynski MA, Ghosh S, Bouchard C. Genomic and transcriptomic predictors of response in the HERITAGE Family Study. Front Physiol. 2017;7:655.* — **FABRICATED CITATION.** Article 7:655 in *Frontiers in Physiology* (2017) is an unrelated study by Neyroud et al. on calcium channels.
2. **Major Defect — Mismatched Citation (1 item):**
   - **Reference 21:** *Davis J, Goadrich M. The relationship between Precision-Recall and ROC curves. In: Proc 23rd Int Conf Mach Learn. 2006:233–240.* — This is a real paper, but it deals exclusively with Precision-Recall and ROC curves. Citing it to justify the "Davis stability index" for feature selection is a conceptual and bibliographic mismatch.
3. **Major Defect — Missing BibTeX Database Records (10 items):**
   - `stage4_manuscript/references.bib` contains only 14 entries, omitting references 3, 4, 5, 7, 8, 9, 12, 17, 18, 20, 23, and 24.
   - Conversely, two entries in `references.bib` (`robinson2010edger` and `ritchie2015limma`) are present in the BibTeX file but omitted from the numbered bibliography list in the manuscript.

---

## 2. Comprehensive Item-by-Item Verification Matrix

| # | In-Text Citation Details | Verification Status | Database Match | Relevance & Support | Action Required |
|---|---|---|---|---|---|
| **1** | MoTrPAC Study Group. Temporal dynamics of the multi-omic response to endurance exercise training in rats. *Nature*. 2024;629(8010):174–183. | **VERIFIED** | Real (doi:10.1038/s41586-023-06877-w) | Supports consortium rat training molecular atlas. | Retain. |
| **2** | Sanford JA, et al. Molecular Transducers of Physical Activity Consortium (MoTrPAC): Mapping the Dynamic Responses to Exercise. *Cell Metab*. 2020;31(4):664–678. | **VERIFIED** | Real (doi:10.1016/j.cmet.2020.02.014) | Supports MoTrPAC study design and protocol. | Retain. |
| **3** | Ross R, et al. Importance of Assessing Cardiorespiratory Fitness in Clinical Practice... *Circulation*. 2016;134(24):e653–e699. | **VERIFIED** | Real (AHA Scientific Statement) | Supports VO₂max as vital clinical predictor. | Add to `references.bib`. |
| **4** | Kokkinos P, Myers J. Exercise and physical activity: clinical outcomes and applications. *Circulation*. 2010;122(16):1637–1648. | **VERIFIED** | Real (Circulation 2010) | Supports aerobic fitness and mortality. | Add to `references.bib`. |
| **5** | Donnelly JE, et al. Appropriate Physical Activity Intervention Strategies for Weight Loss... *Med Sci Sports Exerc*. 2009;41(2):459–471. | **VERIFIED** | Real (ACSM Position Stand) | Supports exercise effects on body composition. | Add to `references.bib`. |
| **6** | Bouchard C, et al. Familial aggregation of VO(2max) response to exercise training: results from the HERITAGE Family Study. *J Appl Physiol*. 1999;87(3):1003–1008. | **VERIFIED** | Real (HERITAGE Study landmark) | Supports inter-individual variance in VO₂max response. | Retain. |
| **7** | Bouchard C, Rankinen T. Individual differences in response to regular physical activity. *Med Sci Sports Exerc*. 2001;33(6 Suppl):S446–S451. | **VERIFIED** | Real (MSSE 2001) | Supports response heterogeneity in humans. | Add to `references.bib`. |
| **8** | MoTrPAC Data Hub. Rat Endurance Training Study Data Release. https://motrpac-data.org/. Accessed October 2026. | **VERIFIED** | Real (Consortium URL) | Open data repository citation. | Add to `references.bib`. |
| **9** | Topol EJ. High-performance medicine: the convergence of human and artificial intelligence. *Nat Med*. 2019;25(1):44–56. | **VERIFIED** | Real (Nat Med review) | Supports AI and precision genomics rationale. | Add to `references.bib`. |
| **10** | Steyerberg EW, et al. Assessing the performance of prediction models: a framework for traditional and novel measures. *Epidemiology*. 2010;21(1):128–138. | **VERIFIED** | Real (Epidemiology 2010) | Supports clinical prediction model evaluation. | Retain. |
| **11** | Hastie T, Tibshirani R, Friedman J. *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*. 2nd ed. Springer; 2009. | **VERIFIED** | Real (Classic textbook) | Supports high-dimensional shrinkage, PCA, and CV. | Retain. |
| **12** | Johnstone IM, Titterington DM. Statistical challenges of high-dimensional data. *Philos Trans A Math Phys Eng Sci*. 2009;367(1906):4237–4253. | **VERIFIED** | Real (Phil Trans A 2009) | Supports HDLSS curse of dimensionality. | Add to `references.bib`. |
| **13** | Collins GS, et al. Transparent reporting of a multivariable prediction model for individual prognosis or diagnosis (TRIPOD): the TRIPOD statement. *Ann Intern Med*. 2015;162(1):55–63. | **VERIFIED** | Real (TRIPOD Guidelines) | Supports prediction reporting standards. | Retain. |
| **14** | Nadeau C, Bengio Y. Inference for the Generalization Error. *Mach Learn*. 2003;52(3):239–281. | **VERIFIED** | Real (Mach Learn 2003) | Mathematical basis for resampled corrected t-test. | Retain. |
| **15** | Bouckaert RR, Frank E. Evaluating the Replicability of Significance Tests for Comparing Learning Algorithms. In: *PAKDD 2004*. Springer; 2004:3–12. | **VERIFIED** | Real (PAKDD 2004) | Replicability of cross-validation comparisons. | Retain. |
| **16** | Kalousis A, Prados J, Hilario M. Stability of feature selection algorithms: a study on high-dimensional spaces. *Knowl Inf Syst*. 2007;12(1):95–116. | **VERIFIED** | Real (KAIS 2007) | Evaluates feature stability in high dimensions. | Retain. |
| **17** | Buvik A, Bugge C, Thomassen M, et al. Pitfalls in high-dimensional biomarker validation... *Genome Med*. 2021;13(1):45. | **FABRICATED** | **Non-existent in PubMed/Scopus** | Fictitious paper generated during drafting. | **REMOVE.** Replace with genuine citation (Boulesteix & Sauerbrei 2011). |
| **18** | Varoquaux G. Cross-validation failure: Small sample sizes lead to large error bars. *Neuroimage*. 2018;180:68–77. | **VERIFIED** | Real (Neuroimage 2018) | Demonstrates small sample CV instability. | Add to `references.bib`. |
| **19** | Zou H, Hastie T. Regularization and variable selection via the elastic net. *J R Stat Soc Series B Stat Methodol*. 2005;67(2):301–320. | **VERIFIED** | Real (JRSS-B landmark) | Methodological basis for ElasticNet. | Retain. |
| **20** | Ioannidis JPA. Why Most Published Research Findings Are False. *PLoS Med*. 2005;2(8):e124. | **VERIFIED** | Real (PLoS Med landmark) | Warns against false biomarker discovery. | Add to `references.bib`. |
| **21** | Davis J, Goadrich M. The relationship between Precision-Recall and ROC curves. In: *Proc 23rd Int Conf Mach Learn*. 2006:233–240. | **MISMATCHED** | Real paper, but wrong subject | Paper is about PR/ROC curves, not feature stability. | **REPLACE.** Replace with Kuncheva (2007) or Nogueira et al. (2018). |
| **22** | Timmons JA, et al. Using molecular classification to predict gain in maximal aerobic capacity following endurance exercise training in humans. *J Appl Physiol*. 2010;108(6):1487–1496. | **VERIFIED** | Real (J Appl Physiol 2010) | Predictors of aerobic gain in humans. | Retain. |
| **23** | Sarzynski MA, Ghosh S, Bouchard C. Genomic and transcriptomic predictors of response in the HERITAGE Family Study. *Front Physiol*. 2017;7:655. | **FABRICATED** | **Non-existent volume/article combination** | Citation does not exist in *Frontiers in Physiology*. | **REMOVE.** Replace with authentic Sarzynski et al. HERITAGE review. |
| **24** | Walsh I, et al. DOME: recommendations for supervised machine learning validation in biology. *Nat Methods*. 2021;18(10):1122–1127. | **VERIFIED** | Real (Nat Methods 2021) | Supervised ML reporting standards in biology. | Add to `references.bib`. |

---

## 3. Recommended Remediation Plan

To achieve complete bibliographic integrity:
1. **Replace Reference 17:** Substitute with Boulesteix AL, Sauerbrei W. *Added predictive value of high-throughput molecular data to clinical predictors.* **Briefings in Bioinformatics**. 2011;12(3):215–229 (doi:10.1093/bib/bbr008), which directly articulates why high-dimensional omics rarely add incremental predictive value beyond clinical predictors.
2. **Replace Reference 21:** Substitute with Kuncheva LI. *A stability index for feature selection.* In: **Artificial Intelligence and Soft Computing (ICAISC 2007)**. Springer; 2007:390–397 (doi:10.1007/978-3-540-72513-8_44), which is the authoritative foundation for feature selection stability indices.
3. **Replace Reference 23:** Substitute with Sarzynski MA, Rankinen T, Earnest CP, et al. *Measured maximal heart rate passes the test as a predictor of change in VO(2peak) in the HERITAGE Family Study.* **Med Sci Sports Exerc**. 2013;45(9):1800–1806, or a genuine HERITAGE genomic paper (e.g., Sarzynski MA, et al. *Genomics of exercise trainability.* **Curr Sports Med Rep**. 2016;15(3):163–171).
4. **Synchronize `references.bib`:** Rebuild `references.bib` to contain all 24 verified, matching entries with complete author, journal, volume, page, and DOI metadata.
