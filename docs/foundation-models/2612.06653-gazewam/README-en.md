<!-- source-sha256: 41a2e1a0bf8c8749247064fd8b8953dcd1ae2993b67964880e6a9334abcd0fa9 -->
<!-- translation-status: reviewed -->

# GazeWAM: Forecasting action intent from natural gaze

[简体中文](README.md)

> CPU L1 offline wrist-to-box and decision scoring from Appendices A and B.1. The complete experiments were not reproduced because of cost. Review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv:2612.06653v1](https://arxiv.org/abs/2612.06653v1) · [fixed full text](https://arxiv.org/html/2612.06653v1) |
| Authors and institutions | First author Dongze Wu lists Meta and Georgia Institute of Technology. The work was done during an internship at Meta |
| First public date | **2026-12-04 00:10:03 UTC**, arXiv v1. cs.CV announcement on **2026-12-07** |
| Author code | [Author CC BY-NC 4.0 source](https://github.com/facebookresearch/GazeWAM/tree/29f7b1455e6598997f88da54c4662e08c18f4dd3), first committed Dec 4. A Dec 8 update added frozen indexes and the motion metric encoder. The pinned README marked the generator checkpoint as coming soon |
| Local adapter / stable key | No full adapter. CPU L1 key `gazewam` |
| Local code | `gazewam_decision.py` in [foundation_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models) |

## Original paper summary

### Background and main changes

The previous 0.75 seconds of egocentric video and head/wrist motion can be consistent with several upcoming interactions. GazeWAM feeds 13 gaze-centered crops and an intent question to a frozen visual-language reasoner and passes its K/V to the generator's shared attention. Another path encodes gaze position, velocity and validity into tokens anchored to the gazed video patch's 3D RoPE position. The Cosmos3-Nano generator predicts future video and motion jointly over two seconds. Future-action narrations go only to TextWAM, an experimental reference. GazeWAM itself receives past observations. [Section 3 and Figure 2](https://arxiv.org/html/2612.06653v1#S3)

~~~mermaid
flowchart LR
  G[Past gaze and images] --> C[Gaze-centered crops]
  C --> R[Frozen visual reasoner]
  G --> T[Spatial gaze tokens]
  R --> A[Shared attention and generator]
  T --> A
  V[Past video and head and wrist motion] --> A
  A --> O[Predicted video and wrists]
  O --> E[Offline candidate-box scoring]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Original GazeWAM Figure 2](assets/paper-figure-01.png)](https://arxiv.org/html/2612.06653v1#S2.F2)

Image from the [original paper](https://arxiv.org/html/2612.06653v1#S2.F2). Copyright remains with the authors. Figure 2 shows how the gaze paths supply visual semantics and positions in the video. [Source PNG and fingerprints](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

Let $w_{stj}$ be the already aligned world-coordinate wrist joint for forecast sample $s$, frame $t$, and wrist $j$. For box $b$, let $c_b$, $R_b$ and $e_b$ be its center, rotation of local axes and half extents. The per-sample distance in Appendix A is

$$
d_{sb}=\min_{t\in[0.5,2],j}
\left\|\max\left(\left|R_b^\top(w_{stj}-c_b)\right|-e_b,0\right)\right\|_2 .
$$

A wrist inside the box scores distance zero. R&C@25 requires the target to be within 0.25 meters and among the nearest boxes, splitting credit across ties. False reach on look-only clips requires proximity alone, even if another box is nearer. Average over samples within each clip and then over clips. Pinned author code uses zero-based future rows 7–31 (0.5–2 seconds), includes the 0.25-meter boundary and treats distances within 1e-9 meters of the minimum as ties. [Appendices A and B.1](https://arxiv.org/html/2612.06653v1#A1) · [Pinned scoring function](https://github.com/facebookresearch/GazeWAM/blob/29f7b1455e6598997f88da54c4662e08c18f4dd3/src/gazewam_eval/decision.py)

### Reported offline and online outcomes

The authors evaluate 79 held-out-location test sequences with 1,245 positive and 516 look-only clips. Table 1 reports BaseWAM → GazeWAM R&C@25 of 66.1% → 70.5% overall, 53.9% → 61.9% for three or more distractors starting closer, and false reach of 14.7% → 11.1%. The table gives an 8.1-point change on the hard subset before independently rounding the displayed levels. Appendix E gives a paired overall difference of −0.7 points versus TextWAM, which reads future narration, with 95% interval [−2.9, +1.3]. The comparison does not establish equivalence. The paper reports no production online A/B. [Tables 1–2 and Appendix E](https://arxiv.org/html/2612.06653v1#S4)

## Local reproduction

### Input protocol and code map

`minimum_wrist_box_distances` accepts 32 future frames, both wrist positions for each sample in world coordinates, and oriented candidate boxes. It computes the distance to each box and minimizes over both wrists and the time window. `score_clip` consumes the sample distances and externally provided target index, producing one clip mean. Positive and look-only clips are aggregated separately. Candidate construction, wristband-based clip selection, coordinate alignment and model generation are outside this interface. The offline scorer alone reads the target label.

### Results, controls and scope

Three synthetic forecasts verify that pre-0.5-second contacts are ignored, the threshold is inclusive, near ties split credit, and a closer distractor changes the positive result. They produce synthetic R&C@25 of 0.5 and, under the look-only rule on the same distances, false reach of 1.0. These are known outcomes of arithmetic controls. [CPU evidence for seeds 42/43/44](metrics/component-cpu-seeds42-44.json). The local component has no generation, real-person or object trajectory prediction or control, dataset downloads, API, GPU or Evolve integration.

### Same-topic comparison

[EgoJEPA](../2610.20904-egojepa/README-en.md) learns coupled visual and latent action representations from egocentric human video and adapts input/output for an embodiment. GazeWAM uses gaze to predict futures and tests offline intent with candidate boxes. Geometric reach/choose scores, embodiment-adapted control and real manipulation success support different claims.

### Complete experiment and cost decision

The paper reports 16 H100s for about 5.6 days of training, 10,000 steps and a batch of 1,024 clips. Pinned upstream lists roughly 2.3 TB of NymeriaPlus data, around 150 GB of model and restored files, an 80 GB GPU and a trained generator for the evaluation setup. Full training requires around 14 TB of raw data. The pinned README still marks the trained generator checkpoint as coming soon. This full matrix exceeds a single A100/A30 or local Mac. **Not reproduced because of high cost. Review DONE.** Local execution uses only small arrays for offline scoring. [Appendix D](https://arxiv.org/html/2612.06653v1#A4) · [Pinned resource requirements](https://github.com/facebookresearch/GazeWAM/blob/29f7b1455e6598997f88da54c4662e08c18f4dd3/README.md)
