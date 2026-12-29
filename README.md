# Detecting Misinformation on Social Media Using Explainable AI: A Hybrid NLP and Network Propagation Approach

Code and results for the MSc Data Science dissertation (PROM02), University of Sunderland, by Charles Olumide Adenugba.
Appendix C of the dissertation lists every notebook and script; Appendix B lists the decisions D01 to D22.

## What is in this folder

| Item | Contents |
|---|---|
| `N1_data_inspection.ipynb` | Data inspection checks (Objective 1) |
| `N2_preprocessing_features.ipynb` | Cleaning, cascade features, partitions, exploratory analysis, speed of spread (Objectives 1, 2 and 4) |
| `N3_model_training.ipynb` | Reference models, BERT, RoBERTa and the hybrid model, test evaluation, DeLong test, TruthSeeker2023 models, LIAR2, learning curves, dropout check, speed-of-spread extension (Objectives 3 and 4) |
| `N4_explainability.ipynb` | SHAP and LIME explanations and their stability (Objective 5) |
| `N5_fairness_generalisation.ipynb` | Fairness audit and LIAR2 generalisation analysis (Objectives 6 and 7) |
| `logs/` | Decisions log (`preprocessing_decisions_log.csv`), N1 and N2 summaries, library versions, the TruthSeeker2023 coding scheme (D08) and the short-headline review file (D04) |
| `outputs/` | Results tables, JSON summaries, predictions and figures written by the notebooks (`n3/`, `n4/`, `n5/`, `figures/`) |
| `outputs/n3/n3_bootstrap_ci.py`, `outputs/n3/temporal_extension/n3_temporal_by_source.py`, `outputs/n4/n4_shap_decomposition.py` | Scripts that compute bootstrap intervals and summaries from the saved outputs |
| `outputs/n3/runs.zip` | The 138 model-selection runs, one JSON file each (unzip into `outputs/n3/` before re-running N3, which skips the runs it finds there) |
| `requirements.txt` | Packages for the PC environment (N1, N2 and N5) |
| `codefreeze_rerun_comparison.md` | Comparison of the code-freeze re-run with the earlier outputs (D22) |

## Data (not included)

The raw datasets are not redistributed. Download them from their official sources and place them in a folder `Dataset/` next to the notebooks:

| Dataset | Source | File(s) expected in `Dataset/` |
|---|---|---|
| FakeNewsNet | https://github.com/KaiDMML/FakeNewsNet | `FakeNewsNet-master.zip` |
| UPFD mapping files | https://github.com/safe-graph/GNN-FakeNews | `GNN-FakeNews-main.zip` (N1 downloads the UPFD graphs themselves with PyTorch Geometric into `Dataset/UPFD/`) |
| TruthSeeker2023 | https://www.unb.ca/cic/datasets/truthseeker-2023.html (download by hand) | `TruthSeeke 2024.zip`, containing `TruthSeeker2023/Truth_Seeker_Model_Dataset.csv` and `TruthSeeker2023/Features_For_Traditional_ML_Techniques.csv` |
| LIAR2 | https://huggingface.co/datasets/chengxuphd/liar2 | `LIAR2/train.csv`, `LIAR2/valid.csv`, `LIAR2/test.csv` |

Also not included: the processed datasets (`data_processed/`, which contain headline and tweet text), the UPFD files (which contain Twitter user IDs) and the trained model files (about 1.1 GB). The processed datasets are re-created by N2 and the models by N3.

## How to run

Run the notebooks in the order N1, N2, N3, N4, N5.

1. **N1 and N2 (PC, CPU).** Create a Python environment from `requirements.txt`, open the notebooks from this folder and click Run All. Both notebooks use the folder named by the environment variable `PROM02_BASE`, or `C:\Users\Adenu\Desktop\Project` if it is not set, so set `PROM02_BASE` to this folder on another computer.
2. **N3 and N4 (Google Colab, T4 GPU).** Copy `data_processed/` (from N2) and `logs/` to `MyDrive/PROM02/` on Google Drive, open the notebooks in Colab, choose Runtime > Change runtime type > T4 GPU and run all cells. N3 writes `MyDrive/PROM02/outputs/n3/` and skips any training run that has already finished, so it can be restarted if Colab disconnects; model selection took about 10.6 GPU hours. N4 reads the final hybrid model from `outputs/n3/models/`. Both notebooks install any missing packages themselves.
3. **N5 (PC, no GPU).** Needs `outputs/n3/predictions/` in this folder.
4. **Scripts.** Run `n3_bootstrap_ci.py` and `temporal_extension/n3_temporal_by_source.py` from `outputs/n3/`, and `n4_shap_decomposition.py` from `outputs/n4/`.

## Code freeze (D22)

All notebooks were re-executed on 28 and 29 December 2026 and every output was compared with the saved copy (`codefreeze_rerun_comparison.md`). The FakeNewsNet, LIAR2, explanation, dropout-check and speed-of-spread results were reproduced exactly; the TruthSeeker2023 RoBERTa selection changed, so the TruthSeeker2023 results come from the re-run (Section 4.4.1 of the dissertation).

- `outputs/n3/` and `outputs/n5/` are from the re-run.
- `outputs/n4/` is from the original N4 run (11 December 2026); the re-run reproduced its SHAP importance and LIME stability results exactly.
- All five notebooks are saved with the outputs of the re-run: N1, N2 and N5 as run on the PC, and N3 and N4 as run in Colab (downloaded from Google Drive on 29 December 2026). The decomposition of the hybrid model's output in Section 4.6 is computed by `outputs/n4/n4_shap_decomposition.py`, not by N4.
- `outputs/n5/figures/n5_fairness_f1_by_group_dissertation.png` is Figure 4.8 of the dissertation: the same plotting code and data as `n5_fairness_f1_by_group.png`, drawn with a different font.

## Table numbers in the notebooks

The notebook text was written against the Chapter 3 draft, so it refers to earlier table numbers: Table 3.3 is now Table F.3, Table 3.4 is Table 3.2, Table 3.5 is Table F.4, Table 3.7 is Table F.5 and Table 3.8 is Table 3.3; in code comments, Table 4.3 (N3) is now Table F.8, and Tables 4.4 and 4.8 (N5) are now Tables F.9 and 4.3.

## Privacy

Twitter user IDs are used only inside N1 and N2 to locate news nodes and timestamps, and are never printed or saved. Before publication, every file and notebook output in this folder was checked for TruthSeeker2023 tweet text and for long numeric IDs; none were found.
