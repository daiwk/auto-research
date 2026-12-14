import math

import numpy as np
import pytest

from auto_research.foundation_models.mage_rulers import Ruler, diagnostic, grid_scale, scale_log_likelihood


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_three_seed_diagnostics(seed):
    assert all(diagnostic(seed)["checks"].values())


def test_equal_student_mixture_is_marginalized_with_noise():
    ruler = Ruler.known_sizes(2, 40, [1, 2])
    theta = np.array([-.7, -.3, 0, .2])
    spread = math.hypot(.08, math.sqrt(2) / 40)
    coeff = math.exp(math.lgamma(2.5) - math.lgamma(2)) / (math.sqrt(4 * math.pi) * spread)
    offsets = theta[:, None] + np.log(2) - np.log([1, 2])
    direct = np.log(np.mean(coeff * (1 + (offsets / spread) ** 2 / 4) ** -2.5, axis=1))
    np.testing.assert_allclose(scale_log_likelihood([ruler], theta), direct, atol=1e-13)


def test_sample_prior_uses_predictive_spread_and_df():
    ruler = Ruler.from_samples(.5, 40, [1, 2, 4])
    assert ruler.log_locations == pytest.approx((math.log(2),))
    assert ruler.log_spread == pytest.approx(math.log(2) * math.sqrt(4 / 3))
    assert ruler.degrees_of_freedom == 2


def test_log_gaussian_reduces_to_precision_weighted_measurements():
    a = Ruler(.5, 30, (0.0,), .1, None)
    b = Ruler(2, 90, (math.log(3),), .23, None)
    va, vb = a.log_spread**2 + .08**2 + 2 / 30**2, b.log_spread**2 + .08**2 + 2 / 90**2
    theta = ((-math.log(.5)) / va + math.log(1.5) / vb) / (1 / va + 1 / vb)
    assert math.log(grid_scale([a, b])) == pytest.approx(theta, abs=math.log(1e6) / 12000)


def test_log_likelihood_adds_independent_retained_dimensions():
    a, b = Ruler.known_sizes(1, 40, [1.2]), Ruler.from_samples(2, 66, [2, 3, 4])
    theta = [-.1, 0.0, .2]
    np.testing.assert_allclose(scale_log_likelihood([a, b], theta),
                               scale_log_likelihood([a], theta) + scale_log_likelihood([b], theta))


@pytest.mark.parametrize("size,pixels,samples", [(0, 5, [1, 2]), (1, -1, [1, 2]), (1, 5, [1]), (1, 5, [1, np.nan])])
def test_invalid_ruler_evidence_is_rejected(size, pixels, samples):
    with pytest.raises(ValueError):
        Ruler.from_samples(size, pixels, samples)
