# Gemini 4 Audio: boundaries of real-time speech and translation evaluation

<!-- source-sha256: 1abefbe9277213152ef153a5a54e0f61d12a24fd05df544ad0f75d93fe065623 -->
[简体中文](README.md)

> Review-only intake of the formal model card and two evaluation reports. No local model, API campaign, generic scorer or capability implementation. Full experiments are too costly: not reproduced, review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Formal sources | [Gemini 4 Audio (Live, Live Translate) model card](https://deepmind.google/models/model-cards/gemini-4-audio/); [Live report](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf); [Translate report](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf) |
| Institution / authors | Google DeepMind corporate model card. The [announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) credits Bo Li and Evan Crew / Gemini Audio Team; its byline is not a report author list |
| Original publication | Model card explicitly **2026-12-02**, day precision; announcement same day. No exact first-release UTC. Reports say December 2026; storage modification times are not publication timestamps |
| Author code | Complete model-training/evaluation execution code and open weights not found in inspected sources. API distribution, cited open benchmarks and demos are not a code release |
| Local adapter / key | `adapter: null`; `multimodal-models:gemini-4-audio`; no Evolve |
| Local code directory | None: review-only, without an invented benchmark scorer |

## Original reports

### Background and changes

Materials describe Gemini 4 Live real-time multimodal conversation, thinking settings and proactive video, and Live Translate streaming speech translation. The card says the models are mainly based on Gemini 3 Pro with extended Gemini 4 Hydrogen capabilities, referring training/hardware details to existing cards. These sources do not reconstruct a new training algorithm. They are new formal evaluations, not a locally reproduced generic optimizer or attention method.

### Evaluation contract

Live page 2 specifies production checkpoints, default sampling and single-attempt pass@1. OmniInteract uses its paper protocol and official scoring on the production API, with competitors taken from the original paper. ProactiveVideoQA uses only WEB/EGO, 82.7% of turns; other subsets are omitted for compliance. Text prompts become synthesized audio for streaming input. This is not a rerun of every system on the full dataset.

Translate pages 2–3 compare five systems on 1,500 segments each, from FLORAS, ACL 60/60 and MCIF across twelve language pairs. Internal implementations evaluate AutoMQM translation quality, UTMOSv2 naturalness, WavLM speaker similarity/adjacent-chunk consistency, VAD start offset and word-aligned S2S ASR-StreamYAAL. Reporting a metric does not release all implementation details, raw outputs or execution code.

<!-- paper-figure:start -->
### Original report table

[![Translate page 3: quality, voice and latency](assets/paper-figure-3.png)](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=3)

Direct full-page render, with headers, units and accompanying explanation visually checked. [Provenance](assets/provenance.json). Copyright Google; not local measurements.
<!-- paper-figure:end -->

### Published evidence

Translate reports AutoMQM .64/.54 and start offset 1.83/3.20 seconds for Gemini 4/3.5, but sustained S2S YAAL 4.81/4.00 seconds. Faster onset does not imply lower ongoing word lag. Live reports OmniInteract Global IA-QTF1 .620; competitors are literature scores, not a unified rerun. Deployment and partner prototypes are described, but no quantified production randomized A/B with a traffic control is reported.

## Local review

### Boundaries and code mapping

No implementation, paid API, audio/video or weight download. Internal AutoMQM, chunking/alignment and complete raw outputs are not fully specified, so a name-matched generic scorer would not reproduce the reports. Timestamp subtraction without a speech model is not real-time speech capability.

### Same-topic comparison

The Chinese and English [RSLiveBench-UAV write-ups](../2611.14953-rslivebench-uav-protocol/README-en.md) were read, with membership in `world-state-actions` verified. There, live means newly captured UAV scenes, rolling windows and answer embargo; here it means continuous input and timely output. Fresh data is not system latency. Its partial protocol scorer cannot replace the production API, speech-quality or semantic translation evaluation here.

### High-cost full evaluation

**Too costly; not reproduced (review DONE).** Translate alone requires at least 5×1,500=7,500 system outputs plus learned speech metrics, ASR/word alignment and internal implementations. Live adds multiple evaluations, streaming video and controlled listener/arena assessments. Closed models cannot be retrained locally on one A100/A30 or a Mac. Total API/human costs and runtime are undisclosed; no invented dollar budget. No large download, costly estimation probe, automatic retry or implementation queue.

### Sources and versions

Read the complete model card, Live pages 2–6 and Translate pages 2–5, with visual table verification. Live PDF SHA256 `77f892ee97ffe09e9a317b06753841e48d8255f62569752e44250179ddc04e0c`; Translate `2d9289acc91ffcbbb1ab7a617147d3c2fa0b77f5b0288359c84fc9bffec01d75`. The mutable card's HTML fingerprint is retained in the audit; no fabricated numbered version.
