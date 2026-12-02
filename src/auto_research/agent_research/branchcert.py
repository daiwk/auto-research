"""BranchCert-Sigma(+H), 2611.41181v1 Eqs1–4,7 / Algorithm2.

Bounded CPU finite-table certificate, not a program proposer or model evaluator.
Callbacks reveal cells lazily. Frozen predictions/ranges must be independent of
the random reading order and contain the realized paired differences.
"""
from __future__ import annotations

import math
import numpy as np

REQUIRES_GPU_VALIDATION = False
GRID = np.array([.05, .1, .2, .3, .5, .7, .9])


def _integer(x, lo=0):
    if type(x) is not int or x < lo:
        raise ValueError("integer outside accepted range")
    return x


def _binary(x):
    if type(x) not in (int, bool) or x not in (0, 1):
        raise ValueError("binary recorded cell required")
    return int(x)


class ResidualCS:
    """Integer-total hypothesis grid; mixture wealth, not mixture log wealth."""
    def __init__(self, prediction, low, high, *, lower_level, upper_level):
        self.p, self.a, self.c = [np.array(x, dtype=float, copy=True) for x in (prediction, low, high)]
        if (self.p.ndim != 1 or not self.p.size or self.p.shape != self.a.shape or self.p.shape != self.c.shape
                or not all(np.isfinite(x).all() for x in (self.p, self.a, self.c))
                or np.any(self.a > self.c) or np.any(self.a < -1) or np.any(self.c > 1)):
            raise ValueError("frozen prediction/range vectors required")
        if not 0 < lower_level < 1 or not 0 < upper_level < 1:
            raise ValueError("one-sided levels in (0,1) required")
        self.n = len(self.p)
        self.m = np.arange(-self.n, self.n + 1, dtype=float)
        self.log_plus = np.zeros((len(self.m), len(GRID)))
        self.log_minus = self.log_plus.copy()
        self.alive_plus = np.ones(len(self.m), dtype=bool)
        self.alive_minus = self.alive_plus.copy()
        self.levels = (lower_level, upper_level)
        self.remaining = set(range(self.n))
        self.sum_d = self.sum_p = 0.

    def observe(self, index, difference):
        if index not in self.remaining or difference not in (-1, 0, 1):
            raise ValueError("one unseen task and binary paired difference required")
        if not self.a[index] <= difference <= self.c[index]:
            raise ValueError("observed difference violates frozen range; certificate assumptions fail")
        remaining = sorted(self.remaining)
        lower = float(np.min((self.a-self.p)[remaining]))
        upper = float(np.max((self.c-self.p)[remaining]))
        nu = ((self.m-self.sum_d)-(self.p.sum()-self.sum_p))/len(remaining)
        residual = difference-self.p[index]
        for sign, logs, alive, level in [(1,self.log_plus,self.alive_plus,self.levels[0]),
                                         (-1,self.log_minus,self.alive_minus,self.levels[1])]:
            denominator = np.maximum(nu-lower if sign==1 else upper-nu, .05)
            factors = 1+sign*(GRID[None,:]/denominator[:,None])*(residual-nu[:,None])
            # A nonpositive factor at an infeasible hypothesis excludes it;
            # the true total has positive factors because GRID<1 and ranges hold.
            with np.errstate(divide="ignore", invalid="ignore"):
                logs += np.where(factors>0,np.log(np.maximum(factors,0)),-np.inf)
            largest = logs.max(axis=1)
            safe = np.where(np.isfinite(largest),largest,0.)
            mixture = safe+np.log(np.exp(logs-safe[:,None]).sum(1)/len(GRID),where=np.isfinite(largest),out=np.full_like(largest,-np.inf))
            alive &= mixture < math.log(1/level)
        self.remaining.remove(index)
        self.sum_d += difference
        self.sum_p += self.p[index]

    def bounds(self, exact_low, exact_high):
        feasible = (self.m >= exact_low) & (self.m <= exact_high)
        if not feasible.any():
            raise ValueError("inconsistent exact interval")
        lower_set, upper_set = feasible & self.alive_plus, feasible & self.alive_minus
        # Empty statistical intersections fall back to the exact interval;
        # do not erase the running crossing masks or invent a verdict.
        if not lower_set.any():
            lower_set=feasible
        if not upper_set.any():
            upper_set=feasible
        return float(self.m[lower_set].min()), float(self.m[upper_set].max())


def history_prediction(task_sums, task_counts, global_mean, parent, *, pseudo_count=2.):
    """Eq3 for previously paid parent cells; unknown-parent tasks stay[-1,1]."""
    sums,counts=np.asarray(task_sums,float),np.asarray(task_counts,float)
    parent=tuple(parent)
    if (sums.ndim!=1 or sums.shape!=counts.shape or len(parent)!=len(sums)
            or not np.isfinite(sums).all() or not np.isfinite(counts).all()
            or np.any(counts<0) or np.any(sums<0) or np.any(sums>counts)
            or not 0<=global_mean<=1 or not math.isfinite(pseudo_count) or pseudo_count<=0):
        raise ValueError("valid paid-history sufficient statistics required")
    p=np.zeros(len(sums));a=np.full(len(sums),-1.);c=np.ones(len(sums))
    for i,z in enumerate(parent):
        if z is not None:
            z=_binary(z)
            p[i]=(sums[i]+pseudo_count*global_mean)/(counts[i]+pseudo_count)-z
            a[i],c[i]=-z,1-z
    return p,a,c


def certify(sizes, requirements, candidates, reveal, *, seed=42, alpha=.05,
            budget=None, paid=None, predictions=None):
    """Algorithm2; one shared uniform order per target and lazy parent reads.

    program0 is parent; candidates1..K. Paid cells are trusted cached outcomes.
    No full table or truth-based candidate selection enters the certificate.
    """
    _integer(seed)
    if seed>=2**32 or not 0<alpha<1 or not callable(reveal):
        raise ValueError("valid seed, level and cell callback required")
    sizes=tuple(_integer(n,1) for n in sizes)
    k=_integer(candidates,1);q=len(sizes)
    thresholds=np.asarray(requirements,float)
    if not q or thresholds.shape!=(q,) or not np.isfinite(thresholds).all():
        raise ValueError("one finite total requirement per target required")
    full=sum((k+1)*n for n in sizes)
    budget=full if budget is None else _integer(budget)
    cache={}
    for cell,value in (paid or {}).items():
        if (len(cell)!=3 or type(cell[0]) is not int or not 0<=cell[0]<=k
                or type(cell[1]) is not int or not 0<=cell[1]<q
                or type(cell[2]) is not int or not 0<=cell[2]<sizes[cell[1]]):
            raise ValueError("invalid paid cell")
        cache[tuple(cell)]=_binary(value)
    # Independent targets use independent child streams, not identical seeds.
    rngs=np.random.SeedSequence(seed).spawn(q)
    orders=[np.random.default_rng(s).permutation(n).tolist() for s,n in zip(rngs,sizes)]
    states={};positions=np.zeros((k,q),dtype=int);excluded=set();calls=[]
    for candidate in range(1,k+1):
        for target,n in enumerate(sizes):
            p,a,c=(np.zeros(n),np.full(n,-1.),np.ones(n)) if predictions is None else predictions[(candidate,target)]
            states[candidate,target]=ResidualCS(p,a,c,lower_level=alpha/(2*k),upper_level=alpha/(2*q))
            if states[candidate,target].n!=n:
                raise ValueError("prediction length differs from target size")
    def exact(candidate,target):
        n=sizes[target]
        parent=[v for (pr,t,i),v in cache.items() if pr==0 and t==target]
        child=[v for (pr,t,i),v in cache.items() if pr==candidate and t==target]
        r=sum(child)-sum(parent)
        return r-(n-len(parent)),r+(n-len(child))
    def read(cell):
        if cell in cache:
            return True
        if len(calls)>=budget:
            return False
        cache[cell]=_binary(reveal(*cell));calls.append(cell)
        return True
    def finish(verdict,accepted=None):
        return {"verdict":verdict,"accepted":accepted,"charged_cells":len(calls),
                "reads":tuple(calls),"cache":dict(cache),"orders":tuple(tuple(x) for x in orders),
                "paired_prefixes":positions.copy()}
    while True:
        bounds={}
        for candidate in range(1,k+1):
            if candidate in excluded:
                continue
            bounds[candidate]=[states[candidate,target].bounds(*exact(candidate,target)) for target in range(q)]
            if all(low>=thresholds[t] for t,(low,high) in enumerate(bounds[candidate])):
                return finish("accept",candidate)
            if any(high<thresholds[t] for t,(low,high) in enumerate(bounds[candidate])):
                excluded.add(candidate)
        if len(excluded)==k:
            return finish("none_better")
        candidate=next(c for c in range(1,k+1) if c not in excluded)
        uncertified=[t for t in range(q) if bounds[candidate][t][0]<thresholds[t]]
        target=min(uncertified,key=lambda t:(bounds[candidate][t][1]-thresholds[t])/sizes[t])
        n=sizes[target];pos=int(positions[candidate-1,target])
        if pos>=n/2 and any((0,target,i) not in cache for i in range(n)):
            # Flush the remaining parent row, checking all certificates after
            # each cell so a last-budget read cannot hide a decided verdict.
            i=next(i for i in orders[target] if (0,target,i) not in cache)
            if not read((0,target,i)):
                return finish("undecided")
            continue
        if pos>=n:
            raise ValueError("full row did not produce exact decision")
        index=orders[target][pos]
        if (0,target,index) not in cache:
            if not read((0,target,index)):
                return finish("undecided")
            # A single newly paid parent cell can already decide the exact
            # interval. Recheck before charging a child or exhausting budget.
            continue
        if not read((candidate,target,index)):
            return finish("undecided")
        states[candidate,target].observe(index,cache[candidate,target,index]-cache[0,target,index])
        positions[candidate-1,target]+=1


def diagnostic(seed=42,device="cpu"):
    if device!="cpu":
        raise ValueError("CPU-only scope")
    table=np.array([[0]*6,[1]*6,[0]*6],dtype=int)
    result=certify([6],[1.],2,lambda p,q,i:int(table[p,i]),seed=seed)
    stopped=certify([6],[1.],2,lambda p,q,i:int(table[p,i]),seed=seed,budget=1)
    rejected=certify([6],[1.],2,lambda p,q,i:0,seed=seed)
    reads=result["reads"]
    return {"seed":seed,"device":"cpu","evaluation_tier":"l1_mechanism","diagnostic_only":True,
            "formal_comparison":False,"promotion_eligible":False,
            "checks":{"qualifying_candidate":result["verdict"]=="accept" and result["accepted"]==1,
                      "none_better":rejected["verdict"]=="none_better",
                      "budget_preserves_undecided":stopped["verdict"]=="undecided",
                      "parent_paid_once":len(reads)==len(set(reads)),
                      "fewer_than_full_table":result["charged_cells"]<18},
            "metrics":{"charged_cells":float(result["charged_cells"]),"full_cells":18.,
                       "undecided_charged_cells":float(stopped["charged_cells"])}}
