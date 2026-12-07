"""GRID (2612.06029v1, §4 and App. D) from caller-prepared masked attention."""

from __future__ import annotations

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _connected_components(weights: np.ndarray):
    unseen = set(range(len(weights)))
    while unseen:
        vertices = [unseen.pop()]
        for vertex in vertices:
            neighbors = unseen.intersection(np.flatnonzero(weights[vertex] > 0))
            unseen.difference_update(neighbors)
            vertices.extend(neighbors)
        yield vertices


def grid_coupling(masked_attention) -> np.ndarray:
    """Return paper Eq. 4 coupling from sink-filtered masked-position attention.

    The caller handles the diffusion-model forward, last-four-layer/head averaging,
    sink filtering, and restriction to masked positions. Index order is preserved.
    """
    weights = np.array(masked_attention, dtype=np.float64, copy=True)
    if weights.ndim != 2 or not len(weights) or weights.shape[0] != weights.shape[1]:
        raise ValueError("masked attention must be a nonempty square matrix")
    if not np.isfinite(weights).all() or (weights < 0).any():
        raise ValueError("masked attention must contain finite nonnegative weights")

    np.fill_diagonal(weights, 0.0)
    scale = weights.max()
    coupling = np.zeros_like(weights)
    if scale == 0:
        return coupling

    # Uniform graph scaling cancels in Eq. 4. Rescale before sums and products.
    weights /= scale
    weights = 0.5 * (weights + weights.T)
    degree = weights.sum(axis=1)
    denoised = np.maximum(weights - np.outer(degree, degree / degree.sum()), 0.0)
    mean_degree = denoised.sum() / len(denoised)
    if mean_degree == 0:
        return coupling

    for vertices in _connected_components(denoised):
        if len(vertices) == 1:
            continue
        local = denoised[np.ix_(vertices, vertices)]
        local_scale = local.max()
        local /= local_scale
        laplacian = np.diag(local.sum(axis=1)) - local
        # Ground one vertex. The voltage difference has the same resistance as
        # Eq. 3 on this connected component, regardless of the chosen ground.
        # The factor form avoids subtracting three large inverse entries.
        factor = np.linalg.cholesky(laplacian[:-1, :-1])
        positions = np.zeros((len(local) - 1, len(local)))
        positions[:, :-1] = np.linalg.solve(factor, np.eye(len(local) - 1))
        for offset, vertex in enumerate(vertices[:-1]):
            others = vertices[offset + 1 :]
            differences = positions[:, offset, None] - positions[:, offset + 1 :]
            resistance = np.sum(np.square(differences), axis=0)
            scores = (local_scale / mean_degree) / resistance
            coupling[vertex, others] = scores
            coupling[others, vertex] = scores
    return coupling


def select_grid_positions(
    masked_attention,
    confidence,
    *,
    block_size: int,
    high: float,
    low: float,
    q0: float,
    delta: float,
) -> tuple[int, ...]:
    """Select row indices for one denoising step using Algorithm 1."""
    confidences = np.asarray(confidence, dtype=np.float64)
    if confidences.ndim != 1 or not confidences.size:
        raise ValueError("a nonempty confidence vector is required")
    if not np.isfinite(confidences).all() or ((confidences < 0) | (confidences > 1)).any():
        raise ValueError("confidence must lie in [0, 1]")
    if type(block_size) is not int or block_size < len(confidences):
        raise ValueError("block size must cover all masked positions")
    if not 0 <= low <= high <= 1:
        raise ValueError("confidence thresholds must satisfy 0 <= low <= high <= 1")
    if not np.isfinite([q0, delta]).all() or q0 < 0 or delta < 0:
        raise ValueError("coupling schedule requires finite nonnegative parameters")

    coupling = grid_coupling(masked_attention)
    if coupling.shape[0] != len(confidences):
        raise ValueError("one confidence is required for each masked position")
    threshold = q0 + delta * (1 - len(confidences) / block_size)
    order = np.argsort(-confidences, kind="stable")
    high_confidence = [int(index) for index in order if confidences[index] >= high]
    selected = []
    for index in order:
        if low <= confidences[index] < high and (coupling[index, selected] <= threshold).all():
            selected.append(int(index))

    return tuple(high_confidence + selected) or (int(order[0]),)


def diagnostic(seed=42, device="cpu"):
    """Evaluate one-step arithmetic on synthetic chains and disconnected graphs."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only required")
    strength = np.random.default_rng(seed).uniform(0.15, 0.95)
    chain = strength * np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], dtype=float)
    disconnected = np.zeros((4, 4))
    disconnected[0, 1] = disconnected[1, 0] = strength
    disconnected[2, 3] = disconnected[3, 2] = 0.5 * strength
    coupling = grid_coupling(chain)
    disconnected_coupling = grid_coupling(disconnected)
    parameters = dict(block_size=3, high=0.9, low=0.5, q0=0.3, delta=0.2)
    selected = select_grid_positions(chain, [0.8, 0.55, 0.73], **parameters)
    return {
        "seed": seed,
        "device": "cpu",
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "formal_comparison": False,
        "promotion_eligible": False,
        "checks": {
            "series_conductance_matches_analytic": bool(np.allclose(coupling[0, 1:], [0.75, 0.375])),
            "nonadjacent_conflict_changes_selection": bool(chain[0, 2] == 0 and selected == (0,)),
            "disconnected_pairs_have_zero_coupling": bool((disconnected_coupling[:2, 2:] == 0).all()),
            "uniform_attention_scale_cancels": bool(np.allclose(grid_coupling(chain * 1e6), coupling)),
        },
        "metrics": {
            "adjacent_coupling": float(coupling[0, 1]),
            "two_hop_coupling": float(coupling[0, 2]),
            "disconnected_coupling": float(disconnected_coupling[0, 2]),
            "selected_positions": len(selected),
        },
    }
