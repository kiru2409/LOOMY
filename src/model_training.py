"""Random forest, validation schemes and final predictions."""
import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import GroupKFold, StratifiedKFold

from src.preprocessing import CLASSES

SEED = 42
N_TREES = 300


def make_model():
    return RandomForestClassifier(n_estimators=N_TREES, random_state=SEED)


def make_baseline():
    return DummyClassifier(strategy='most_frequent')


def scheme_a(X, y):
    return list(StratifiedKFold(5, shuffle=True, random_state=SEED).split(X, y))


def scheme_b(X, y, groups):
    return list(GroupKFold(n_splits=4).split(X, y, groups))


def cross_validate(model_fn, X, y, folds):
    """Per-fold macro-F1 and accuracy, plus out-of-fold labels and probabilities."""
    oof = pd.Series(index=y.index, dtype=object)
    proba = pd.DataFrame(index=y.index, columns=CLASSES, dtype=float)
    scores, accs = [], []
    for train, test in folds:
        model = model_fn().fit(X.iloc[train], y.iloc[train])
        oof.iloc[test] = model.predict(X.iloc[test])
        fold_proba = pd.DataFrame(model.predict_proba(X.iloc[test]), columns=model.classes_)
        proba.iloc[test] = fold_proba.reindex(columns=CLASSES, fill_value=0).values
        scores.append(f1_score(y.iloc[test], oof.iloc[test], labels=CLASSES, average='macro', zero_division=0))
        accs.append(accuracy_score(y.iloc[test], oof.iloc[test]))
    return np.array(scores), np.array(accs), oof, proba


def split_sensitivity(table, feature_sets, seeds=range(5)):
    """Pooled out-of-fold macro-F1 for several shuffles of both schemes."""
    y, groups = table.label, table.loom_id
    rows = []
    for name, cols in feature_sets.items():
        X = table[cols]
        for seed in seeds:
            for scheme, cv, g in [('A: shuffled rows', StratifiedKFold(5, shuffle=True, random_state=seed), None),
                                  ('B: grouped by loom', GroupKFold(4, shuffle=True, random_state=seed), groups)]:
                oof = pd.Series(index=y.index, dtype=object)
                for train, test in cv.split(X, y, g):
                    oof.iloc[test] = make_model().fit(X.iloc[train], y.iloc[train]).predict(X.iloc[test])
                rows.append((name, scheme, f1_score(y, oof, labels=CLASSES, average='macro')))
    return pd.DataFrame(rows, columns=['features', 'scheme', 'macro_F1'])


def predict_unlabelled(X, y, X_new, recording_ids):
    model = make_model().fit(X, y)
    proba = model.predict_proba(X_new)
    return pd.DataFrame({'recording_id': recording_ids,
                         'predicted_label': model.classes_[proba.argmax(1)],
                         'probability': proba.max(1).round(3)})
