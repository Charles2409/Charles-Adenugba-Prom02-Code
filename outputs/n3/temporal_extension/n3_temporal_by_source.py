"""Results by FakeNewsNet source for the speed-of-spread extension (N3 Part 11, decision D21) and the matching
five-feature models, computed from the saved test predictions. 95% bootstrap intervals: 1,000 resamples within each
source, seed 42 (as n3_bootstrap_ci.py). Run from the folder outputs/n3; writes temporal_extension/n3_temporal_by_source.json."""
import json
import numpy as np
import pandas as pd
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score

FILES = {'hybrid_5': 'predictions/fnn_hybrid_test.csv', 'hybrid_6': 'temporal_extension/hybrid6_s{seed}_test.csv',
         'roberta': 'predictions/fnn_roberta_test.csv',
         'propagation_lr_5': 'predictions/fnn_propagation_lr_test.csv', 'propagation_lr_6': 'temporal_extension/propagation6_lr_test.csv',
         'propagation_rf_5': 'predictions/fnn_propagation_rf_test.csv', 'propagation_rf_6': 'temporal_extension/propagation6_rf_test.csv'}
seed = json.load(open('temporal_extension/temporal_extension_summary.json'))['best_seed_6']


def mets(y, p):
    yh = (p >= 0.5).astype(int)
    return dict(macro_f1=f1_score(y, yh, average='macro'), f1_mis=f1_score(y, yh, zero_division=0),
                precision_mis=precision_score(y, yh, zero_division=0), recall_mis=recall_score(y, yh, zero_division=0),
                auc_roc=roc_auc_score(y, p))


def boot(y, p, B=1000, s=42):
    rng = np.random.default_rng(s)
    out = []
    for _ in range(B):
        i = rng.integers(0, len(y), len(y))
        if len(np.unique(y[i])) == 2:
            out.append(mets(y[i], p[i]))
    o = pd.DataFrame(out)
    return o.quantile(0.025).to_dict(), o.quantile(0.975).to_dict()


res = {}
for tag, f in FILES.items():
    d = pd.read_csv(f.format(seed=seed))
    res[tag] = {}
    for src in ('all', 'gossipcop', 'politifact'):
        s = d if src == 'all' else d[d['source'] == src]
        y, p = s['label'].to_numpy(), s['prob'].to_numpy()
        lo, hi = boot(y, p)
        res[tag][src] = {'n': int(len(s)), 'point': mets(y, p), 'lo': lo, 'hi': hi}
json.dump(res, open('temporal_extension/n3_temporal_by_source.json', 'w'), indent=1, default=float)
for tag, r in res.items():
    print(f'{tag:18s}', ' | '.join(f"{src} AUC {v['point']['auc_roc']:.3f} ({v['lo']['auc_roc']:.3f}-{v['hi']['auc_roc']:.3f}) "
                                    f"rec {v['point']['recall_mis']:.3f}" for src, v in r.items()))
