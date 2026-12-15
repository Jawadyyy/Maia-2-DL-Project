"""Precision, recall and F1 for the Maia-2 Enhanced models, from the saved test predictions.

Each test position is one 1,880-way classification (which move will the human play?).
For single-label multi-class data, micro precision = micro recall = micro F1 = accuracy,
so we report the macro averages over move classes (every move counts equally) and the
support-weighted F1. A paired game-level bootstrap gives a 95% interval for
enhanced - official.

Run from this folder:  python addendum_metrics.py
Writes prf1.csv and prf1_bootstrap.json next to this file.
"""
import json
import numpy as np
import pandas as pd
from sklearn.metrics import precision_recall_fscore_support

HERE = __file__.rsplit('/', 1)[0].rsplit('\\', 1)[0] if ('/' in __file__ or '\\' in __file__) else '.'
pred = pd.read_csv(f'{HERE}/../predictions.csv')
# Assignment 2 files: same test rows in the same order (checked below)
A2 = f'{HERE}/../../maia2-results-full'
a2_own = pd.read_csv(f'{A2}/predictions_own_trained.csv')
a2_pre = pd.read_csv(f'{A2}/predictions_pretrained.csv')
assert (a2_own['move'].to_numpy() == pred['move'].to_numpy()).all()
assert (a2_pre['move'].to_numpy() == pred['move'].to_numpy()).all()
pred['a2_scratch_move'] = a2_own['pred']


def ece(p_pred, correct, bins=10):
    """Expected calibration error (10 equal-width confidence bins), in %."""
    edge = np.clip((p_pred * bins).astype(int), 0, bins - 1)
    t = pd.DataFrame(dict(b=edge, p=p_pred, c=correct.astype(float))).groupby('b').agg(p=('p', 'mean'), c=('c', 'mean'), n=('p', 'size'))
    return 100 * float((t.n * (t.c - t.p).abs()).sum() / t.n.sum())


print(f"ECE released checkpoint (A2 predictions): {ece(a2_pre['p_pred'].to_numpy(), a2_pre['correct'].to_numpy()):.2f}%")
print(f"ECE scratch, Assignment 2:               {ece(a2_own['p_pred'].to_numpy(), a2_own['correct'].to_numpy()):.2f}%")

MODELS = {  # column prefix -> display name
    'official': 'Released checkpoint (original)',
    'enhanced': 'Enhanced (fine-tuned)',
    'a2_scratch': 'Scratch, Assignment 2 (official trainer)',
    'scratch': 'Scratch, new recipe',
    'official_blind': 'Released checkpoint, skill-blind',
    'enhanced_blind': 'Enhanced, skill-blind',
}

labels = sorted(set(pred['move']).union(*(pred[f'{m}_move'] for m in MODELS)))
code = {u: i for i, u in enumerate(labels)}
y = pred['move'].map(code).to_numpy()
K = len(labels)


def fast_prf(y_true, y_pred, w):
    """Macro P/R/F1 over all labels (sklearn semantics, zero_division=0) and weighted F1, with row weights."""
    tp = np.bincount(y_true[y_true == y_pred], weights=w[y_true == y_pred], minlength=K)
    n_pred = np.bincount(y_pred, weights=w, minlength=K)
    n_true = np.bincount(y_true, weights=w, minlength=K)
    p = np.divide(tp, n_pred, out=np.zeros(K), where=n_pred > 0)
    r = np.divide(tp, n_true, out=np.zeros(K), where=n_true > 0)
    f = np.divide(2 * p * r, p + r, out=np.zeros(K), where=(p + r) > 0)
    present = (n_pred + n_true) > 0
    return p[present].mean(), r[present].mean(), f[present].mean(), (f * n_true).sum() / n_true.sum()


rows, preds = [], {}
for m, name in MODELS.items():
    yp = pred[f'{m}_move'].map(code).to_numpy()
    preds[m] = yp
    p, r, f, wf = fast_prf(y, yp, np.ones(len(y)))
    # self-check against sklearn on the full test set
    sp, sr, sf, _ = precision_recall_fscore_support(y, yp, labels=np.unique(np.concatenate([y, yp])),
                                                    average='macro', zero_division=0)
    assert abs(sp - p) < 1e-9 and abs(sr - r) < 1e-9 and abs(sf - f) < 1e-9, (m, sp, p, sr, r, sf, f)
    rows.append(dict(model=name, accuracy_micro=100 * (y == yp).mean(), macro_precision=100 * p,
                     macro_recall=100 * r, macro_f1=100 * f, weighted_f1=100 * wf))
table = pd.DataFrame(rows)
table.round(2).to_csv(f'{HERE}/prf1.csv', index=False)
print(table.round(2).to_string(index=False))

# paired game-level bootstrap: enhanced - official
rng = np.random.default_rng(42)
games = pred['game_id'].astype('category').cat.codes.to_numpy()
n_games = games.max() + 1
diffs = {k: [] for k in ('macro_precision', 'macro_recall', 'macro_f1', 'weighted_f1')}
for _ in range(1000):
    w = np.bincount(rng.integers(0, n_games, n_games), minlength=n_games)[games].astype(float)
    a, b = fast_prf(y, preds['enhanced'], w), fast_prf(y, preds['official'], w)
    for i, k in enumerate(diffs):
        diffs[k].append(100 * (a[i] - b[i]))
ci = {k: [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)] for k, v in diffs.items()}
point = {k: round(float(table.loc[1, k] - table.loc[0, k]), 3) for k in diffs}
out = dict(comparison='enhanced - official (percentage points)', point=point, ci95_game_bootstrap=ci,
           resamples=1000, seed=42, move_classes_used=int(K), test_positions=int(len(y)))
json.dump(out, open(f'{HERE}/prf1_bootstrap.json', 'w'), indent=2)
print(json.dumps(out, indent=2))
