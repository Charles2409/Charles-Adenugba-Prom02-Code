# Code-freeze re-run (decision D22): comparison with the outputs saved on 28/12/2026

Baseline: _before_codefreeze_2026-12-28/ and codefreeze_baseline_md5.txt

## N1 (PC, VS Code, finished 28/12/2026 19:17)
- outputs/n1_upfd_graph_index.csv: identical (same MD5)
- logs/n1_library_versions.json: identical (same MD5)

## N2 (PC, VS Code, finished 28/12/2026 19:38)
- data_processed/fnn_linked.csv, truthseeker.csv, liar2_test.csv: identical (same MD5)
- logs/n2_summary.json, n2_library_versions.json: identical (same MD5)
- outputs/figures/n2_cascade_feature_correlations.png, n2_cascade_features_boxplots.png: identical (same MD5)
- data_processed/fnn_temporal.csv (Part 7): same header and all 5,505 rows identical; only the line endings differ (Windows CRLF now, LF before), so the MD5 differs
- logs/n2_temporal_summary.json (Part 7): same JSON content; line endings only
- logs/d08_truthseeker_coding_scheme.json: only "fixed_on" changes (25/11/2026 -> 28/12/2026), the run date
- logs/preprocessing_decisions_log.csv: differs only by the D22 row added before the re-run

Result: N1 and N2 reproduce the saved outputs. The data_processed files N3 uses on Google Drive have the same content, so nothing needs re-uploading.

## N3 (Colab, Tesla T4), started 28/12/2026 19:16
- Old Drive outputs kept as MyDrive/PROM02/outputs_before_codefreeze
- Part 1 counts match N2: 5,505 FakeNewsNet items (3,853 / 826 / 826) and 129,329 TruthSeeker2023 tweets
- First run fnn_roberta_text_weighted_lr2e-05_bs16_s42: val macro F1 0.7844, epoch 1 of 2 (original 0.78438, epoch 1 of 2)

## N3 progress check, 28/12/2026 22:41 (read from Google Drive)
FakeNewsNet, Parts 2 to 5 (finished 21:05): identical to the originals
- Selected configurations: same settings, seeds and mean validation macro F1 to all printed digits
  (BERT 0.785240, RoBERTa 0.818076, hybrid 0.829046 with cascade layer 64 and seed 42)
- DeLong test, hybrid minus RoBERTa: AUC 0.897738 vs 0.862116, difference 0.035621,
  95% CI 0.023554 to 0.047688, z 5.786, p 7.21e-09: identical to the original file

TruthSeeker2023, Part 6 (started about 21:05): 4 of 24 runs done by 22:24
- truthseeker_roberta_text_weighted_lr2e-05_bs32_s42: val macro F1 0.7880 (best epoch 2 of 3);
  original 0.7979 (best epoch 1 of 2). Difference 0.0099; the training path differs from epoch 1
  (epoch-1 training loss 0.2985 vs 0.2978). Same library versions as before (torch 2.14.1, transformers 5.24.1).
- Not yet decided under D22: that depends on the selected TruthSeeker2023 configurations and the test results.

## N3 finished, 29/12/2026 08:04 (read from Google Drive; runtime then disconnected)
Compute units: 48.77 left after N3 (66.84 before).

Identical to the originals (all printed digits):
- Part 2 reference models, Parts 3 to 5 FakeNewsNet selection, test results and DeLong test (see above)
- Part 7 LIAR2 (fnn_roberta): macro F1 0.574772, AUC-ROC 0.613424, TP 605, FP 256, TN 717, FN 718;
  without half-true: macro F1 0.542293, AUC-ROC 0.608548
- Part 10 dropout check: all nine mean validation macro F1 values identical; no higher rate meets the D20 rule
- Part 11 speed-of-spread extension: decision rule identical (5 features 0.829046, 6 features 0.819909,
  difference -0.009136, threshold 0.013357, rule not met); best six-feature seed 2026

Changed: TruthSeeker2023 (Part 6)
| Model | Selected configuration (original -> re-run) | Mean val macro F1 |
|---|---|---|
| BERT | lr 2e-5, batch 32, oversample, seed 123 -> unchanged | 0.7925 -> 0.7972 |
| RoBERTa | lr 2e-5, batch 32, weighted, seed 123 -> lr 3e-5, batch 32, oversample, seed 42 | 0.7965 -> 0.8005 |

Test set (n = 20,459), original -> re-run:
| Metric | BERT | RoBERTa |
|---|---|---|
| Accuracy | 0.7516 -> 0.7484 | 0.7276 -> 0.7185 |
| Precision (mis) | 0.7209 -> 0.7203 | 0.7357 -> 0.7151 |
| Recall (mis) | 0.7921 -> 0.7831 | 0.6800 -> 0.6930 |
| F1 (mis) | 0.7548 -> 0.7504 | 0.7068 -> 0.7039 |
| Macro F1 | 0.7515 -> 0.7484 | 0.7262 -> 0.7178 |
| AUC-ROC | 0.8142 -> 0.8128 | 0.8064 -> 0.7930 |
| Average precision | 0.7828 -> 0.7782 | 0.7958 -> 0.7477 |

D22 outcome: the TruthSeeker2023 RoBERTa configuration changed and several of its test metrics differ by more
than 0.01, so under D22 the re-run TruthSeeker2023 results replace the originals and the differences are reported
in Section 4.4.1. Everything that depends on the TruthSeeker2023 predictions (N5 fairness audit, Part 9
TruthSeeker2023 learning curves) must be taken from the re-run. The FakeNewsNet and LIAR2 results stand unchanged.

## N4 (Colab, Tesla T4), finished 29/12/2026 09:07; runtime disconnected 11:16
Identical to the originals (all printed digits):
- shap_importance.csv: text vector 2.424086 (85.09% of total), mean branching 0.152004, maximum breadth 0.103251,
  size 0.088111, structural virality 0.060824, depth 0.020416; same ranks
- lime_stability_summary.csv: all 32 headlines Spearman mean 0.982004, median 0.982727, minimum 0.933333;
  top-five overlap mean 0.969375; same values for the PolitiFact, GossipCop, correct and incorrect subsets
Compute units left after N4: 46.8.

## Moving the re-run results to the PC, 29/12/2026 11:17-11:30
- Downloaded MyDrive/PROM02/outputs/n3 without the models folder (drive-download-20261229T111651Z-1-001.zip, 1.7 MB, 218 files)
- Old PC folders moved, not deleted: outputs/n3 -> outputs_before_codefreeze/n3 (with models and archive), outputs/n5 -> outputs_before_codefreeze/n5
- New results unpacked into outputs/n3
- File-by-file check against the old outputs/n3 (ignoring run times): every FakeNewsNet, LIAR2, dropout-check and
  Part 11 file has the same content (reference-model probabilities differ by at most 4e-15; the FakeNewsNet learning
  curves gain only a "dropout": 0.1 field added in version 3). Only the TruthSeeker2023 runs, predictions, final models,
  learning curves and the summaries that include them differ.
- n3_bootstrap_ci.py re-run in outputs/n3 (PC Linux VM: numpy 2.2.6, pandas 2.3.3, scikit-learn 1.7.2): FakeNewsNet and
  LIAR2 intervals identical to the old file, which confirms the environment; TruthSeeker2023 intervals (statements resampled):
  BERT macro F1 0.752 (0.685-0.810) -> 0.748 (0.685-0.803); AUC 0.814 (0.745-0.875) -> 0.813 (0.745-0.871)
  RoBERTa macro F1 0.726 (0.643-0.798) -> 0.718 (0.642-0.782); AUC 0.806 (0.728-0.869) -> 0.793 (0.719-0.858);
  average precision 0.796 (0.681-0.877) -> 0.748 (0.626-0.852)
  Every re-run point estimate lies inside the original 95% interval.
- temporal_extension/n3_temporal_by_source.json copied from the old folder: its inputs (hybrid6 and propagation6
  test predictions) are byte-identical (propagation6 RF probabilities differ by at most 2e-16).

## N5 (PC, VS Code), finished 29/12/2026 11:34
Same content as the old outputs/n5 (only line endings differ, CRLF now):
- fairness_fakenewsnet.csv, fakenewsnet_by_source_auc.csv, liar2_by_subject.csv, and the three FakeNewsNet rows of fairness_f1_gaps.csv
Changed (they use the TruthSeeker2023 predictions):
- fairness_truthseeker.csv, fairness_truthseeker_majority_only.csv, fairness_f1_gaps.csv (TruthSeeker2023 rows),
  fairness_f1_gaps_majority_only.csv, truthseeker_majority_sensitivity.csv, n5_summary.json, both figures

F1 gaps, TruthSeeker2023 (all tweets), original -> re-run; 95% CI of the gap in brackets:
| Model | Grouping | Highest vs lowest group | Gap |
|---|---|---|---|
| BERT | politician | mentions 0.830 vs none 0.693 -> 0.813 vs 0.700 | 0.136 (-0.037 to 0.318) -> 0.113 (-0.064 to 0.288) |
| BERT | topic | elections 0.917 vs economy 0.592 -> 0.915 vs 0.596 | 0.325 (-0.118 to 0.768) -> 0.319 (-0.107 to 0.782) |
| RoBERTa | politician | mentions 0.731 vs none 0.689 -> 0.773 vs 0.648 | 0.043 (-0.174 to 0.245) -> 0.125 (-0.067 to 0.314) |
| RoBERTa | topic | elections 0.903 vs economy 0.564 -> elections 0.899 vs other 0.617 | 0.338 (-0.127 to 0.860) -> 0.282 (-0.224 to 0.449) |
No gap is flagged as a disparity before or after (every 95% interval includes zero).
Majority-label-only sensitivity (D10): same pattern; RoBERTa politician gap 0.034 -> 0.120, topic lowest group economy -> other.
Without no-majority tweets: BERT macro F1 0.760 -> 0.757, AUC 0.824 -> 0.822; RoBERTa macro F1 0.732 -> 0.724, AUC 0.815 -> 0.802.

## Dissertation and decisions log updated, 29/12/2026
- Decisions log: D22 outcome appended (backup logs/preprocessing_decisions_log_before_d22_outcome.csv); copy in Upload_to_Google_Drive/PROM02/logs
- PROM02_Dissertation_v20_template_15k.docx (+ _CHANGES_IN_RED), built from "Adenugba Charles Project.docx" (the user's edits of 28/12/2026 kept):
  Table 4.3, Table 4.8 (TruthSeeker2023 rows), Tables F.10 and F.15, the TruthSeeker2023 numbers in Sections 4.4.1, 4.4.3, 4.4.4,
  4.7.2, 4.7.3, 5.3.1, 5.3.3, 6.1.1 and Table 5.2, "remains outstanding" wording in 5.2 and 5.5.1, D01-D22, a new paragraph on the
  re-run in 4.4.1, Figures 4.5 and 4.8 replaced
- Figure 4.8 uses outputs/n5/figures/n5_fairness_f1_by_group_dissertation.png: the same plotting code as N5 Part 6 and the
  re-run fairness_truthseeker.csv / fairness_fakenewsnet.csv, rendered with the Inter font of the earlier figure (the PC render
  uses a different font and cuts off the third panel title)
