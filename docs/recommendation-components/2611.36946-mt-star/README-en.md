<!-- source: recommendation-components/2611.36946-mt-star/README.md -->
<!-- source-sha256: 53055955411750b37dd8550a25eb92e9d9a379e26a7ca45de161a4fe5db24347 -->
<!-- translation-status: reviewed -->

# MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services

[简体中文](README.md)

> L1 CPU mechanism component, not a full-model capability reproduction or Evolve promotion.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2611.36946v1](https://arxiv.org/abs/2611.36946v1) |
| First-author institution/company/university | Yingbin Mo, Meituan; other affiliations are on the first page |
| Original publication | 2026-11-27T06:00:17Z (arXiv v1); announcement 2026-11-30 |
| Author code | No verified method-specific repository found in fixed v1/arXiv and this bounded author-code search; this does not establish that none was ever released. |
| Adapter | No full adapter; CPU component `mt-star` |
| Local code | [`src/auto_research/reproductions/mt_star_bgpo.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/reproductions/mt_star_bgpo.py) |

## Original paper summary

### Motivation and changes

Local-service recommendation depends on time, location and service range: semantic similarity does not guarantee fulfillment. MT-STAR builds spatiotemporal semantic IDs and curriculum training, then applies BGPO to negative generation paths. Path credit affects the sequence; token credit targets the first departure from a legal positive prefix; geographic loss constrains distant negative candidates.

### Core equations

Path credit is the negative derivative of a sigmoid preference loss L_p on old-policy positive/negative path log probabilities. Legal/incorrect tokens at the first divergence similarly define L_t. Freeze these old-policy credits before using the current-policy ratio:

$$
r_{i,t}=\exp(\log\pi_\theta(y_{i,t}|y_{i,<t})-\log\pi_{old}(y_{i,t}|y_{i,<t})).
$$

$$
L_{BGPO}=-\operatorname{mean}\min(rA,\operatorname{clip}(r,1-\epsilon,1+\epsilon)A)+\lambda_{nll}L_{positive}+\lambda_{geo}L_{GA}.
$$

GA divides by all geographically valid candidates, not just outliers; positive examples are exempt. When multiple positive paths imply several legal child tokens, the local caller must select explicitly because the paper supplies no unique tie rule. An empty positive set does not invent preference pairs.

### Paper results and production evidence

Section5.2/Table7 reports actual online A/B OC +1.74% and UV_CTCVR +.26%, both p<.05. Traffic fraction, duration and detailed control-system identity are undisclosed and are not invented here. Offline OrderRecall@30 rises from DSSM64.96% to88.21% (+35.79% relative); FarRatio drops6.43%→2.57%. Direct distance filtering reaches2.55% but recall88.13%. Do not cherry-pick distance or mix percentage points with relative lift.

## Local reproduction

### Data protocol and code mapping

`positive_prefixes/first_divergences` define legal prefixes and the first incorrect choice. `preference_credits` derives detached old-policy credit. `bgpo_loss` executes clipping, positive NLL and GA. Shared causal prefix-logit parameters ensure identical prefixes use the same distribution before actual backward; independent per-path numbers would not represent one actor. Distances and validity masks are explicit external inputs, not a policy generated from test truth.

### Results and negative controls

CPU checks cover credit signs, first-divergence attribution, no old-policy gradient, shared-prefix backward and positive geographic exemption. Controls distinguish all-valid normalization from outlier-only means, and path from token credit. No RQ-VAE, generator, beam search or range estimator is trained; neither Meituan's production lift nor a full RL campaign is reproduced.

<!-- paper-figure:start -->
### Original paper figure

[![Original mt-star Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36946v1)

The complete figure, legend and caption were visually checked. [Extraction coordinates, license and SHA](assets/provenance.json). Copyright remains with the authors.
Image from the [original paper](https://arxiv.org/abs/2611.36946v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

## Execution, cost and reproduction limits

Section4.1 uses15M private training examples/200k test examples, a0.5B generator (8 layers,d1536,24 heads/12 KV heads),16 A100s for curriculum training and32 for BGPO plus production A/B. The full campaign is high-cost and not reproduced, review DONE.

The [frozen execution preflight](../../research-audits/dec01-latest/preflight.json) downloads no models, trains no full network and calls no API. CPU seeds42/43/44 check only mechanisms. [Structured three-seed metrics](metrics/component-cpu-seeds42-44.json) bind frozen source and raw evidence; they are not a capability leaderboard.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.mt_star_bgpo import diagnostic; print(diagnostic(42, device="cpu"))'
```
