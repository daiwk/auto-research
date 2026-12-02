import numpy as np
import pytest
from auto_research.foundation_models.spanner import attention_fingerprint,diagnostic,distance,fold_linear,mlp_fingerprint,shared_token_coordinates


def weights(seed=1):
    r=np.random.default_rng(seed);e,u=shared_token_coordinates(r.normal(size=(7,4)),r.normal(size=(7,4)))
    q,k,v=[r.normal(size=(2,4,2)) for _ in range(3)];o=r.normal(size=(2,2,4));a=r.normal(size=(4,5));b=r.normal(size=(5,4))
    return e,u,q,k,v,o,a,b


def test_fixed_norm_folding_and_token_centering():
    w=np.arange(12.).reshape(3,4);gamma=np.array([1.,2.,3.]);c=np.eye(3)-np.ones((3,3))/3
    assert fold_linear(w,left=c@np.diag(gamma))==pytest.approx(c@np.diag(gamma)@w)
    e,u=shared_token_coordinates(w,w,final_scale=[1,2,3,4])
    assert e.mean(0)==pytest.approx(np.zeros(4)) and u.mean(0)==pytest.approx(np.zeros(4))


def test_residual_rotation_head_bases_and_mlp_rescaling_invariance():
    e,u,q,k,v,o,a,b=weights();rng=np.random.default_rng(2);rot=np.linalg.qr(rng.normal(size=(4,4)))[0]
    reference=attention_fingerprint(e,u,q,k,v,o)
    transformed=attention_fingerprint(e@rot,u@rot,np.einsum('ij,hjk->hik',rot.T,q),np.einsum('ij,hjk->hik',rot.T,k),np.einsum('ij,hjk->hik',rot.T,v),o@rot)
    assert transformed==pytest.approx(reference,abs=1e-12)
    basis=np.array([[2.,.3],[0.,1.]])
    changed=attention_fingerprint(e,u,q@basis,k@np.linalg.inv(basis).T,v@basis,np.linalg.inv(basis)@o)
    assert changed==pytest.approx(reference,abs=1e-12)
    scales=np.arange(1,6.)
    assert mlp_fingerprint(e,u,a*scales,b/scales[:,None])==pytest.approx(mlp_fingerprint(e,u,a,b),abs=1e-12)


def test_projector_distance_not_average_pairwise_layer_cosines():
    a={'attention':np.eye(4)[:,:2],'mlp':np.eye(6)[:,:2]}
    b={'attention':np.eye(4)[:,2:],'mlp':np.eye(6)[:,2:4]}
    assert distance(a,a)==0 and distance(a,b)==pytest.approx(np.pi/2)
    duplicate={k:np.column_stack([v,v]) for k,v in a.items()}
    assert distance(a,duplicate)==0
    c={'attention':np.eye(4)[:,1:3],'mlp':np.eye(6)[:,1:3]}
    assert distance(a,c)==pytest.approx(distance(c,a))
    assert distance(a,b)<=distance(a,c)+distance(c,b)+1e-12


def test_unaligned_coordinate_or_zero_rank_rejected():
    with pytest.raises(ValueError):distance({'attention':np.zeros((4,1)),'mlp':np.zeros((6,1))},{'attention':np.ones((4,1)),'mlp':np.ones((6,1))})
    with pytest.raises(ValueError):shared_token_coordinates(np.ones((3,4)),np.ones((2,4)))


@pytest.mark.parametrize('seed',[42,43,44])
def test_diagnostic(seed):assert all(diagnostic(seed)['checks'].values())


@pytest.mark.parametrize('seed,device',[(True,'cpu'),(-1,'cpu'),(2**32,'cpu'),(42,'cuda')])
def test_invalid_execution(seed,device):
    with pytest.raises(ValueError):diagnostic(seed,device)


def test_models_of_different_width_share_exact_token_projection_coordinates():
    rng=np.random.default_rng(123)
    models=[]
    for width in (3,5):
        e,u=shared_token_coordinates(rng.normal(size=(6,width)),rng.normal(size=(6,width)))
        q,k,v=[rng.normal(size=(1,width,2)) for _ in range(3)]
        o=rng.normal(size=(1,2,width))
        models.append({'attention':attention_fingerprint(e,u,q,k,v,o)[:,None],
                       'mlp':mlp_fingerprint(e,u,rng.normal(size=(width,4)),rng.normal(size=(4,width)))[:,None]})
    assert models[0]['attention'].shape==models[1]['attention'].shape
    value=distance(*models)
    assert np.isfinite(value) and 0<=value<=np.pi/2
