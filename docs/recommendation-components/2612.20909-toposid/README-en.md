# TopoSID: pure-order topology alignment for semantic IDs

<!-- source-sha256: 57a36f7523b07d2fd6709b0089c497ca5b6c4cba5388bb036a547c3e19625d23 -->

[简体中文](README.md)

> CPU L1: multiset walk counts, pure-order similarity, selected-codebook cosine and margin regression. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.20909v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.20909v2) · [HTML full text](https://arxiv.org/html/2612.20909v2) |
| Company / institution | First author Sirui Chen, Zhejiang University. Institutions: Zhejiang University; Alibaba Group; Hangzhou High-Tech Zone (Binjiang) Institute of Blockchain and Data Security |
| First public date | **2026-12-13 15:59:04 UTC**, arXiv v1; fixed v2 revision 2026-12-15 09:59:02 UTC; bulletin 2026-12-15 |
| Author source code | The paper links the [author repository](https://github.com/StupidThree/TopoSID); as of 2026-12-18 size=0, no branches, and README 404. Runnable code release is unverified. |
| Local adapter / key | `adapter: null`, `toposid`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/toposid.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

Generative recommendation maps items to discrete semantic IDs before predicting symbol sequences. Pointwise reconstruction neglects collaborative and attribute graph relationships. TopoSID builds separate user-item and item-attribute graphs, computes pure-order walk-endpoint similarity and aligns this supervision with concatenated SID codebook representations.

~~~mermaid
flowchart LR
    A["Training interaction/attribute graphs"] --> B["Multisets of k-hop endpoints"]
    B["Multisets of k-hop endpoints"] --> C["Subtract shared lower-order endpoints"]
    C["Subtract shared lower-order endpoints"] --> D["Weighted pure-order similarity"]
    D["Weighted pure-order similarity"] --> E["SID cosine margin regression"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2612.20909v2#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
f_k(x,y)=\frac{\sum_v n_x^{(k)}(v)n_y^{(k)}(v)}{|\mathcal N_x^{(k)}|\,|\mathcal N_y^{(k)}|},
\qquad
\mathcal M_{x,y}^{(k)}=\biguplus_{z\in \mathcal N_x^{(k-1)}\setminus\mathcal N_y^{(k-1)}}\mathcal N_z^{(1)}.
$$

$$
\widetilde S_G=\alpha_0+\sum_{k=1}^K\alpha_k\widetilde f_k,\qquad
L_G=\frac1{|B|}\sum_{(i,j)\in B}\max(0,|\widetilde S_G-S_{SID}|-\epsilon)^2 .
$$

Fixed v2 Methodology Eqs. (8)–(16) retain every walk multiplicity. The original f_k is the probability that independently sampled walks share an endpoint. For pure orders k>1, both sides subtract the other endpoint multiset before expanding the residual walks, reducing repeated lower-order contributions. SID similarity is cosine over concatenated selected codebook vectors; both graph losses are added to the RQ-VAE objective.

### Evaluation in the paper

Fixed v2 Online Experiments (RQ5) reports a ten-day e-commerce ads A/B during May 4–14, 2026, with 10% of live traffic partitioned by orthogonal hashing. Control uses REG4REC with MMQ SIDs; treatment refines only the SIDs using TopoSID. Ad revenue increases 1.77%, ROI 2.90% and GMV 4.64%, with p<0.05 and no added inference delay. Table 2 also reports offline quantization and retrieval on Amazon-M2 and an industrial dataset.

## Local reproduction

### Input contract and code mapping

`pure_order_similarities` uses integer Counters on supplied simple undirected graphs, subtracting before expanding. Empty pure-order endpoint support is assigned zero similarity as a local convention. `topology_score` combines caller weights, `sid_cosine` receives selected layer vectors, and `alignment_loss` computes squared margin regression over pairs. Graph split construction, tokenizer training and recommendation inference are external.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.toposid import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

The constructed bipartite graphs share one first-order endpoint and have distinct branches: pure orders one and two each score 0.25. Identical endpoint multisets have zero residual second-order score. Other checks cover concatenated-vector cosine and zero loss inside the margin. A separate test enumerates walks through order four to check multiplicities. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Appendices E–F cover multiple tokenizers and generative recommenders, public Amazon data, private industrial graphs and live ad traffic; tokenizer training is reported as about 100 minutes versus 26. The paper links the TopoSID GitHub repository, which returns size zero, no branches and README 404 as of this review. Runnable author source remains unverified. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Don't Rewrite the SID Map preserves existing item SIDs during dynamic insertion to limit mapping drift. TopoSID injects inter-item graph supervision into quantized-space geometry. The earlier work addresses update stability; TopoSID addresses representation/quantization structure. [Related paper](../2610.26105-sid-topology/README-en.md).
