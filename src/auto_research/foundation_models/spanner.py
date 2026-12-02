"""Spanner dense exact-token invariant/projector core, 2611.41556v1 §2.

Small supplied weight matrices only. Exact vectorized token matrices replace
TensorSketch (no approximation at this size); no checkpoint/tokenizer importer,
model lineage benchmark, model capability or GPU path is supplied.
"""
from __future__ import annotations
import math
import numpy as np

REQUIRES_GPU_VALIDATION=False


def _matrix(x,name):
    a=np.asarray(x)
    if a.dtype.kind not in "fiu" or a.ndim!=2 or not a.size or not np.isfinite(a).all():
        raise ValueError(name)
    return a.astype(float,copy=True)


def fold_linear(weight,*,left=None,right=None):
    """Fold supplied normalization/centering/fixed maps into adjacent weights.

    Row-vector convention: e.g. RMS pre-read left=diag(gamma), LayerNorm
    pre-read left=C@diag(gamma). Callers must supply actual architecture maps.
    """
    w=_matrix(weight,"weight")
    if left is not None:
        l=_matrix(left,"left fold")
        if l.shape[1]!=w.shape[0]:
            raise ValueError("left fold shape")
        w=l@w
    if right is not None:
        r=_matrix(right,"right fold")
        if w.shape[1]!=r.shape[0]:
            raise ValueError("right fold shape")
        w=w@r
    return w


def shared_token_coordinates(embedding,unembedding,*,final_scale=None):
    """Rows already aligned to one fixed shared token set; center E and U."""
    e,u=_matrix(embedding,"embedding"),_matrix(unembedding,"unembedding")
    if e.shape!=u.shape or len(e)<2:
        raise ValueError("matching common-token rows required")
    if final_scale is not None:
        scale=np.asarray(final_scale,float)
        if scale.shape!=(u.shape[1],) or not np.isfinite(scale).all():
            raise ValueError("final normalization scale")
        u*=scale
    return e-e.mean(0),u-u.mean(0)


def _unit_columns(a):
    norms=np.linalg.norm(a,axis=0)
    if (norms==0).any():
        raise ValueError("undefined zero neuron direction")
    return a/norms


def _project(f,e,u,kind):
    f=f-np.trace(f)/len(f)*np.eye(len(f))
    t=e@f@e.T if kind=="input" else u@f@u.T if kind=="output" else e@f@u.T
    flat=t.reshape(-1);norm=np.linalg.norm(flat)
    if norm==0:
        raise ValueError("zero projected invariant has undefined normalization")
    return flat/norm


def attention_fingerprint(e,u,query,key,value,output):
    """Q=sum normalized per-query-head QK^T; O=sum VO. GQA keys pre-expanded."""
    e,u=_matrix(e,"E"),_matrix(u,"U")
    if e.shape!=u.shape:
        raise ValueError("coordinate shape")
    arrays=[np.asarray(x,float) for x in (query,key,value,output)]
    if any(x.ndim!=3 or not np.isfinite(x).all() for x in arrays):
        raise ValueError("head matrices required")
    q,k,v,o=arrays;h,d,dk=q.shape
    if k.shape!=(h,d,dk) or v.shape[:2]!=(h,d) or o.shape!=(h,v.shape[2],d) or d!=e.shape[1]:
        raise ValueError("attention matrix shapes")
    qk=q@k.transpose(0,2,1);norms=np.linalg.norm(qk,axis=(1,2))
    if (norms==0).any():
        raise ValueError("undefined zero QK head")
    return np.concatenate((_project((qk/norms[:,None,None]).sum(0),e,u,"input"),
                           _project((v@o).sum(0),e,u,"mixed")))


def mlp_fingerprint(e,u,up,down,gate=None):
    """Gin/Gout normalized directions and raw up-output M; all experts pooled."""
    e,u=_matrix(e,"E"),_matrix(u,"U")
    a,b=_matrix(up,"up"),_matrix(down,"down")
    if e.shape!=u.shape or a.shape[0]!=e.shape[1] or b.shape!=a.T.shape:
        raise ValueError("MLP shapes")
    au,bo=_unit_columns(a),_unit_columns(b.T)
    gin=au@au.T
    if gate is not None:
        gate=_matrix(gate,"gate")
        if gate.shape!=a.shape:
            raise ValueError("gate shape")
        gu=_unit_columns(gate);gin+=gu@gu.T
    return np.concatenate((_project(gin,e,u,"input"),_project(bo@bo.T,e,u,"output"),
                           _project(a@b,e,u,"mixed")))


def _span(phi):
    p=_matrix(phi,"layer fingerprint matrix")
    gram=p.T@p;values,vectors=np.linalg.eigh(gram)
    keep=(values>0)&(values>=1e-10*max(float(values.max()),0.))
    if not keep.any():
        return np.zeros((len(p),len(p))),0
    inverse=(vectors[:,keep]/values[keep])@vectors[:,keep].T
    return p@inverse@p.T,int(keep.sum())


def distance(model_a,model_b):
    """Angle between normalized direct sums of attention and MLP projectors.

    Both models must use the SAME shared token set/order and exact-vector
    convention. Different layer counts and residual widths are permitted.
    """
    numerator=0.;ra=rb=0
    for kind in ("attention","mlp"):
        a,b=_matrix(model_a[kind],kind),_matrix(model_b[kind],kind)
        if a.shape[0]!=b.shape[0]:
            raise ValueError("common token projection coordinates required")
        pa,ranka=_span(a);pb,rankb=_span(b)
        numerator+=float(np.sum(pa*pb));ra+=ranka;rb+=rankb
    if not ra or not rb:
        raise ValueError("zero total rank cannot define a unit projector")
    cosine=float(np.clip(numerator/math.sqrt(ra*rb),0,1))
    if 1-cosine<1e-14:
        cosine=1.
    return math.acos(cosine)


def diagnostic(seed=42,device="cpu"):
    if type(seed) is not int or not 0<=seed<2**32 or device!="cpu":
        raise ValueError("32-bit nonnegative seed and CPU-only required")
    rng=np.random.default_rng(seed);e,u=shared_token_coordinates(rng.normal(size=(6,4)),rng.normal(size=(6,4)))
    q,k,v,o=[rng.normal(size=(2,4,2)) for _ in range(3)]+[rng.normal(size=(2,2,4))]
    up,down=rng.normal(size=(4,5)),rng.normal(size=(5,4))
    fa=attention_fingerprint(e,u,q,k,v,o);fm=mlp_fingerprint(e,u,up,down)
    model={"attention":fa[:,None],"mlp":fm[:,None]}
    copied={key:np.repeat(value,2,axis=1) for key,value in model.items()}
    headperm=attention_fingerprint(e,u,q[::-1],k[::-1],v[::-1],o[::-1])
    order=rng.permutation(5);permuted=mlp_fingerprint(e,u,up[:,order],down[order])
    return {"seed":seed,"device":"cpu","evaluation_tier":"l1_mechanism","diagnostic_only":True,
            "formal_comparison":False,"promotion_eligible":False,
            "checks":{"self_zero":distance(model,model)==0,"duplicate_layers_zero":distance(model,copied)==0,
                      "head_permutation":bool(np.allclose(fa,headperm)),"neuron_permutation":bool(np.allclose(fm,permuted)),
                      "centered_token_coordinates":bool(np.allclose(e.mean(0),0)) and bool(np.allclose(u.mean(0),0))},
            "metrics":{"self_distance":distance(model,model),"duplicate_distance":distance(model,copied),
                       "attention_fingerprint_norm":float(np.linalg.norm(fa)),"mlp_fingerprint_norm":float(np.linalg.norm(fm))}}
