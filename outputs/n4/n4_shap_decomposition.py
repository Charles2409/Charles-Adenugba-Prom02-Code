"""How much the cascade contributions change the hybrid model's output (Section 4.6), from the SHAP values saved by N4.
For every test item, the hybrid model's log-odds = base value + text SHAP value + the five cascade SHAP values. The
'text part' is the base value plus the text SHAP value, i.e. the output with the cascade contributions removed.
Run from the folder outputs/n4; writes n4_shap_decomposition.json there."""
import json
import pandas as pd
from sklearn.metrics import roc_auc_score

FEATURES = ['size', 'depth', 'max_breadth', 'mean_branching', 'structural_virality']
s = pd.read_csv('shap_values_test.csv')
cascade = s[FEATURES].sum(axis=1)
full = s['base_value'] + s['text'] + cascade
text_part = s['base_value'] + s['text']
out = {'items': len(s),
       'mean_abs_text': float(s['text'].abs().mean()),
       'mean_abs_cascade_total': float(cascade.abs().mean()),
       'cascade_share_of_abs_contribution': float(cascade.abs().mean() / (cascade.abs().mean() + s['text'].abs().mean())),
       'label_changed_by_cascade': int(((full >= 0) != (text_part >= 0)).sum())}
for name, m in (('all', s['source'].notna()), ('politifact', s['source'] == 'politifact'), ('gossipcop', s['source'] == 'gossipcop')):
    y = s.loc[m, 'label']
    out[name] = {'items': int(m.sum()),
                 'auc_full_output': roc_auc_score(y, full[m]), 'auc_text_part': roc_auc_score(y, text_part[m]),
                 'accuracy_full_output': float(((full[m] >= 0).astype(int) == y).mean()),
                 'accuracy_text_part': float(((text_part[m] >= 0).astype(int) == y).mean()),
                 'mean_cascade_contribution_misinformation': float(cascade[m][y == 1].mean()),
                 'mean_cascade_contribution_not_misinformation': float(cascade[m][y == 0].mean()),
                 'label_changed_by_cascade': int(((full[m] >= 0) != (text_part[m] >= 0)).sum())}
json.dump(out, open('n4_shap_decomposition.json', 'w'), indent=2)
print(json.dumps(out, indent=2))
