# Apple Music: relevance-gated personalization

<!-- source-sha256: d7c9e3690904f509547661b93cc4f1129edca948ac809904b780de382542484b -->

[简体中文](README.md)

> CPU L1: mean recent-history representation, relevance gate, discovery and play-count scoring. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.26242v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.26242v1) · [HTML full text](https://arxiv.org/html/2612.26242v1) |
| Company / institution | First author Vishalaksh Aggarwal, Apple. Institutions: Apple |
| First public date | **2026-12-16 09:47:33 UTC**, arXiv v1; bulletin 2026-12-17 |
| Author source code | No method-specific public author source located in the fixed manuscript or bounded repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `apple-music-gated`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/apple_music_gated.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

Short music queries often have several plausible intents. Boosting songs purely by taste similarity can overwhelm lexical relevance. Apple Music trains query/item towers over frozen text features, timbre and statistics, mean-pools recent listening item embeddings as a lightweight user representation, and gates personalization before boosting candidates.

~~~mermaid
flowchart LR
    A["Recent listening embeddings"] --> B["User mean and candidate cosine"]
    B["User mean and candidate cosine"] --> C["Lexical and popularity gate"]
    C["Lexical and popularity gate"] --> D["Discovery and historical-match boost"]
    D["Discovery and historical-match boost"] --> E["Candidate reranking"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.26242v1#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
s_{\rm final}=s_{\rm rank}+\gamma(q,i)s_{\rm pers},\qquad
\gamma=\begin{cases}
1&t\geq\tau_\ell\\
\rho t&\tau_0\leq t<\tau_\ell,\ \rho\geq\rho_0\\
\epsilon&\tau_0\leq t<\tau_\ell,\ \rho<\rho_0\\
0&t<\tau_0
\end{cases}.
$$

$$
s_{\rm pers}=f(c)+s_{\rm rank}\frac{\beta_g}{1+\exp(\beta_g-n)},\qquad
f(c)=\begin{cases}\alpha_f2^{\beta_fc}&c>0\\0&c\leq0.\end{cases}
$$

In Section 2, Eqs. (1)–(3), t is the lexical text-match signal and rho is popularity. A candidate below the relevance floor receives zero personalized increment; strong matches fully open the gate and moderate matches use popularity times text match or a small constant. Discovery uses positive taste cosine c; the sigmoid of play count n saturates, with a small base-score term even at n=0. Hyperparameters are selected on held-out search logs. Missing history uses a cohort fallback.

### Evaluation in the paper

Section 3 reports a 14-day US-storefront production experiment with three arms of 20% traffic each. The winning arm raises overall conversion by 0.259% and affected-session conversion by 0.565%; average tap position falls by 0.606% overall and 1.60% for affected sessions. The authors report significance at the 0.05 level in two-sided t-tests, followed by full US and global rollout.

## Local reproduction

### Input contract and code mapping

`history_embedding` averages caller-capped recent item embeddings and requires a supplied cohort vector for empty history. `cosine_taste` computes cosine between supplied user and candidate embeddings. `score` applies the four gate branches and two personalization terms to supplied base, text, popularity, taste and count signals with explicit parameters. Tower training, shortlist retrieval and cohort construction remain external.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.apple_music_gated import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

Three seeds cover gate values 0, 0.32, 0.1 and 1. A strong-taste low-text-match candidate receives zero increment. Nonpositive cosine gives zero discovery boost, while high-count history approaches beta_g times the base score. Unit-vector controls verify explicit cohort input. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Sections 2–3 use internally pretrained BERT, 128-dimensional query/item embeddings, anonymized query and co-play history, and held-out production logs for tuning. Three live arms run for two weeks. A Mac can execute the supplied-signal formulas; the data and complete live comparison exceed available resources. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Apple Music ELISE augments retrieval with dual towers and lexical search, calibrating dense and token scores by quantiles. The current gate operates after personal history is mapped to a taste vector and limits the personalized increment to the base search score. [Related paper](../../reproductions/2607.10239-elise/README-en.md).
