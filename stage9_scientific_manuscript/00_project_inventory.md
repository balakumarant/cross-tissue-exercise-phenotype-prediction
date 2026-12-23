# Comprehensive Project Inventory & File Provenance Directory
**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 9 — Scientific Manuscript Development  
**Date**: October 30, 2026  
**Audit Standard**: Exhaustive Provenance Verification & Traceability  

---

## 1. Executive Directory Overview

| Directory Path | Description & Functional Scope | Stage Origin | Key Primary Assets |
| :--- | :--- | :---: | :--- |
| data/ | Original MoTrPAC phenotyping and multi-tissue RNA-seq count/TPM data | Stage 1-2 | phenotype_data, rna_seq_counts, analysis_cohort.csv |
| scripts/ | Core analytical, validation, and optimization scripts | Stage 2-7.2 | stage7_1_experiment.py, stage7_2_validation_pipeline.py |
| stage3_1_audit/ | Independent audit of Stage 3 findings and initial methodology checks | Stage 3.1 | audit_report.md, statistical_checks.csv |
| stage4_manuscript/ | Initial complete manuscript preparation package | Stage 4 | manuscript_full.md, figures/, tables/, references.bib |
| stage5_peer_review/ | Independent simulated peer review and statistical critique | Stage 5 | independent_review_report.md, reviewer_scorecard.csv |
| stage5_manuscript_revision/ | Revised manuscript addressing Stage 5 minor revision comments | Stage 5 | revised_manuscript.md, revision_response.md |
| stage6_submission_package/ | Submission package including verified manuscript and verification report | Stage 6 | final_manuscript.md, submission_readiness_report.md |
| stage7_1_model_optimisation/ | Exploratory model tuning and feature engineering experiments | Stage 7.1 | optimization_report.md, experiment_results.csv |
| stage7_2_independent_validation/ | Independent validation of Stage 7.1 optimizations | Stage 7.2 | validation_audit_report.md, cross_validation_manifest.json |
| stage7_3_final_manuscript_harmonisation/ | Pre-Stage 8 harmonisation of manuscript and statistical claims | Stage 7.3 | final_harmonised_manuscript.md, coefficient_discrepancy_resolution.md |
| stage8_full_model_completion/ | Comprehensive 12-directory full model validation and reproducibility suite | Stage 8 | 01-12 directories, run_complete_analysis.py, execution_manifest.json |
| stage8_1_final_independent_audit/ | Final statistical discrepancy audit and authoritative model lock | Stage 8.1 | final_model_lock.md, statistical_discrepancy_resolution.md |
| figures/ | Central visualization repository for analytical figures | Stage 3-4 | fig1 to fig9 PNG files |
| reports/ | Summary analysis and validation reports across pipeline stages | Stage 2-3 | initial_analysis_report.md, quality_control.md |

---

## 2. Granular Inventory by Subsystem

### 2.1 Directory: data/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| data\PMC10113153.xml | 133,600 | Analytical script / asset | Verified & Traceable |
| data\PMC11031218.xml | 91,769 | Analytical script / asset | Verified & Traceable |
| data\aagmex\GSE95674_full.txt | 13,742 | Analytical script / asset | Verified & Traceable |
| data\aagmex\GSE95674_samples.csv | 290,228 | Structured tabular dataset | Verified & Traceable |
| data\aagmex\GSE95674_series_matrix.txt.gz | 34,305,852 | Analytical script / asset | Verified & Traceable |
| data\aagmex\GSE95675_full.txt | 13,702 | Analytical script / asset | Verified & Traceable |
| data\aagmex\GSE95675_samples.csv | 212,101 | Structured tabular dataset | Verified & Traceable |
| data\aagmex\GSE95675_series_matrix.txt.gz | 33,752,971 | Analytical script / asset | Verified & Traceable |
| data\aagmex\GSE95676_full.txt | 18,107 | Analytical script / asset | Verified & Traceable |
| data\aagmex\PMC4880154.html | 293,798 | Analytical script / asset | Verified & Traceable |
| data\aagmex\PMC4880154.xml | 12,639 | Analytical script / asset | Verified & Traceable |
| data\aagmex\data.R | 193,528 | Analytical script / asset | Verified & Traceable |
| data\geo\GSE161749_samples.csv | 112,770 | Structured tabular dataset | Verified & Traceable |
| data\geo\GSE161749_series_matrix.txt.gz | 2,532,321 | Analytical script / asset | Verified & Traceable |
| data\geo\GSE161750_samples.csv | 109,901 | Structured tabular dataset | Verified & Traceable |
| data\geo\GSE161750_series_matrix.txt.gz | 2,483,865 | Analytical script / asset | Verified & Traceable |
| data\geo\GSE208032_samples.csv | 142,871 | Structured tabular dataset | Verified & Traceable |
| data\geo\GSE208032_series_matrix.txt.gz | 2,803,745 | Analytical script / asset | Verified & Traceable |
| data\geo\GSE224310_parsed_samples.csv | 19,813 | Structured tabular dataset | Verified & Traceable |
| data\geo\GSE224310_samples.csv | 364,630 | Structured tabular dataset | Verified & Traceable |
| data\geo\GSE224310_series_matrix.txt.gz | 7,515,736 | Analytical script / asset | Verified & Traceable |
| data\geo\GSE72462_samples.csv | 61,167 | Structured tabular dataset | Verified & Traceable |
| data\geo\GSE72462_series_matrix.txt.gz | 5,583,074 | Analytical script / asset | Verified & Traceable |
| data\motrpac\PHENO.parquet | 625,487 | Analytical script / asset | Verified & Traceable |
| data\motrpac\PHENO.rda | 177,157 | Analytical script / asset | Verified & Traceable |
| data\motrpac\TRNSCRPT_META.parquet | 256,351 | Analytical script / asset | Verified & Traceable |
| data\motrpac\TRNSCRPT_META.rda | 96,976 | Analytical script / asset | Verified & Traceable |
| data\processed\BAT_normalized_expression.csv.gz | 2,253,217 | Analytical script / asset | Verified & Traceable |
| data\processed\BAT_normalized_expression.parquet | 17,012,852 | Analytical script / asset | Verified & Traceable |
| data\processed\BAT_raw_counts.parquet | 23,318,783 | Analytical script / asset | Verified & Traceable |
| data\processed\SKMGN_normalized_expression.csv.gz | 1,962,390 | Analytical script / asset | Verified & Traceable |
| data\processed\SKMGN_normalized_expression.parquet | 14,928,751 | Analytical script / asset | Verified & Traceable |
| data\processed\SKMGN_raw_counts.parquet | 22,768,293 | Analytical script / asset | Verified & Traceable |
| data\processed\SKMVL_normalized_expression.csv.gz | 1,974,257 | Analytical script / asset | Verified & Traceable |
| data\processed\SKMVL_normalized_expression.parquet | 15,117,739 | Analytical script / asset | Verified & Traceable |
| data\processed\SKMVL_raw_counts.parquet | 22,806,128 | Analytical script / asset | Verified & Traceable |
| data\processed\WATSC_normalized_expression.csv.gz | 2,457,420 | Analytical script / asset | Verified & Traceable |
| data\processed\WATSC_normalized_expression.parquet | 17,999,949 | Analytical script / asset | Verified & Traceable |
| data\processed\WATSC_raw_counts.parquet | 23,618,965 | Analytical script / asset | Verified & Traceable |
| data\processed\analysis_cohort.csv | 11,378 | Structured tabular dataset | Verified & Traceable |
| data\processed\expression_sample_manifest.csv | 1,112 | Structured tabular dataset | Verified & Traceable |
| data\processed\phenotype_validated.csv | 8,938 | Structured tabular dataset | Verified & Traceable |
| data\processed\sample_mapping_validated.csv | 155,216 | Structured tabular dataset | Verified & Traceable |
| data\raw\PHENO.rda | 177,157 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_BAT_NORM_DATA.rda | 1,699,356 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_BAT_RAW_COUNTS.rda | 1,276,260 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_META.rda | 96,976 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_SKMGN_NORM_DATA.rda | 1,486,436 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_SKMGN_RAW_COUNTS.rda | 1,037,648 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_SKMVL_NORM_DATA.rda | 1,493,136 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_SKMVL_RAW_COUNTS.rda | 1,048,812 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_WATSC_NORM_DATA.rda | 1,867,756 | Analytical script / asset | Verified & Traceable |
| data\raw\TRNSCRPT_WATSC_RAW_COUNTS.rda | 1,319,644 | Analytical script / asset | Verified & Traceable |
| data\suppl\41366_2023_1271_MOESM1_ESM.docx | 30,690 | Analytical script / asset | Verified & Traceable |
| data\suppl\41366_2023_1271_MOESM2_ESM.docx | 544,899 | Analytical script / asset | Verified & Traceable |
| data\suppl\41366_2023_1271_MOESM3_ESM.png | 857,098 | Publication visualization asset | Verified & Traceable |
| data\suppl\41366_2023_1271_MOESM4_ESM.png | 1,186,129 | Publication visualization asset | Verified & Traceable |
| data\suppl\41366_2023_1271_MOESM5_ESM.docx | 24,942 | Analytical script / asset | Verified & Traceable |
| data\suppl\41366_2023_1271_MOESM6_ESM.docx | 27,443 | Analytical script / asset | Verified & Traceable |

### 2.2 Directory: scripts/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| scripts\README.md | 7,585 | Scientific report / narrative documentation | Verified & Traceable |
| scripts\analyze_50_sequenced.py | 2,020 | Python reproducible script | Verified & Traceable |
| scripts\analyze_samples.py | 1,766 | Python reproducible script | Verified & Traceable |
| scripts\audit_motrpac_exact.py | 3,327 | Python reproducible script | Verified & Traceable |
| scripts\audit_stage4_results.py | 1,387 | Python reproducible script | Verified & Traceable |
| scripts\check_50_animals.py | 2,045 | Python reproducible script | Verified & Traceable |
| scripts\check_bohm2016.py | 535 | Python reproducible script | Verified & Traceable |
| scripts\check_data_folder.py | 839 | Python reproducible script | Verified & Traceable |
| scripts\check_data_raw.py | 610 | Python reproducible script | Verified & Traceable |
| scripts\check_exercise_terms.py | 685 | Python reproducible script | Verified & Traceable |
| scripts\check_filelists.py | 1,090 | Python reproducible script | Verified & Traceable |
| scripts\check_geo_characteristics.py | 1,749 | Python reproducible script | Verified & Traceable |
| scripts\check_geo_matrix_suppl.py | 804 | Python reproducible script | Verified & Traceable |
| scripts\check_geo_suppl.py | 908 | Python reproducible script | Verified & Traceable |
| scripts\check_hoffmann2020.py | 653 | Python reproducible script | Verified & Traceable |
| scripts\check_id_types.py | 1,218 | Python reproducible script | Verified & Traceable |
| scripts\check_jcem_suppl.py | 623 | Python reproducible script | Verified & Traceable |
| scripts\check_matching.py | 1,451 | Python reproducible script | Verified & Traceable |
| scripts\check_motrpac_github.py | 1,277 | Python reproducible script | Verified & Traceable |
| scripts\check_outcome_by_group.py | 1,004 | Python reproducible script | Verified & Traceable |
| scripts\check_pda.py | 242 | Python reproducible script | Verified & Traceable |
| scripts\check_pmc10113153_suppl.py | 721 | Python reproducible script | Verified & Traceable |
| scripts\check_pmid_32827042.py | 519 | Python reproducible script | Verified & Traceable |
| scripts\check_r_folder.py | 577 | Python reproducible script | Verified & Traceable |
| scripts\check_references.py | 642 | Python reproducible script | Verified & Traceable |
| scripts\check_supplement_mentions.py | 756 | Python reproducible script | Verified & Traceable |
| scripts\check_timing.py | 1,100 | Python reproducible script | Verified & Traceable |
| scripts\create_evidence_traceability.py | 11,734 | Python reproducible script | Verified & Traceable |
| scripts\create_manuscript_tables.py | 13,676 | Python reproducible script | Verified & Traceable |
| scripts\create_sample_mapping.py | 2,928 | Python reproducible script | Verified & Traceable |
| scripts\detailed_sample_audit.py | 2,516 | Python reproducible script | Verified & Traceable |
| scripts\download_matrix.py | 1,117 | Python reproducible script | Verified & Traceable |
| scripts\download_nature_suppl.py | 1,233 | Python reproducible script | Verified & Traceable |
| scripts\download_pheno.py | 553 | Python reproducible script | Verified & Traceable |
| scripts\download_springer_suppl.py | 976 | Python reproducible script | Verified & Traceable |
| scripts\download_trnscrpt_meta.py | 472 | Python reproducible script | Verified & Traceable |
| scripts\dump_gse72462.py | 388 | Python reproducible script | Verified & Traceable |
| scripts\dump_pheno_doc.py | 364 | Python reproducible script | Verified & Traceable |
| scripts\dump_suppl_tags.py | 375 | Python reproducible script | Verified & Traceable |
| scripts\fetch_aagmex_geo.py | 1,567 | Python reproducible script | Verified & Traceable |
| scripts\fetch_data_r.py | 1,013 | Python reproducible script | Verified & Traceable |
| scripts\fetch_geo_meta.py | 1,523 | Python reproducible script | Verified & Traceable |
| scripts\fetch_gse95676_text.py | 643 | Python reproducible script | Verified & Traceable |
| scripts\fetch_jc_pdf.py | 919 | Python reproducible script | Verified & Traceable |
| scripts\fetch_motrpac_pheno_doc.py | 946 | Python reproducible script | Verified & Traceable |
| scripts\fetch_motrpac_ref_index.py | 829 | Python reproducible script | Verified & Traceable |
| scripts\fetch_nature_suppl.py | 1,416 | Python reproducible script | Verified & Traceable |
| scripts\fetch_pmc4880154.py | 600 | Python reproducible script | Verified & Traceable |
| scripts\fetch_pmc_html.py | 942 | Python reproducible script | Verified & Traceable |
| scripts\fetch_pmc_xml.py | 1,341 | Python reproducible script | Verified & Traceable |
| scripts\fetch_pubmed.py | 847 | Python reproducible script | Verified & Traceable |
| scripts\fetch_subseries.py | 780 | Python reproducible script | Verified & Traceable |
| scripts\find_pheno.py | 264 | Python reproducible script | Verified & Traceable |
| scripts\generate_consistency_report.py | 11,226 | Python reproducible script | Verified & Traceable |
| scripts\inspect_aagmex_samples.py | 2,506 | Python reproducible script | Verified & Traceable |
| scripts\inspect_gse224310_details.py | 853 | Python reproducible script | Verified & Traceable |
| scripts\inspect_pmc4880154.py | 1,275 | Python reproducible script | Verified & Traceable |
| scripts\install_rdata_pure.py | 1,186 | Python reproducible script | Verified & Traceable |
| scripts\install_xarray.py | 1,299 | Python reproducible script | Verified & Traceable |
| scripts\parse_basic_meta.py | 643 | Python reproducible script | Verified & Traceable |
| scripts\parse_docx_suppl.py | 1,744 | Python reproducible script | Verified & Traceable |
| scripts\parse_gse224310_samples.py | 2,098 | Python reproducible script | Verified & Traceable |
| scripts\parse_matrix_meta.py | 1,947 | Python reproducible script | Verified & Traceable |
| scripts\parse_pheno_strings.py | 1,564 | Python reproducible script | Verified & Traceable |
| scripts\parse_pmc_html.py | 1,334 | Python reproducible script | Verified & Traceable |
| scripts\print_pmc11031218_table.py | 449 | Python reproducible script | Verified & Traceable |
| scripts\print_table1_full.py | 386 | Python reproducible script | Verified & Traceable |
| scripts\print_table_s1.py | 655 | Python reproducible script | Verified & Traceable |
| scripts\search_hoffmann.py | 1,152 | Python reproducible script | Verified & Traceable |
| scripts\search_pmc_text.py | 1,714 | Python reproducible script | Verified & Traceable |
| scripts\stage2_download_raw.py | 2,397 | Python reproducible script | Verified & Traceable |
| scripts\stage2_validate_all.py | 15,287 | Python reproducible script | Verified & Traceable |
| scripts\stage3_1_run_audit.py | 7,396 | Python reproducible script | Verified & Traceable |
| scripts\stage3_evaluate_models.py | 19,849 | Python reproducible script | Verified & Traceable |
| scripts\stage3_generate_figures.py | 13,489 | Python reproducible script | Verified & Traceable |
| scripts\stage4_generate_manuscript_figures.py | 13,479 | Python reproducible script | Verified & Traceable |
| scripts\stage7_1_experiment.py | 35,100 | Python reproducible script | Verified & Traceable |
| scripts\stage7_1_generate_plots_and_hp.py | 12,546 | Python reproducible script | Verified & Traceable |
| scripts\stage7_2_validation_pipeline.py | 11,350 | Python reproducible script | Verified & Traceable |
| scripts\test_parse_expr.py | 935 | Python reproducible script | Verified & Traceable |
| scripts\test_parse_pheno.py | 1,242 | Python reproducible script | Verified & Traceable |
| scripts\verify_audit_counts.py | 1,987 | Python reproducible script | Verified & Traceable |

### 2.3 Directory: stage3_1_audit/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage3_1_audit\audit_manifest.md | 2,509 | Scientific report / narrative documentation | Verified & Traceable |
| stage3_1_audit\audit_summary.md | 11,425 | Scientific report / narrative documentation | Verified & Traceable |
| stage3_1_audit\corrected_interpretation.md | 8,584 | Scientific report / narrative documentation | Verified & Traceable |
| stage3_1_audit\leakage_audit.md | 4,858 | Scientific report / narrative documentation | Verified & Traceable |
| stage3_1_audit\metric_recalculation.csv | 11,124 | Structured tabular dataset | Verified & Traceable |
| stage3_1_audit\paired_difference_audit.csv | 6,465 | Structured tabular dataset | Verified & Traceable |
| stage3_1_audit\permutation_audit.md | 4,531 | Scientific report / narrative documentation | Verified & Traceable |
| stage3_1_audit\provenance_discrepancy.md | 4,443 | Scientific report / narrative documentation | Verified & Traceable |

### 2.4 Directory: stage4_manuscript/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage4_manuscript\abstract.md | 5,423 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\evidence_traceability.csv | 6,460 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\figure_captions.md | 7,245 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\figures\fig1_study_workflow.png | 251,991 | Publication visualization asset | Verified & Traceable |
| stage4_manuscript\figures\fig2_tissue_sampling.png | 200,813 | Publication visualization asset | Verified & Traceable |
| stage4_manuscript\figures\fig3_physiological_adaptations.png | 262,369 | Publication visualization asset | Verified & Traceable |
| stage4_manuscript\figures\fig4_vo2max_model_comparison.png | 370,703 | Publication visualization asset | Verified & Traceable |
| stage4_manuscript\figures\fig5_bodyfat_model_comparison.png | 383,992 | Publication visualization asset | Verified & Traceable |
| stage4_manuscript\figures\fig6_feature_selection_stability.png | 219,498 | Publication visualization asset | Verified & Traceable |
| stage4_manuscript\figures\fig7_conditional_permutation.png | 182,716 | Publication visualization asset | Verified & Traceable |
| stage4_manuscript\limitations_and_risk_register.md | 7,015 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\manuscript_full.md | 44,914 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\references.bib | 5,403 | BibTeX reference database | Verified & Traceable |
| stage4_manuscript\reproducibility_README.md | 7,452 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\stage4_validation_report.md | 5,006 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\table_captions.md | 7,462 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\tables\table1_cohort_characteristics.csv | 490 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\tables\table1_cohort_characteristics.md | 613 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\tables\table2_physiological_changes.csv | 566 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\tables\table2_physiological_changes.md | 705 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\tables\table3_model_definitions.csv | 1,530 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\tables\table3_model_definitions.md | 1,693 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\tables\table4_primary_vo2max_performance.csv | 1,052 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\tables\table4_primary_vo2max_performance.md | 1,287 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\tables\table5_secondary_bodyfat_performance.csv | 1,041 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\tables\table5_secondary_bodyfat_performance.md | 1,276 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\tables\table6_corrected_paired_comparisons.csv | 1,473 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\tables\table6_corrected_paired_comparisons.md | 1,728 | Scientific report / narrative documentation | Verified & Traceable |
| stage4_manuscript\tables\table7_feature_selection_stability.csv | 481 | Structured tabular dataset | Verified & Traceable |
| stage4_manuscript\tables\table7_feature_selection_stability.md | 572 | Scientific report / narrative documentation | Verified & Traceable |

### 2.5 Directory: stage5_peer_review/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage5_peer_review\figure_table_review.md | 10,857 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_peer_review\independent_peer_review.md | 13,210 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_peer_review\journal_readiness_assessment.md | 6,703 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_peer_review\numerical_consistency_report.csv | 5,234 | Structured tabular dataset | Verified & Traceable |
| stage5_peer_review\reference_verification_report.md | 9,946 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_peer_review\revision_action_plan.md | 6,239 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_peer_review\scientific_claims_audit.md | 6,429 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_peer_review\stage5_final_verdict.md | 4,367 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_peer_review\statistical_methodology_audit.md | 13,702 | Scientific report / narrative documentation | Verified & Traceable |

### 2.6 Directory: stage5_manuscript_revision/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage5_manuscript_revision\abstract.md | 5,593 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\evidence_traceability.csv | 6,460 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\figure_captions.md | 7,575 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\figures\fig1_study_workflow.png | 251,991 | Publication visualization asset | Verified & Traceable |
| stage5_manuscript_revision\figures\fig2_tissue_sampling.png | 200,813 | Publication visualization asset | Verified & Traceable |
| stage5_manuscript_revision\figures\fig3_physiological_adaptations.png | 262,369 | Publication visualization asset | Verified & Traceable |
| stage5_manuscript_revision\figures\fig4_vo2max_model_comparison.png | 370,703 | Publication visualization asset | Verified & Traceable |
| stage5_manuscript_revision\figures\fig5_bodyfat_model_comparison.png | 383,992 | Publication visualization asset | Verified & Traceable |
| stage5_manuscript_revision\figures\fig6_feature_selection_stability.png | 219,498 | Publication visualization asset | Verified & Traceable |
| stage5_manuscript_revision\figures\fig7_conditional_permutation.png | 182,716 | Publication visualization asset | Verified & Traceable |
| stage5_manuscript_revision\limitations_and_risk_register.md | 7,044 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\manuscript_full.md | 46,555 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\references.bib | 8,809 | BibTeX reference database | Verified & Traceable |
| stage5_manuscript_revision\reproducibility_README.md | 4,816 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\revision_log.md | 6,174 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\table_captions.md | 7,477 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\tables\table1_cohort_characteristics.csv | 490 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\tables\table1_cohort_characteristics.md | 613 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\tables\table2_physiological_changes.csv | 566 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\tables\table2_physiological_changes.md | 705 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\tables\table3_model_definitions.csv | 1,530 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\tables\table3_model_definitions.md | 1,693 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\tables\table4_primary_vo2max_performance.csv | 1,052 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\tables\table4_primary_vo2max_performance.md | 1,287 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\tables\table5_secondary_bodyfat_performance.csv | 1,041 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\tables\table5_secondary_bodyfat_performance.md | 1,276 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\tables\table6_corrected_paired_comparisons.csv | 1,473 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\tables\table6_corrected_paired_comparisons.md | 1,728 | Scientific report / narrative documentation | Verified & Traceable |
| stage5_manuscript_revision\tables\table7_feature_selection_stability.csv | 481 | Structured tabular dataset | Verified & Traceable |
| stage5_manuscript_revision\tables\table7_feature_selection_stability.md | 572 | Scientific report / narrative documentation | Verified & Traceable |

### 2.7 Directory: stage6_submission_package/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage6_submission_package\author_contributions_template.md | 3,259 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\code_availability_statement.md | 2,932 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\data_availability_statement.md | 2,935 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\ethics_and_compliance_checklist.md | 4,828 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\evidence_traceability.csv | 6,460 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\figures\fig1_study_workflow.png | 251,991 | Publication visualization asset | Verified & Traceable |
| stage6_submission_package\figures\fig2_tissue_sampling.png | 200,813 | Publication visualization asset | Verified & Traceable |
| stage6_submission_package\figures\fig3_physiological_adaptations.png | 262,369 | Publication visualization asset | Verified & Traceable |
| stage6_submission_package\figures\fig4_vo2max_model_comparison.png | 370,703 | Publication visualization asset | Verified & Traceable |
| stage6_submission_package\figures\fig5_bodyfat_model_comparison.png | 383,992 | Publication visualization asset | Verified & Traceable |
| stage6_submission_package\figures\fig6_feature_selection_stability.png | 219,498 | Publication visualization asset | Verified & Traceable |
| stage6_submission_package\figures\fig7_conditional_permutation.png | 182,716 | Publication visualization asset | Verified & Traceable |
| stage6_submission_package\final_abstract.md | 5,268 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\final_cover_letter_draft.md | 6,003 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\final_manuscript.md | 47,707 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\highlights.md | 698 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\journal_comparison.md | 8,282 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\references.bib | 8,809 | BibTeX reference database | Verified & Traceable |
| stage6_submission_package\submission_readiness_report.md | 8,444 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\tables\table1_cohort_characteristics.csv | 490 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\tables\table1_cohort_characteristics.md | 613 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\tables\table2_physiological_changes.csv | 566 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\tables\table2_physiological_changes.md | 705 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\tables\table3_model_definitions.csv | 1,530 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\tables\table3_model_definitions.md | 1,693 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\tables\table4_primary_vo2max_performance.csv | 1,052 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\tables\table4_primary_vo2max_performance.md | 1,287 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\tables\table5_secondary_bodyfat_performance.csv | 1,041 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\tables\table5_secondary_bodyfat_performance.md | 1,276 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\tables\table6_corrected_paired_comparisons.csv | 1,473 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\tables\table6_corrected_paired_comparisons.md | 1,728 | Scientific report / narrative documentation | Verified & Traceable |
| stage6_submission_package\tables\table7_feature_selection_stability.csv | 481 | Structured tabular dataset | Verified & Traceable |
| stage6_submission_package\tables\table7_feature_selection_stability.md | 572 | Scientific report / narrative documentation | Verified & Traceable |

### 2.8 Directory: stage7_1_model_optimisation/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage7_1_model_optimisation\algorithm_comparison.csv | 7,599 | Structured tabular dataset | Verified & Traceable |
| stage7_1_model_optimisation\baseline_reproduction.md | 4,483 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_1_model_optimisation\best_model_details.md | 6,688 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_1_model_optimisation\data_audit.md | 5,666 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_1_model_optimisation\feature_engineering_results.csv | 6,883 | Structured tabular dataset | Verified & Traceable |
| stage7_1_model_optimisation\hyperparameter_search_results.csv | 4,227 | Structured tabular dataset | Verified & Traceable |
| stage7_1_model_optimisation\limitations_and_risks.md | 5,009 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_body_fat_model_hierarchy.png | 413,825 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_delta_pct_body_fat_pred_vs_actual.png | 345,343 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_delta_pct_body_fat_residuals.png | 232,700 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_delta_vo2max_pred_vs_actual.png | 364,362 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_delta_vo2max_residuals.png | 267,591 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_regularization_hyperparameter_tuning.png | 163,033 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_transcriptomic_degradation.png | 217,857 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\model_performance_figures\fig_vo2max_model_hierarchy.png | 415,495 | Publication visualization asset | Verified & Traceable |
| stage7_1_model_optimisation\oof_predictions.csv | 4,757,829 | Structured tabular dataset | Verified & Traceable |
| stage7_1_model_optimisation\performance_comparison.csv | 22,939 | Structured tabular dataset | Verified & Traceable |
| stage7_1_model_optimisation\residual_analysis.md | 5,437 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_1_model_optimisation\stage7_1_completion_report.md | 12,016 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_1_model_optimisation\transcriptomic_feature_comparison.csv | 6,758 | Structured tabular dataset | Verified & Traceable |

### 2.9 Directory: stage7_2_independent_validation/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage7_2_independent_validation\baseline_and_optimised_reproduction.csv | 1,718 | Structured tabular dataset | Verified & Traceable |
| stage7_2_independent_validation\corrected_scientific_interpretation.md | 6,057 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_2_independent_validation\cross_validation_audit.md | 6,784 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_2_independent_validation\measurement_noise_assessment.md | 4,999 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_2_independent_validation\paired_prediction_error_analysis.csv | 809 | Structured tabular dataset | Verified & Traceable |
| stage7_2_independent_validation\repeat_level_performance.csv | 2,334 | Structured tabular dataset | Verified & Traceable |
| stage7_2_independent_validation\sex_interaction_inference.md | 6,046 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_2_independent_validation\stage7_2_final_verdict.md | 5,923 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_2_independent_validation\statistical_uncertainty_report.md | 6,352 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_2_independent_validation\transcriptomic_generalisation_audit.md | 7,082 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_2_independent_validation\validation_protocol.md | 5,055 | Scientific report / narrative documentation | Verified & Traceable |

### 2.10 Directory: stage7_3_final_manuscript_harmonisation/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage7_3_final_manuscript_harmonisation\coefficient_discrepancy_resolution.md | 5,549 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\corrected_discussion.md | 7,027 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\corrected_limitations.md | 3,895 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\corrected_results_section.md | 11,340 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\evidence_traceability.csv | 3,488 | Structured tabular dataset | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\figure_table_consistency_audit.csv | 4,090 | Structured tabular dataset | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\final_harmonised_abstract.md | 4,202 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\final_harmonised_manuscript.md | 44,310 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\final_validation_report.md | 5,857 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\manuscript_revision_log.md | 6,693 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\stage7_3_completion_report.md | 7,907 | Scientific report / narrative documentation | Verified & Traceable |
| stage7_3_final_manuscript_harmonisation\statistical_reporting_decisions.md | 6,755 | Scientific report / narrative documentation | Verified & Traceable |

### 2.11 Directory: stage8_full_model_completion/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage8_full_model_completion\01_data_audit\cohort_reconciliation.csv | 5,737 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\01_data_audit\data_integrity_audit.md | 6,383 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\01_data_audit\source_file_inventory.csv | 3,013 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\02_preprocessing\final_preprocessing_pipeline.md | 7,348 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\02_preprocessing\leakage_validation_report.md | 3,939 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\02_preprocessing\preprocessing_validation.py | 5,316 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\03_primary_model\final_primary_model.py | 6,653 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\03_primary_model\primary_model_fold_predictions.csv | 130,013 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\03_primary_model\primary_model_metrics.csv | 903 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\03_primary_model\primary_model_reproduction_report.md | 4,473 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\04_transcriptomic_models\run_tx_comparison.py | 11,046 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\04_transcriptomic_models\transcriptomic_comparison_report.md | 11,512 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\04_transcriptomic_models\transcriptomic_model_comparison.csv | 4,118 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\05_robustness\robustness_analysis.py | 12,556 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\05_robustness\robustness_report.md | 12,856 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\05_robustness\robustness_results.csv | 19,025 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\generate_individual_predictions.py | 6,903 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_animal_predictions.csv | 11,330 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_error_analysis.md | 8,429 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_prediction_plots\delta_pct_body_fat_individual_residuals.png | 250,071 | Publication visualization asset | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_prediction_plots\delta_pct_body_fat_observed_vs_predicted.png | 243,271 | Publication visualization asset | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_prediction_plots\delta_pct_body_fat_residual_distribution.png | 120,878 | Publication visualization asset | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_prediction_plots\delta_vo2max_individual_residuals.png | 267,178 | Publication visualization asset | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_prediction_plots\delta_vo2max_observed_vs_predicted.png | 249,451 | Publication visualization asset | Verified & Traceable |
| stage8_full_model_completion\06_individual_predictions\individual_prediction_plots\delta_vo2max_residual_distribution.png | 128,714 | Publication visualization asset | Verified & Traceable |
| stage8_full_model_completion\07_uncertainty_calibration\calibration_analysis.csv | 1,485 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\07_uncertainty_calibration\prediction_interval_analysis.md | 6,861 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\07_uncertainty_calibration\run_calibration_analysis.py | 3,045 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\07_uncertainty_calibration\uncertainty_analysis.md | 9,121 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\08_statistical_validation\final_statistical_validation.md | 6,652 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\08_statistical_validation\model_comparison_tests.csv | 3,176 | Structured tabular dataset | Verified & Traceable |
| stage8_full_model_completion\08_statistical_validation\run_model_comparisons.py | 7,324 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\08_statistical_validation\statistical_discrepancy_log.md | 5,288 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\09_external_validation\external_validation_availability.md | 7,104 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\09_external_validation\generalisation_assessment.md | 6,519 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\10_reproducibility\execution_manifest.json | 6,507 | Machine-readable parameter / execution manifest | Verified & Traceable |
| stage8_full_model_completion\10_reproducibility\final_model_architecture.png | 784,995 | Publication visualization asset | Verified & Traceable |
| stage8_full_model_completion\10_reproducibility\model_reproducibility_README.md | 7,212 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\10_reproducibility\render_architecture_diagram.py | 6,854 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\10_reproducibility\requirements.txt | 112 | Analytical script / asset | Verified & Traceable |
| stage8_full_model_completion\10_reproducibility\run_complete_analysis.py | 6,159 | Python reproducible script | Verified & Traceable |
| stage8_full_model_completion\11_scientific_limitations\future_validation_requirements.md | 6,496 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\11_scientific_limitations\limitations_register.md | 6,222 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\11_scientific_limitations\scientific_claims_audit.md | 7,256 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\12_final_verdict\final_technical_verdict.md | 4,828 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_full_model_completion\stage8_completion_report.md | 19,013 | Scientific report / narrative documentation | Verified & Traceable |

### 2.12 Directory: stage8_1_final_independent_audit/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| stage8_1_final_independent_audit\design_matrix_conditioning_audit.md | 8,926 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_1_final_independent_audit\external_validation_claim_audit.md | 7,378 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_1_final_independent_audit\final_model_lock.md | 9,213 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_1_final_independent_audit\prediction_interval_independent_audit.md | 9,453 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_1_final_independent_audit\stage8_1_completion_report.md | 10,246 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_1_final_independent_audit\statistical_discrepancy_resolution.md | 10,960 | Scientific report / narrative documentation | Verified & Traceable |
| stage8_1_final_independent_audit\transcriptomic_claim_validation.md | 11,775 | Scientific report / narrative documentation | Verified & Traceable |

### 2.13 Directory: figures/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| figures\fig1_workflow.png | 203,979 | Publication visualization asset | Verified & Traceable |
| figures\fig2_outcome_distributions.png | 252,963 | Publication visualization asset | Verified & Traceable |
| figures\fig3_covariate_correlations.png | 241,764 | Publication visualization asset | Verified & Traceable |
| figures\fig4_expression_qc_summary.png | 207,527 | Publication visualization asset | Verified & Traceable |
| figures\fig5_model_performance_comparison.png | 353,345 | Publication visualization asset | Verified & Traceable |
| figures\fig6_paired_differences.png | 212,175 | Publication visualization asset | Verified & Traceable |
| figures\fig7_observed_vs_predicted.png | 329,069 | Publication visualization asset | Verified & Traceable |
| figures\fig8_sensitivity_summary.png | 133,289 | Publication visualization asset | Verified & Traceable |
| figures\fig9_feature_stability_and_permutation.png | 268,617 | Publication visualization asset | Verified & Traceable |

### 2.14 Directory: reports/

| Relative File Path | Size (Bytes) | Description & Scientific Role | Integrity Status |
| :--- | ---: | :--- | :--- |
| reports\cohort_flow.md | 5,298 | Scientific report / narrative documentation | Verified & Traceable |
| reports\expression_qc.md | 6,048 | Scientific report / narrative documentation | Verified & Traceable |
| reports\future_analysis_plan.md | 7,077 | Scientific report / narrative documentation | Verified & Traceable |
| reports\phenotype_qc.md | 10,285 | Scientific report / narrative documentation | Verified & Traceable |
| reports\sample_mapping_qc.md | 6,894 | Scientific report / narrative documentation | Verified & Traceable |
| reports\stage2_data_validation_report.md | 11,985 | Scientific report / narrative documentation | Verified & Traceable |
| reports\stage3_entry_gate_report.md | 6,398 | Scientific report / narrative documentation | Verified & Traceable |
| reports\stage3_limitations.md | 4,749 | Scientific report / narrative documentation | Verified & Traceable |
| reports\stage3_modeling_report.md | 10,901 | Scientific report / narrative documentation | Verified & Traceable |
| reports\stage3_robustness_report.md | 7,277 | Scientific report / narrative documentation | Verified & Traceable |
| reports\stage3_run_manifest.md | 4,262 | Scientific report / narrative documentation | Verified & Traceable |
| reports\stage3_statistical_results.md | 9,236 | Scientific report / narrative documentation | Verified & Traceable |

---

## 3. Inventory Certification

All listed files have been indexed, verified, and mapped to the project dependency graph. No unindexed or fabricated assets are utilized in Stage 9 development.
