<!-- source-sha256: d90747667fb21ca8cf616313f8382c08348a70b7a7a23a0d802d0a57f2f61029 -->

# CrossIRT: held-out measurement audits beyond leaderboard correlations

[简体中文](README.md)

> component_only / l1_mechanism: CPU reanalysis of actual author scores, **not new agent capability or full-paper reproduction**. Only fixed Final→Final transfer is implemented. Full rollouts are **not reproduced for cost (review DONE)**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2612.04148v1](https://arxiv.org/abs/2612.04148v1); [fixed v1](https://arxiv.org/html/2612.04148v1) |
| Authors / institutions | First author Beiduo Chen; MaiNLP, LMU Munich; Tencent Hunyuan AI Data; contribution during a Tencent internship |
| Original publication | **2026-12-02 16:48:42 UTC**, arXiv v1, not announcement |
| Author code | [Mckysse/CrossIRT](https://github.com/Mckysse/CrossIRT/tree/c0bc16ca1c056a29c2b7b1b9a2394a9c8e9d30db), commit c0bc16ca1c056a29c2b7b1b9a2394a9c8e9d30db; Apache-2.0 plus upstream benchmark terms |
| Local adapter / key | adapter: null; `crossirt` |
| Local code | src/auto_research/agent_research/crossirt.py; tests/test_dec04_crossirt.py |

## Original paper summary

### Background and defining changes

Heterogeneous agent benchmarks measure different tasks; leaderboard correlation is not automatically shared capability. CrossIRT links forms through common model respondents and separately tests local criterion validity and held-out cross-benchmark prediction. The paper additionally reconstructs outcome-blinded process signals. Final-score aliases must be quarantined, not repackaged as process competence.

<!-- paper-figure:start -->
### Original paper figure

![Original CrossIRT Figure 1](assets/paper-figure-01.png)

Image from the [original paper](https://arxiv.org/pdf/2612.04148v1#page=3), fixed-v1 PDF page 3, preserving the complete figure and caption, cropping surrounding text only. No scientific labels or values are edited. Copyright remains with the original authors. [Provenance](assets/provenance.json). Not evidence of locally rerunning models.
<!-- paper-figure:end -->

### Core equations

For the existing Final→Final arm, exclude target benchmark t from inputs and fit on other models:

$$
\hat\beta=(X_c^\top X_c+0.1I)^{-1}X_c^\top y_c,\quad
\hat y_m=(x_m-\bar X_{\rm train})^\top\hat\beta+\bar y_{\rm train}.
$$

Imputation means, all-missing/constant filtering and centering are trained inside each fold; **no variance scaling**. LOMO excludes a model; LOFO its entire family. The held-out target enters neither inputs nor training responses. Compute MSE, Spearman and non-tied pairwise accuracy per target, then macro-average.

### Paper findings

The authors release 336 scored cells for 48 models, 13 families and seven benchmarks and compare native/reconstructed process signals under two validity gates. The fixed Final→Final macro Spearman is approximately 0.300, the only published arm rerun here. Process improvements, the full two-gate comparison and learned IRT are not reproduced. No production A/B is reported.

## Local reproduction

### Data contract and code mapping

The fixed author's 20,808-byte [score CSV](assets/frozen-48x7-scores.csv) and 2,135-byte [model panel](assets/model-panel.csv) are preserved. SHA256: d248d56ea436dd3ddb2641cc0e8f4268a7c732b7822f1f824a1614abfa2c1795 and c2d9dfd1683a182495f6355aa69ec4989b6361f95a4b9cf7775613435445f50f. [Provenance](assets/data-provenance.json) records paths/licensing. Runtime checks exact hashes, complete coverage, families and positive denominators. Different denominators do not change the benchmark-macro criterion into record weighting.

load_frozen_panel reads existing author scores. ridge_predict/final_transfer are independent NumPy implementations. The 946,667-row process bank was not downloaded. No invented process features, trajectories, gold, judges, neural IRT or rollouts. Author artifacts are not independent model measurements. This entry point uses research-repository assets, not a wheel-bundled complete benchmark.

~~~bash
PYTHONPATH=src python -c 'from auto_research.agent_research.crossirt import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec04_crossirt.py -q
~~~

### Checks and limits

Tests rerun Final→Final and check tampered bytes, masked-target invariance, family isolation, train-only imputation, constant filtering, unscaled ridge and ties. Undefined rank metrics remain undefined, not zero. [Formal three-seed CPU metrics](metrics/component-cpu-seeds42-44.json) bind frozen source 0520159e2af04a547fd293ee403cb61e87bcb5a7 with passed checks. Identical fixed-artifact seeds are neither new agent evaluations nor independent model experiments. CPU only, no Evolve.

### Same-topic comparison

The reviewed peer [TAME](../2611.40416-tame/README.md) protects mean gains and start/record category floors under valid certification sampling. CrossIRT checks cross-form signal prediction for held-out models/families. LOMO/LOFO is not an anytime deployment certificate or self-improvement guarantee. Both require information separation but protect different objects.

### Full-campaign cost decision

Cheap fixed-table reanalysis is in scope. Full reruns span 48 models×seven environments, closed APIs, semantic annotations and learned IRT. One A100/A30 or a Mac does not imply free APIs or durable model availability. **Full rollouts not reproduced for cost (review DONE)**: no probes, weights/tasks, paid calls or retries. The process bank is explicitly unimplemented; Final transfer is not the full paper.

### Source review

Reviewed fixed-v1 §3, S2.3, S3 and fixed author transfer/preprocessing/metric code. PDF SHA256: ea77601e65c49f48e0762a2d474c45ffdd865a22e071d405f0065a5b539f0381. No claim of independently checking every model output or exhaustive benchmarks.
