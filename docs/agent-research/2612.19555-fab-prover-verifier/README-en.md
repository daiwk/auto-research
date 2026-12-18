# Google and Micron: a prover–verifier for manufacturing root-cause analysis

<!-- source-sha256: 9b589c71d552e2220a4f7b28ceca5ce611d11c1fe5bee67da9715a613fdb6a67 -->

[简体中文](README.md)

> Review-only: fixed-paper role protocol, synthetic experiments and cost assessment. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.19555v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.19555v1) |
| Company / institution | First author Koushik Ghosh, Google. Institutions: Google; Micron Technology |
| First public date | **2026-12-12 02:04:45 UTC**, arXiv v1; bulletin 2026-12-15 |
| Author source code | No method-specific public author source located in the fixed manuscript or bounded repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `fab-prover-verifier`, Review-only, cost review DONE |
| Local reproduction code | None (paper review; [batch audit](../../en/research-audits/dec18-latest/README.md)). |

## Original paper

### Background and main change

Manufacturing diagnosis needs to localize upstream equipment and sensors from downstream anomalies. The prover reads structured telemetry, proposes a cause and executes generated checks. The verifier reads the raw telemetry independently and applies statistical tools such as ANOVA, control charts, correlation and chi-square tests. Accept, reject and challenge verdicts are logged; a challenge can return to the prover.

~~~mermaid
flowchart LR
    A["Telemetry and context"] --> B["Prover hypothesis and generated checks"]
    B["Prover hypothesis and generated checks"] --> C["Verifier independent statistical checks"]
    C["Verifier independent statistical checks"] --> D["Accept or reject and record"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.19555v1#page=5), PDF page 5, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
{\rm TA@1}=\frac{1}{N}\sum_{i=1}^{N}\mathbf1[\hat t_i=t_i],\qquad
{\rm LA@1}=\frac{1}{N}\sum_{i=1}^{N}\mathbf1[\hat s_i=s_i].
$$

Section 4 uses one frozen LLM in two roles. The verifier uses statistical checks rather than a formal proof kernel. Section 5.3 compares None for a nominal lot and single or composite tool/sensor labels for faulty lots. Simulator truth is used only after both agents finish.

### Evaluation in the paper

Fixed PDF Sections 5–6, Table 1 cover 1,000 synthetic lots (25,000 wafers, 55 sensors, seven steps), with 818 nominal and 182 injected-fault lots. Gemini 3.1 Pro in both roles reaches 99.2%/98.9% tool/sensor accuracy over all lots and 95.6%/94.0% on faulty lots, against 94.5%/87.9% for single-pass inference on the faulty subset. The nominal subset has no false alarms. Evidence comes from simulated manufacturing; no real-fab A/B is reported.

## Local reproduction

### Input contract and code mapping

Delivery records the method, statistical unit, evaluation denominators and sources. The complete workflow depends on the hypothesis-generating LLM, code execution and challenge loop as well as its statistical tools. A full generator and dedicated author implementation were not located, so this is a review-only key.

### Results and controls

The local status is completed paper review, with no execution artifact. The figure and table record author-side synthetic evaluation. The high nominal fraction motivates reading the faulty-subset results alongside aggregate accuracy.

### High-cost full experiments

Section 5.3 evaluates the same thousand cases using Gemini 3.1 Pro, Gemini 3.5 Flash and Gemma 4, with multi-stage calls, code execution, independent verification and single-pass baselines. The generator, proprietary model access and full evaluation cost are not verified. The full campaign is closed under the single-device or Mac budget. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

CRITIC uses external tool feedback to discover problems in a generated answer and revise it. The manufacturing prover–verifier proposes tool/sensor cause hypotheses and independently checks them against raw telemetry. The revised answer and the audited diagnosis are distinct objects. [Related paper](../2305.11738-critic/README-en.md).
