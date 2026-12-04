from pathlib import Path
import shutil

import numpy as np
import pytest

from auto_research.agent_research.crossirt import (
    ASSET_DIR, final_transfer, load_frozen_panel, prediction_metrics, ridge_predict,
)


def test_fixed_public_bytes_coverage_and_paper_final_arm():
    panel = load_frozen_panel()
    assert panel['scores'].shape == (48, 7)
    assert len(set(panel['families'])) == 13
    assert (panel['counts'] > 0).all()
    result = final_transfer(panel['scores'], panel['families'])
    assert result['macro']['spearman'] == pytest.approx(.300, abs=.002)
    assert all(not set(tr) & set(te) for tr, te in result['folds'])


def test_fixed_bytes_tampering_rejected(tmp_path):
    for name in ['frozen-48x7-scores.csv', 'model-panel.csv']:
        shutil.copyfile(ASSET_DIR / name, tmp_path / name)
    with (tmp_path / 'frozen-48x7-scores.csv').open('ab') as handle:
        handle.write(b'\n')
    with pytest.raises(ValueError, match='fingerprint'):
        load_frozen_panel(tmp_path)


def test_target_response_cannot_change_its_own_lomo_prediction():
    panel = load_frozen_panel(); scores = panel['scores'].copy()
    base = final_transfer(scores, panel['families'])
    scores[0, 2] = 1 - scores[0, 2]
    changed = final_transfer(scores, panel['families'])
    assert changed['predictions'][0, 2] == pytest.approx(base['predictions'][0, 2], abs=1e-14)


def test_lofo_holds_all_same_family_targets_out():
    panel = load_frozen_panel(); scores = panel['scores'].copy()
    family = np.asarray(panel['families']); mask = family == family[0]
    base = final_transfer(scores, family, mode='lofo')
    scores[mask, 3] = 1 - scores[mask, 3]
    changed = final_transfer(scores, family, mode='lofo')
    assert np.allclose(base['predictions'][mask, 3], changed['predictions'][mask, 3])
    assert all(not set(family[list(tr)]) & set(family[list(te)]) for tr, te in base['folds'])


def test_ridge_uses_centered_unscaled_source_features_and_fixed_penalty():
    x = np.array([[1., 10.], [2., 20.], [4., 40.]])
    y = np.array([.1, .5, .8]); test = np.array([[3., 30.]])
    xc = x - x.mean(0)
    expected = (test - x.mean(0)) @ np.linalg.solve(xc.T @ xc + .1 * np.eye(2), xc.T @ (y - y.mean())) + y.mean()
    assert np.allclose(ridge_predict(x, y, test), expected)


def test_test_rows_cannot_resurrect_train_constant_or_all_missing_features():
    x = np.array([[1., np.nan], [1., np.nan], [1., np.nan]])
    assert ridge_predict(x, [.1, .4, .7], [[1e9, 1e9]])[0] == pytest.approx(.4)


def test_missing_imputation_fits_training_fold_only():
    x = np.array([[1., 2.], [np.nan, 1.], [3., 3.]])
    y = np.array([.2, .3, .5])
    assert np.allclose(ridge_predict(x, y, [[np.nan, 2.]]), ridge_predict(np.array([[1., 2.], [2., 1.], [3., 3.]]), y, [[2., 2.]]))


def test_rank_ties_and_undefined_constant_metrics():
    result = prediction_metrics([0, .5, .5, 1], [0, .5, .5, 1])
    assert result['spearman'] == pytest.approx(1)
    assert result['pairwise_accuracy'] == 1
    assert prediction_metrics([.3, .3, .3], [.2, .5, .7])['spearman'] is None


def test_invalid_panels_penalties_and_folds_are_rejected():
    with pytest.raises(ValueError): ridge_predict([[1], [2]], [.2, .3], [[3]], penalty=0)
    with pytest.raises(ValueError): ridge_predict([[np.inf], [2]], [.2, .3], [[3]])
    with pytest.raises(ValueError): final_transfer(np.ones((5, 2)), ['a'] * 5, mode='lofo')
    with pytest.raises(ValueError): final_transfer(np.full((5, 2), np.nan), ['a'] * 5)
    with pytest.raises(ValueError): final_transfer(np.ones((5, 2)), ['a'] * 5, mode='random')
