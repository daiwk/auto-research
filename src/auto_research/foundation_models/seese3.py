"""SeeSE3 v1 numerical probes on supplied features; no vision encoder.

M1, body-frame SE(3) log, actual Siamese M4 training, inverse-Poincare step.
Synthetic input checks are L1 diagnostics, not evidence of emergent geometry.
"""
from __future__ import annotations

from numbers import Integral
import numpy as np
import torch
from torch import nn
from scipy.spatial.transform import Rotation

REQUIRES_GPU_VALIDATION = False


def _array(value, ndim, name):
    raw = np.asarray(value)
    if raw.dtype.kind not in 'fiu' or raw.ndim != ndim or not raw.size:
        raise ValueError(name)
    out = raw.astype(float)
    if not np.isfinite(out).all():
        raise ValueError(name)
    return out


def _integer(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, Integral) or value < minimum:
        raise ValueError('integer required')
    return int(value)


def validate_poses(poses):
    poses = _array(poses, 3, 'poses')
    if poses.shape[1:] != (4, 4) or not np.allclose(poses[:, 3], [0, 0, 0, 1], atol=1e-8):
        raise ValueError('homogeneous poses')
    r = poses[:, :3, :3]
    if not np.allclose(r @ r.transpose(0, 2, 1), np.eye(3), atol=1e-7) or not np.allclose(np.linalg.det(r), 1., atol=1e-7):
        raise ValueError('SO(3) rotations')
    return poses


def _skew(v):
    x, y, z = v
    return np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])


def _left_jacobian(w):
    theta = np.linalg.norm(w)
    omega = _skew(w)
    if theta < 1e-7:
        return np.eye(3) + omega / 2 + omega @ omega / 6
    return np.eye(3) + (1 - np.cos(theta)) / theta**2 * omega + (theta - np.sin(theta)) / theta**3 * (omega @ omega)


def se3_log(transform):
    """Eq1 twist [v,omega]; translation is V^-1 t, not simply t."""
    t = validate_poses(np.asarray(transform)[None])[0]
    w = Rotation.from_matrix(t[:3, :3]).as_rotvec()
    return np.concatenate((np.linalg.solve(_left_jacobian(w), t[:3, 3]), w))


def se3_exp(twist):
    xi = _array(twist, 1, 'twist')
    if xi.shape != (6,):
        raise ValueError('six coordinates required')
    out = np.eye(4)
    out[:3, :3] = Rotation.from_rotvec(xi[3:]).as_matrix()
    out[:3, 3] = _left_jacobian(xi[3:]) @ xi[:3]
    return out


def relative_twists(poses, pairs):
    poses = validate_poses(poses)
    pairs = np.asarray(pairs)
    if pairs.dtype.kind not in 'iu' or pairs.ndim != 2 or pairs.shape[1] != 2 or not pairs.size:
        raise ValueError('index pairs')
    if np.any(pairs < 0) or np.any(pairs >= len(poses)):
        raise ValueError('pair index range')
    return np.stack([se3_log(np.linalg.solve(poses[a], poses[b])) for a, b in pairs])


def mutual_neighborhood(features, poses, *, k=10, temporal_margin=10):
    """One ordered scene/window, Appendix A1; no cross-scene neighbors.

    Z-score each feature and 9D world-pose component within this window.
    Compare cosine image neighbors and Euclidean pose neighbors; temporal
    exclusion uses sampled sequence positions rather than raw frame IDs.
    """
    z, p = _array(features, 2, 'features'), validate_poses(poses)
    k, margin = _integer(k, 1), _integer(temporal_margin)
    n = len(z)
    if len(p) != n or n <= k + 2 * margin:
        raise ValueError('insufficient aligned frames for temporal exclusion')
    pose9 = np.concatenate((p[:, :3, 3], p[:, :3, :2].reshape(n, 6)), axis=1)
    z = (z - z.mean(0)) / (z.std(0) + 1e-6)
    pose9 = (pose9 - pose9.mean(0)) / (pose9.std(0) + 1e-8)
    norm = np.linalg.norm(z, axis=1, keepdims=True)
    z = z / np.maximum(norm, 1e-8)
    image_distance = -(z @ z.T)
    pose_distance = np.sum((pose9[:, None] - pose9[None, :])**2, axis=-1)
    mask = np.abs(np.arange(n)[:, None] - np.arange(n)[None, :]) <= margin
    image_distance[mask], pose_distance[mask] = np.inf, np.inf
    image_knn = np.argsort(image_distance, axis=1, kind='stable')[:, :k]
    pose_knn = np.argsort(pose_distance, axis=1, kind='stable')[:, :k]
    overlap = np.mean([len(set(a) & set(b)) / k for a, b in zip(image_knn, pose_knn)])
    return {'score': float(overlap), 'image_neighbors': image_knn, 'pose_neighbors': pose_knn}


class PoincareAdapter(nn.Module):
    """Actual shared nonlinear projection, not a pairwise regression proxy."""
    def __init__(self, input_dim, hidden_dim=64, geo_dim=20):
        super().__init__()
        self.projection = nn.Sequential(nn.Linear(_integer(input_dim, 1), _integer(hidden_dim, 1)),
                                        nn.LayerNorm(hidden_dim), nn.GELU(), nn.Linear(hidden_dim, _integer(geo_dim, 1)))
        self.readout = nn.Linear(geo_dim, 6, bias=False)

    def forward(self, a, b):
        return self.readout(self.projection(b) - self.projection(a))


def train_adapter(features, poses, train_pairs, validation_pairs, test_pairs, *, seed=42, epochs=10):
    """M4 core on supplied frozen features; selection uses validation only.

    Frames are disjoint between the three input splits. The paper's broader
    layer/architecture sweeps and visual feature extraction are not run here.
    """
    seed, epochs = _integer(seed), _integer(epochs, 1)
    if seed >= 2**32:
        raise ValueError('seed range')
    z = _array(features, 2, 'features')
    p = validate_poses(poses)
    if len(z) != len(p):
        raise ValueError('aligned features and poses')
    pairs = [np.asarray(x) for x in (train_pairs, validation_pairs, test_pairs)]
    targets = [relative_twists(p, x) for x in pairs]
    nodes = [set(x.ravel().tolist()) for x in pairs]
    if any(nodes[i] & nodes[j] for i in range(3) for j in range(i)):
        raise ValueError('train/validation/test frames must be disjoint')
    mean, std = targets[0].mean(0), targets[0].std(0) + 1e-6
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(seed)
        model = PoincareAdapter(z.shape[1]).cpu()
        opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-2)
        inputs = [(torch.tensor(z[x[:, 0]], dtype=torch.float32), torch.tensor(z[x[:, 1]], dtype=torch.float32)) for x in pairs]
        y = [torch.tensor((target - mean) / std, dtype=torch.float32) for target in targets]
        with torch.no_grad():
            initial = float(nn.functional.mse_loss(model(*inputs[0]), y[0]))
        best, best_state, best_epoch = float('inf'), None, -1
        for epoch in range(epochs):
            model.train()
            order = torch.randperm(len(y[0]))
            for batch in order.split(512):
                loss = nn.functional.mse_loss(model(inputs[0][0][batch], inputs[0][1][batch]), y[0][batch])
                opt.zero_grad(set_to_none=True)
                loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), 1.)
                opt.step()
            model.eval()
            with torch.no_grad():
                val_loss = float(nn.functional.mse_loss(model(*inputs[1]), y[1]))
            if val_loss < best:
                best, best_epoch = val_loss, epoch
                best_state = {name: value.detach().clone() for name, value in model.state_dict().items()}
        model.load_state_dict(best_state)
        with torch.no_grad():
            final = float(nn.functional.mse_loss(model(*inputs[0]), y[0]))
            prediction = model(*inputs[2]).numpy() * std + mean
        if not np.isfinite(prediction).all() or not np.isfinite([initial, final, best]).all():
            raise ValueError('nonfinite adapter training')
    return {'model': model, 'target_mean': mean, 'target_std': std, 'prediction': prediction,
            'test_target': targets[2], 'initial_train_loss': initial, 'final_train_loss': final,
            'validation_loss': best, 'best_epoch': best_epoch, 'test_used_for_selection': False}


def inverse_poincare_step(projected_feature, readout, displacement):
    """g_next=g+W^dagger delta; supplied coordinates must match W's units."""
    g, w, delta = _array(projected_feature, 1, 'feature'), _array(readout, 2, 'readout'), _array(displacement, 1, 'displacement')
    if w.shape != (6, len(g)) or delta.shape != (6,):
        raise ValueError('geometry shape')
    return g + np.linalg.pinv(w) @ delta


def diagnostic(seed=42, device='cpu'):
    seed = _integer(seed)
    if seed >= 2**32 or device != 'cpu':
        raise ValueError('CPU-only diagnostic')
    rng = np.random.default_rng(seed)
    twists = rng.normal(scale=.08, size=(96, 6))
    poses = np.stack([se3_exp(x) for x in twists])
    features = np.concatenate((twists, np.sin(twists), twists**2), axis=1)
    groups = [np.array([(i, j) for i in range(start, end) for j in range(i + 1, end)])
              for start, end in [(0, 48), (48, 72), (72, 96)]]
    # Avoid changing the process-global CPU thread count.
    fit = train_adapter(features, poses, *groups, seed=seed)
    neighborhood = mutual_neighborhood(features, poses, k=3, temporal_margin=1)
    model = fit['model']
    tensor = torch.tensor(features[:2], dtype=torch.float32)
    with torch.no_grad():
        anti = model(tensor[:1], tensor[1:]) + model(tensor[1:], tensor[:1])
    xi = np.array([.1, -.2, .3, .4, -.3, .2])
    w = np.concatenate((np.eye(6), np.zeros((6, 2))), axis=1)
    moved = inverse_poincare_step(np.zeros(8), w, xi)
    return {'seed': seed, 'device': 'cpu', 'evaluation_tier': 'l1_mechanism', 'diagnostic_only': True,
            'formal_comparison': False, 'promotion_eligible': False,
            'checks': {'se3_roundtrip': bool(np.allclose(se3_log(se3_exp(xi)), xi)),
                       'siamese_antisymmetry': bool(torch.allclose(anti, torch.zeros_like(anti), atol=1e-6)),
                       'real_training': fit['final_train_loss'] < fit['initial_train_loss'],
                       'validation_selection': not fit['test_used_for_selection'],
                       'inverse_readout': bool(np.allclose(w @ moved, xi)),
                       'neighborhood_range': 0 <= neighborhood['score'] <= 1},
            'metrics': {'initial_train_loss': fit['initial_train_loss'], 'final_train_loss': fit['final_train_loss'],
                        'validation_loss': fit['validation_loss'], 'synthetic_mutual_knn': neighborhood['score'],
                        'best_validation_epoch': float(fit['best_epoch'])}}
