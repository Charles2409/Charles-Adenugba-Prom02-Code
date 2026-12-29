"""95% bootstrap confidence intervals for the final N3 models (Section 3.8.1), computed from the saved test predictions.
1,000 resamples, seed 42. FakeNewsNet and LIAR2: items resampled. TruthSeeker2023: statements resampled (Section 3.8.4).
Run from the folder outputs/n3; writes n3_bootstrap_ci.json there."""
import json
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, average_precision_score, f1_score, precision_score, recall_score,
                             roc_auc_score)


def mets(y, p):
    yh = (p >= 0.5).astype(int)
    return dict(acc=accuracy_score(y, yh), prec=precision_score(y, yh), rec=recall_score(y, yh),
                f1m=f1_score(y, yh, average='macro'), auc=roc_auc_score(y, p), ap=average_precision_score(y, p))


def boot(df, ycol='label', pcol='prob', cluster=None, B=1000, seed=42):
    rng = np.random.default_rng(seed)
    out = []
    if cluster is None:
        y, p, n = df[ycol].values, df[pcol].values, len(df)
        for _ in range(B):
            i = rng.integers(0, n, n)
            out.append(mets(y[i], p[i]))
    else:
        groups = [g for _, g in df.groupby(cluster)]
        for _ in range(B):
            idx = rng.integers(0, len(groups), len(groups))
            s = pd.concat([groups[j] for j in idx])
            out.append(mets(s[ycol].values, s[pcol].values))
    o = pd.DataFrame(out)
    return o.quantile(0.025), o.quantile(0.975)


res = {}
for tag, f, cl in [('fnn_bert', 'predictions/fnn_bert_test.csv', None),
                   ('fnn_roberta', 'predictions/fnn_roberta_test.csv', None),
                   ('fnn_hybrid', 'predictions/fnn_hybrid_test.csv', None),
                   ('ts_bert', 'predictions/truthseeker_bert_test.csv', 'statement_id'),
                   ('ts_roberta', 'predictions/truthseeker_roberta_test.csv', 'statement_id')]:
    d = pd.read_csv(f)
    lo, hi = boot(d, cluster=cl)
    res[tag] = {'point': mets(d.label.values, d.prob.values), 'lo': lo.to_dict(), 'hi': hi.to_dict()}
liar = pd.read_csv('predictions/liar2_test_predictions.csv')
for tag, d in [('liar_all', liar), ('liar_nohalf', liar[~liar.half_true])]:
    lo, hi = boot(d, ycol='binary')
    res[tag] = {'point': mets(d.binary.values, d.prob.values), 'lo': lo.to_dict(), 'hi': hi.to_dict()}
json.dump(res, open('n3_bootstrap_ci.json', 'w'), indent=1, default=float)
for k, v in res.items():
    print(k, {m: f"{v['point'][m]:.3f} ({v['lo'][m]:.3f}-{v['hi'][m]:.3f})" for m in v['point']})
