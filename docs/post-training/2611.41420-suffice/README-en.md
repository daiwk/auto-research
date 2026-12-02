# SuffiCE: dense context-compaction rewards from deferred suffix compatibility

<!-- source-sha256: 7b4ff91314d7c154f45d1947c403218f3c7b8f07eda746b5f55e0eacd902f0bc -->

[简体中文](README.md)

> Review only. Method and cost review complete; high cost, not reproduced, review DONE. No local loss proxy, model experiment, CPU capability metric or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [SuffiCE](https://arxiv.org/abs/2611.41420v1); [fixed v1](https://arxiv.org/html/2611.41420v1) |
| Authors / institutions | Xiangyuan Xue, Shengji Tang, Zidong Wang and Wanli Ouyang: Chinese University of Hong Kong; Yifan Zhou: University of Georgia; Zeyu Lu: Shanghai Jiao Tong University; Zhenfei Yin: University of Oxford, per v1 first-page superscripts |
| Original publication | **2026-11-30 15:37:05 UTC**, v1; the PDF's printed December 1 date does not replace the arXiv original release |
| Author code | The paper links [xxyQwQ/SuffiCE](https://github.com/xxyQwQ/SuffiCE), but repo/readme/tree queries were unavailable in this inspection; accessible release and license not verified |
| Local adapter / key | `adapter: null`; `suffice`; review only, no Evolve integration |
| Local code | None: documentation and source audit only, no training kernel or model substitute |

## Original paper summary

### Motivation and changes

A final trajectory failure cannot distinguish lost summary information from later action mistakes. SuffiCE generates summary z but delays applying it, collecting L=3 reference actions under the original history H. It then scores those same actions under compacted H' and uses the relative normalized log-likelihood as a local summary reward. Behavior still comes from the original history, avoiding a poor summary generating its own reference suffix. This is neither an external judge nor a second environment rollout.

```mermaid
flowchart LR
 H[Original history H] --> Z[Generate summary but defer applying it]
 Z --> S[Collect three reference actions under H]
 S --> A[Normalized original-history log probability]
 S --> B[Score identical actions under compacted history]
 A --> R[Compatibility difference and length reward]
 B --> R
 R --> G[Local summary advantages plus outcome advantage]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original SuffiCE Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41420v1#page=2)

Image from the [original paper](https://arxiv.org/abs/2611.41420v1); copyright remains with its authors. Complete Figure 1 and caption on page 2, directly rendered and visually checked. [Provenance and SHA256](assets/provenance.json). This is not evidence of a local model run.
<!-- paper-figure:end -->

### Core equations

Average tokens within each action first, then average the L actions; do not pool all action tokens:

$$
\ell(\sigma\mid H)=\frac1L\sum_{j=1}^L\frac1{|a_j|}\sum_{u=1}^{|a_j|}\log\pi(a_{j,u}\mid H,a_{<j},a_{j,<u}),\qquad
R_{suffice}=\ell(\sigma\mid H')-\ell(\sigma\mid H).
$$

When reference suffixes follow the original policy, the expectation relates to negative KL, but individual scores may be positive. Positive compatibility does not establish summary correctness or preservation of all information. Unequal action lengths make mean-of-means differ from a pooled token mean.

$$
R_{budget}=-\mathrm{clip}\!\left(\frac{|z|-512}{1024-512},0,1\right),\qquad
A^{summary}=A^{outcome}+\mathrm{clip}(A^{suffice},-3,3)+A^{budget},\quad A^{action}=A^{outcome}.
$$

Normalize compatibility and budget rewards separately across all summaries in the same task group, including different trajectories, not independently within each trajectory. Clip only the compatibility advantage, not budget advantage. With author executable source unavailable, zero-standard-deviation handling is unresolved rather than assigned an invented epsilon. Ordinary actions receive only outcome advantage.

### Published evidence

V1 compares Qwen3-4B and Qwen2.5-7B across interaction benchmarks, compression/noncompression baselines and reward ablations, motivating local rewards during cold start. Author results are not local gains, and likelihood compatibility is not task success. No production A/B is reported.

## Local implementation

### Data contract and mapping

Review-only documentation and QA/deep proposals; no model, tokenizer, trajectory, reward scorer or proxy loss module. Handwritten log-probability arrays cannot reproduce agentic RL, so no missing-core fixture is supplied. No local execution command or formal metric exists.

### Evidence and limits

No training, inference, rollout or model probe was run; no models/data downloaded. No CUDA delivery, GPU receipt or Evolve promotion. Teaching numbers illustrate averaging, signs and groups, not experiments.

### Same-topic comparison

[AutoCompact](../../agent-research/2610.02163-autocompact/README-en.md) uses a judge to correct decision, summary and next action in place, then learns with SFT/outcome RL. SuffiCE delays summary application and scores a self-policy suffix for local reward, without that judge correction. Corrected outputs and distributional compatibility supply different evidence; string-replacement fixtures establish neither coding-agent gain.

### Full-campaign cost

**High cost: not reproduced; review DONE.** V1 uses eight H100s per experiment, 150 steps, 16 tasks × 8 rollouts per step, Qwen3-4B/Qwen2.5-7B and multiple benchmark/ablation arms. This is a published configuration, not local timing; full training and long-trajectory rescoring exceed one A100/A30 or a Mac. No trial to prove cost, model/data downloads, automatic retry or implementation queue. This is a terminal reviewed disposition, not a pending experiment TODO.

### Source review

Read first-page affiliations, deferred application, suffix compatibility, grouped advantages/clipping, experimental configuration and Figure 1. Failed author-repository queries are preserved. Batch receipts fix HTML/PDF hashes and exact arXiv date; no exhaustive new-pool review is claimed.
