<a id="top"></a>

<div align="center">

<img src="./assets/hero_banner.svg" width="100%" alt="Awesome Hallucinations in MLLMs Banner" />

<br />

[![Paper Explorer](https://img.shields.io/badge/Interactive-Paper%20Explorer-1B365D?style=flat-square&logo=githubpages&logoColor=white)](https://ziijianliu.github.io/awesome-Hallucinations-in-MLLMs/)
[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Papers](https://img.shields.io/badge/Papers-743%2B-4673AC?style=flat-square)](https://github.com/ZiiJianLiu/awesome-Hallucinations-in-MLLMs)
[![Updated](https://img.shields.io/badge/Updated-Dec%202026-E68A3E?style=flat-square)](https://github.com/ZiiJianLiu/awesome-Hallucinations-in-MLLMs/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-5FA3A8?style=flat-square)](./LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square)](https://github.com/ZiiJianLiu/awesome-Hallucinations-in-MLLMs/pulls)

**[🔥 News](#-news)** · **[🧭 Learning Roadmap](#-quick-start-learning-roadmap)** · **[📊 Statistics](#-publication-statistics)** · **[🔍 Taxonomy](#-hallucination-types--attribution)** · **[🧠 Causes](#-pipeline-causes-of-hallucination)** · **[🛡️ Mitigation](#️-hallucination-mitigation)** · **[🎯 Benchmarks](#-evaluation-metrics--benchmarks)** · **[🛠️ Codebases](#-popular-open-source-codebases--toolkits)** · **[🔭 Open Problems](#-open-research-problems)**

</div>

---

> [!NOTE]
> **About this repository:** Companion resource for our survey *"A Survey of Hallucinations in MLLMs: From Pipeline Taxonomy to Mitigation and Evaluation."* We organize **743 papers** (causes & analysis, mitigation methods, benchmarks, and surveys) along a unified **5-level pipeline taxonomy**: **Data → Module → Token → Model → Response**, linking every hallucination cause to the mechanisms that address it and the metrics that evaluate it.

## 🔥 News

- **`[2026.12]`** Updated the collection to **743 curated papers** (2018–2026) and launched the [Interactive Paper Explorer](https://ziijianliu.github.io/awesome-Hallucinations-in-MLLMs/).
- **`[2026.07]`** Expanded the collection past **500 papers** across mitigation methods, benchmarks, and surveys.
- **`[2026.03]`** Initial public release of **Awesome-Hallucinations-in-MLLMs**.

---

## 📑 Table of Contents

- [🧭 Quick-Start Learning Roadmap](#-quick-start-learning-roadmap)
- [📊 Publication Statistics](#-publication-statistics)
- [🔍 Hallucination Types & Attribution](#-hallucination-types--attribution)
- [🧠 Pipeline Causes of Hallucination](#-pipeline-causes-of-hallucination)
- [🛡️ Hallucination Mitigation](#️-hallucination-mitigation)
  - [Practical Selection & Effectiveness Cheat Sheet](#-practical-selection--effectiveness-cheat-sheet)
  - [Paper Lists (Collapsible)](#-mitigation-paper-lists)
- [🎯 Evaluation Metrics & Benchmarks](#-evaluation-metrics--benchmarks)
- [🛠️ Popular Open-Source Codebases & Toolkits](#-popular-open-source-codebases--toolkits)
- [🔭 Open Research Problems](#-open-research-problems)
- [📚 Surveys & Reviews](#-surveys--reviews)
- [📝 Citation](#-citation)
- [🤝 Contributing](#-contributing)

---

## 🧭 Quick-Start Learning Roadmap

New to MLLM hallucinations? Follow this curated 4-stage reading path:

| Stage | Goal | Recommended Starting Papers |
| :--- | :--- | :--- |
| **1. Foundations & Benchmarks** | Understand what object/attribute/relation/factual hallucinations are and how they are measured | [CHAIR (EMNLP'18)](https://arxiv.org/pdf/1809.02156) · [POPE (EMNLP'23)](https://arxiv.org/pdf/2305.10355) · [MME (NeurIPS'25)](https://arxiv.org/pdf/2306.13394) · [AMBER (arXiv'23)](https://arxiv.org/pdf/2311.07397) · [HallusionBench (CVPR'24)](https://arxiv.org/pdf/2310.14566) |
| **2. Inference-Time Mitigation** | Learn training-free fixes (decoding, attention calibration, visual retracing, pruning) | [VCD (CVPR'24)](https://arxiv.org/pdf/2311.16922) · [OPERA (CVPR'24)](https://arxiv.org/pdf/2311.17911) · [PAI (ECCV'24)](https://arxiv.org/pdf/2407.21771) · [MemVR (ICML'25)](https://arxiv.org/pdf/2410.03577) · [DeCo (ICLR'25)](https://arxiv.org/pdf/2410.11779) · [EAZY (ICCV'25)](https://arxiv.org/pdf/2503.07772) |
| **3. Data, Alignment & Weight Editing** | Understand how training data curation, fine-grained preference optimization, and unlearning work | [LRV-Instruction (ICLR'24)](https://arxiv.org/pdf/2306.14565) · [HalluciDoctor (CVPR'24)](https://arxiv.org/pdf/2311.13614) · [RLHF-V (CVPR'24)](https://arxiv.org/pdf/2312.00849) · [RLAIF-V (CVPR'25)](https://arxiv.org/pdf/2405.17220) · [Obliviate (AAAI'26)](https://arxiv.org/pdf/2508.04567) |
| **4. 2025–2026 Frontiers** | Explore reasoning chains, multi-image, video, audio-visual, and omni-modal hallucinations | [MMVP (CVPR'24)](https://arxiv.org/pdf/2401.06209) · [AVHBench (ICLR'25)](https://arxiv.org/abs/2410.18325) · [CMM (NeurIPS'25)](https://arxiv.org/abs/2410.12787) · [MIHBench (ACMMM'25)](https://arxiv.org/pdf/2508.00726) · [MIRAGE (NeurIPS'25)](https://arxiv.org/abs/2505.24238) · [OmniDPO (AAAI'26)](https://arxiv.org/abs/2509.00723) |

---

## 📊 Publication Statistics

<p align="center">
  <img src="./assets/repo_trends_2026.svg" width="90%" alt="MLLM Hallucination Literature Growth 2023-2026" />
</p>

<p align="center">
  <img src="./method_tree.png" width="92%" alt="Representative Mitigation Methods Timeline (2023-2026)" />
</p>

*Summary of curated papers by publication year (last updated December 2026).*

| Year | Causes & Analysis | Mitigation Methods | Evaluation Benchmarks | Surveys & Reviews | **Total Papers** |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **2018** | 0 | 0 | 1 | 0 | **1** |
| **2022** | 0 | 0 | 0 | 1 | **1** |
| **2023** | 0 | 17 | 17 | 3 | **37** |
| **2024** | 0 | 97 | 52 | 7 | **156** |
| **2025** | 0 | 138 | 25 | 16 | **179** |
| **2026** | 43 | 266 | 50 | 10 | **369** |
| **Total** | **43** | **518** | **145** | **37** | **743** |

> [!NOTE]
> Years denote the initial arXiv release (or conference acceptance year where no preprint date is listed). Counts reflect papers curated in this repository rather than field-wide research progress.

<p align="right"><a href="#top">⬆ Back to Top</a></p>

---

## 🔍 Hallucination Types & Attribution

<p align="center">
  <img src="./assets/fig3_types.png" width="90%" alt="Four Types of Multimodal Hallucinations" />
</p>

A core analytical question is **which hallucinations are inherited from the LLM backbone** versus **which arise from multimodal input**. Following Section II-C and Table II of our survey:

| Origin Group | Representative Phenomena | Diagnostic Control |
| :--- | :--- | :--- |
| **Inherited from language backbone** | Factual errors · Error accumulation (snowballing) · Sampling errors | Text-only query with entity name supplied; clean vs. corrupted dialogue history |
| **Inherited & amplified by visual input** | Sycophancy · Positional decay over visual tokens · Language priors over evidence | Matched image vs. text premise tests; token reordering; image removal/perturbation |
| **Specific to multimodal input** | Co-occurrence object hallucination · Encoder blind spots · Projection loss · Cross-input / cross-modal interference | Adversarial POPE & masked images; CLIP-blind pairs; multi-image & audio-visual conflict tests |

---

## 🧠 Pipeline Causes of Hallucination

<p align="center">
  <img src="./hall_cause.png" width="92%" alt="Five-Level Pipeline Causes of Hallucination in MLLMs" />
</p>

We follow the exact **data-flow order** of an MLLM pipeline, from training data to the generated response:

| Pipeline Level | Key Causes | Core Mechanism |
| :--- | :--- | :--- |
| **1. Data-Level** *(Training Corpus)* | Limited / Noisy Supervision · Data Bias / Priors | Captions mention absent objects or exceed what the encoder can ground; stereotypical co-occurrence pairs skew generation. |
| **2. Module-Level** *(Encoder & Projector)* | Limited Resolution / Blind Spots · Inadequate Projection | Fixed-resolution resizing obscures small details; modality projection loses, distorts, or misaligns visual tokens. |
| **3. Token-Level** *(Internal Processing)* | Cross-Modal Attention Sparsity · Visual Token Redundancy | Text tokens dominate attention over visual cues; excessive or noisy visual patches dilute grounded evidence. |
| **4. Model-Level** *(Architecture & Objective)* | Suboptimal Training Objective · Sampling Stochasticity | Next-token objectives reward plausibility over truth; decoding randomness selects unsupported low-probability tokens. |
| **5. Response-Level** *(Context & Generation)* | Sycophancy · Contextual Inertia (Snowballing) | Models agree with false user premises; an early unsupported claim propagates and compounds across later tokens/turns. |

<details>
<summary><strong>🔬 Hallucination Causes, Attribution &amp; Diagnostic Analysis (43 papers)</strong> &nbsp;<em>(click to expand)</em></summary>

| Paper | Pub | Date | Key Finding / Diagnostic Focus |
| :--- | :---: | :---: | :--- |
| [Detecting Hallucinations in SpeechLLMs at Inference Time Using Attention Maps](https://arxiv.org/abs/2604.19565) | **ACL-F'26** | 2026.01.01 | Hallucinations in Speech Large Language Models (SpeechLLMs) pose significant risks, yet existing detection methods typically rely on goldstandard outputs that are costly or impractical to obtain. |
| [Attribution-Guided Multi-Object Hallucination and Bias Detection in Vision-Language Models](https://doi.org/10.18653/v1/2026.eacl-long.210) | **EACL'26** | 2026.01.01 | Analyzes multi-object hallucination and object-name repetition bias in VLMs where language priors overwhelm visual attention, proposing attribution-guided detection. |
| [When Looking Is Not Enough: Visual Attention Structure Reveals Hallucination in MLLMs](https://arxiv.org/abs/2605.11559) | arXiv'26 | 2026.05.12 | When Looking Is Not Enough: Visual Attention Structure Reveals Hallucination in MLLMs. |
| [What Makes LVLMs Hallucinate Less? Unveiling the Architectural Factors Behind Hallucination Robustness](https://arxiv.org/abs/2605.30911) | arXiv'26 | 2026.05.29 | Hallucination remains one of the key challenges undermining the reliability of Large Vision-Language Models (LVLMs). |
| [PAS](https://arxiv.org/abs/2511.11502) | **CVPR'26** | 2026.06.01 | Shows LVLMs often ignore images and rely on prior ("prelim") tokens when hallucinating, introducing a conditional mutual-information Prelim Attention Score for detection. |
| [Understanding the Role of Hallucination in Reinforcement Post-Training of Multimodal Reasoning Models](https://arxiv.org/abs/2604.03179) | **CVPR'26** | 2026.06.01 | Although many studies have reported improved performance, it remains unclear whether RL training truly enables models to learn from visual information. |
| [Beyond the Global Scores](https://arxiv.org/abs/2604.04863) | **CVPR'26** | 2026.06.01 | Large vision-language models (LVLMs) achieve strong performance on visual reasoning tasks but remain highly susceptible to hallucination. |
| [Same Attention, Different Truths](https://arxiv.org/abs/2608.07302) | **CVPR'26** | 2026.06.01 | Finds real and hallucinated objects receive equally strong mid-to-late visual attention and applies logit-lens decoding over visual attention to detect and mitigate object hallucination. |
| [Taming Hallucinations](https://arxiv.org/abs/2512.24271) | **CVPR'26** | 2026.06.01 | Taming Hallucinations: Boosting MLLMs' Video Understanding via Counterfactual Video Generation. |
| [Overthinking Causes Hallucination: Tracing Confounder Propagation in Vision Language Models](https://arxiv.org/abs/2603.07619) | **CVPR'26** | 2026.06.01 | Traces confounder propagation across intermediate layers in VLMs, showing that final-layer attention/entropy detectors miss hallucinations rooted in intermediate reasoning steps. |
| [Counterfactual Segmentation Reasoning: Diagnosing and Mitigating Pixel-Grounding Hallucination](https://arxiv.org/abs/2506.21546) | **CVPR'26** | 2026.06.01 | Existing evaluations rely almost entirely on text- or labelbased perturbations, which check only whether the predicted mask matches the queried label. |
| [Density Ridge Selective Prediction for LLM and VLM Hallucination Detection under Calibration Label Scarcity](https://arxiv.org/abs/2606.10198) | arXiv'26 | 2026.06.08 | Hallucination detection in large language and vision-language models is increasingly framed as selective prediction, where a detector assigns a confidence score and abstains when confidence is low. |
| [Rethinking the Effectiveness of Contrastive Decoding in Mitigating Hallucinations in MLLMs](https://arxiv.org/abs/2607.25196) | arXiv'26 | 2026.07.28 | Multimodal large language models frequently describe objects that are not present in an image. |
| [Role-Break in Attention Heads](https://arxiv.org/abs/2607.29412) | arXiv'26 | 2026.07.31 | Despite remarkable progress in vision-language generation, Vision-Language Models (VLMs) remain prone to hallucinations, producing content that is inconsistent with or unsupported by the input image. |
| [RECAP](https://arxiv.org/abs/2609.26093) | arXiv'26 | 2026.08.04 | We formulate relation-grounded selective prediction: accept or reject an already-produced yes/no answer by auditing its visual support, rather than treating uncertainty as evidence. |
| [Targeting the Attention Heads Behind Object Hallucination in LLaVA](https://arxiv.org/abs/2608.24966) | arXiv'26 | 2026.08.25 | Vision-language models such as LLaVA-1.5-7B often hallucinate objects absent from the image when generating captions. |
| [Stroke-Level Connectivity Verification: Grounding Vision-Language Models Against Topology Hallucination in Diagram Understanding](https://doi.org/10.1007/978-3-032-36023-6_19) | **LNCS'26** | 2026.08.26 | Stroke-Level Connectivity Verification: Grounding Vision-Language Models Against Topology Hallucination in Diagram Understanding. |
| [Does Playing it Safe Count as Faithfulness? Reassessing LVLM Hallucination Mitigation Methods](https://arxiv.org/abs/2609.01888) | arXiv'26 | 2026.09.01 | We evaluate six mitigation methods across three LVLMs and four benchmarks, including hallucination-focused evaluation and the diverse capability benchmark MMStar. |
| [Detecting Object Hallucinations in Large Vision-Language Models via Cross-Modal Attention Drifts and Mask-Based Verification](https://arxiv.org/abs/2609.02028) | arXiv'26 | 2026.09.02 | Despite recent advances in large vision-language models (LVLMs), object hallucination remains a major barrier to their reliable deployment. |
| [Two-Token Features and Small-Large Ensembles for VLM Hallucination Detection](https://arxiv.org/abs/2609.10244) | arXiv'26 | 2026.09.09 | We present our system for the SHROOM-Visions 2026 shared task on character-level VLM hallucination detection. |
| [Can We Trust Video Hallucination Detectors? VidHalLoc for Evaluating the Evaluators](https://arxiv.org/abs/2609.09895) | arXiv'26 | 2026.09.09 | Existing benchmarks mainly evaluate model hallucinations, and heterogeneous mechanisms make detector reliability difficult to compare. |
| [HIVE](https://arxiv.org/abs/2607.07507) | **LNCS'26** | 2026.09.11 | HIVE: Understanding Post-hallucination Reasoning in Vision Language Models. |
| [TruthLens](https://arxiv.org/abs/2608.05616) | **LNCS'26** | 2026.09.16 | TruthLens: Object Hallucination Detection via Self-evaluating Truthfulness Scores in LVLMs. |
| [VIHD](https://arxiv.org/abs/2605.20772) | **LNCS'26** | 2026.09.22 | VIHD: Visual Intervention-Based Hallucination Detection for Medical Visual Question Answering. |
| [Beneath the Scores](https://arxiv.org/abs/2609.28991) | arXiv'26 | 2026.09.24 | Rethinking Hallucination Evaluation for Video Understanding Models: Video understanding is increasingly performed by multi-stage LLM agents that separate temporal grounding, visual observation, and reasoning. |
| [GHOST-Q](https://arxiv.org/abs/2609.29999) | arXiv'26 | 2026.09.24 | We present GHOST-Q, a cross-precision controlled evaluation of three 8B VLM families under FP16, INT8, and NF4 across utility and hallucination-sensitive benchmarks. |
| [Detecting Clinical Hallucinations in LVLMs via Counterfactual Visual Grounding Uncertainty](https://arxiv.org/abs/2606.28520) | **LNCS'26** | 2026.09.26 | Detecting Clinical Hallucinations in LVLMs via Counterfactual Visual Grounding Uncertainty. |
| [Rethinking RAG](https://doi.org/10.1007/978-3-032-38062-3_50) | **LNCS'26** | 2026.09.26 | Rethinking RAG: Mitigating Text-Driven Hallucinations Via Feature-Level Retrieval Integration in Medical LVLMs. |
| [VideoHEDGE](https://arxiv.org/abs/2601.08557) | arXiv'26 | 2026.10.01 | Hallucinations in video-capable vision-language models (Video-VLMs) remain frequent and high-confidence, while existing uncertainty metrics often fail to align with correctness. |
| [Anatomy of a Lie](https://arxiv.org/abs/2603.15557) | **LNCS'26** | 2026.10.02 | Anatomy of a Lie: A Multi-stage Diagnostic Framework for Tracing Hallucinations in Vision-Language Models. |
| [Does Location Matter? A Black-Box Causal Audit Reveals Model-Dependent Audio Grounding in LALM Hallucination](https://arxiv.org/abs/2610.13112) | arXiv'26 | 2026.10.09 | Large audio-language models (LALMs) frequently exhibit object hallucination, affirming absent sounds. |
| [Rethinking in Spikes](https://arxiv.org/abs/2611.12901) | arXiv'26 | 2026.10.14 | Mitigating Hallucinations in MDLMs with Step-Aware Decoding: Recent advancements in multimodal diffusion language models (MDLMs) have exhibited strong global modeling capabilities through iterative refinement. |
| [Visually Irrelevant Hallucinations in Medical Vision-Language Models](https://arxiv.org/abs/2610.38389) | arXiv'26 | 2026.10.28 | We refer to these errors as visually irrelevant hallucinations and investigate them at the phrase level. |
| [Internal Stability Signals for Selective Verification and Hallucination Mitigation in Vision-Language Models](https://doi.org/10.1145/3799682.3841147) | **CIKM'26** | 2026.11.06 | Internal Stability Signals for Selective Verification and Hallucination Mitigation in Vision-Language Models. |
| [The Calibration Parabola](https://doi.org/10.1007/978-981-92-7201-3_5) | **LNCS'26** | 2026.11.08 | The Calibration Parabola: Contrastive Decoding does not Reduce Hallucination in Vision-Language Models. |
| [HalluScope](https://arxiv.org/abs/2607.21105) | **ACMMM'26** | 2026.11.09 | Existing studies primarily address this problem through coarse-grained detection. |
| [Beyond Language Priors](https://arxiv.org/abs/2609.00231) | **ACMMM'26** | 2026.11.09 | Existing research on object hallucination in multimodal large language models (MLLMs) predominantly attributes the problem to language priors such as over-reliance on textual co-occurrence statistics. |
| [PROVE](https://arxiv.org/abs/2609.29604) | **ACMMM'26** | 2026.11.09 | In medical visual question answering (VQA), hallucinations of vision-language models (VLMs) may lead to confident but incorrect responses, raising the risk of diagnostic errors. |
| [From Attention to Semantics](https://arxiv.org/abs/2611.25789) | arXiv'26 | 2026.11.19 | Large Audio-Language Models (LALMs) excel at diverse audio tasks, yet remain prone to hallucinating sound events absent from the input. |
| [UHP Detection](https://arxiv.org/abs/2608.03817) | **TMLR'26** | 2026.12.01 | Large vision--language models (LVLMs) demonstrate strong multimodal reasoning capabilities but remain prone to hallucination, where model predictions are not grounded in visual evidence. |
| [Beyond the Current Prediction](https://arxiv.org/abs/2612.04714) | arXiv'26 | 2026.12.02 | Large vision-language models (LVLMs) can confidently generate objects that are plausible under the generated context but absent from the image. |
| [When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs](https://arxiv.org/abs/2612.04517) | arXiv'26 | 2026.12.02 | While Multimodal Large Language Models (MLLMs) exhibit remarkable capabilities, they remain prone to hallucinating nonexistent objects when describing visual scenes. |
| [Measured Intervention Value Depends on the Evaluation Setting: Attribution in Discriminative VLM Hallucination Benchmarks](https://arxiv.org/abs/2612.14640) | arXiv'26 | 2026.12.09 | We measure this information as Residual Intervention Value (RIV): the held-out log-loss reduction when a label predictor also receives the intervention response (the change in the Yes-No margin). |

</details>

<p align="right"><a href="#top">⬆ Back to Top</a></p>

---

## 🛡️ Hallucination Mitigation

<p align="center">
  <img src="./assets/fig5_mitigation.png" width="92%" alt="Schematic Overview of Mitigation Strategies in the MLLM Pipeline" />
</p>

<p align="center">
  <img src="./assets/fig6_taxonomy.png" width="92%" alt="Taxonomy of Hallucination Mitigation Mechanisms" />
</p>

### ⚖️ Practical Selection & Effectiveness Cheat Sheet

A 30-second guide to picking the right mitigation level for your constraints:

```mermaid
flowchart LR
    Start["Goal: Reduce MLLM Hallucinations"] --> Q1{"Can retrain weights?"}
    Q1 -->|Yes| Q2{"Curated preference feedback?"}
    Q2 -->|Yes| M["Model-Level Alignment (RLAIF-V, OPA-DPO, RLHF-V)"]
    Q2 -->|No| D["Data-Level Curation (HalluciDoctor, PerturboLLaVA)"]
    Q1 -->|No| Q3{"Open-weight model access?"}
    Q3 -->|No| R["Response-Level & Black-Box (Woodpecker, Prompting, VAP)"]
    Q3 -->|Yes| Q4{"Fine visual detail lost pre-decoder?"}
    Q4 -->|Yes| Mod["Module-Level Fusion (DINO-HEAL, TGIF, SHIELD)"]
    Q4 -->|No| T["Token-Level Intervention (MemVR, PAI, ClearSight, KVSmooth)"]
```

Key takeaways distilled from our controlled comparison (Section IV-F, Tables IV–V):

| Scenario / Constraint | Recommended Level & Family | Key Evidence / Trade-off |
| :--- | :--- | :--- |
| **Retraining feasible & curated feedback available** | **Model-Level Preference Optimization** *(e.g., RLAIF-V, OPA-DPO, RLHF-V)* | Largest reduction in the 3-level common protocol on LLaVA-1.5-7B: **RLAIF-V `54.5% → 10.5%`** (Object HalBench) with **no additional inference cost**. |
| **Recurring corpus bias & zero inference overhead** | **Data-Level Curation** *(e.g., HalluciDoctor, Less is More, PerturboLLaVA)* | Fixes spurious associations at the source with no added latency; requires careful recall monitoring to avoid shorter answers. |
| **Fine detail lost before decoding** | **Module-Level Adjustments** *(e.g., DINO-HEAL, TGIF, SHIELD, AdaVIB)* | Restores or fuses visual features prior to the decoder; no later operation on the same representation can recover lost detail without new evidence. |
| **Fixed weights & latency-sensitive decoding** | **Token-Level Attention / Visual Retracing** *(e.g., MemVR, PAI, ClearSight, KVSmooth)* | **MemVR achieves `1.04×` greedy latency** (vs. ICD `1.08×`, VCD `2.20×`, OPERA `3.66×` in the same timing study [Zou et al.]); decoding effects can be protocol-sensitive. |
| **Closed-source / API-only general models** | **Response-Level Prompting, RAG & Post-hoc Revision** *(e.g., Woodpecker, Structured Prompting)* + **Black-box Input Perturbation** *(VAP)* | Requires no model weights (note: LURE and ARA additionally require token probabilities). |

> [!IMPORTANT]
> Always evaluate hallucination rate **jointly with recall/coverage, general capability (e.g., MMStar/MME), and added inference latency**—a model can lower hallucination simply by saying less.

### 🗂️ Mitigation Paper Lists

> [!TIP]
> Looking for a specific method, conference, or year? Try the **[Interactive Paper Explorer](https://ziijianliu.github.io/awesome-Hallucinations-in-MLLMs/)** for instant search and multi-facet filtering across all 743 papers.

<details>
<summary><strong>⚖️ Training, Alignment & Data Curation (118 papers)</strong> &nbsp;<em>(click to expand)</em></summary>

| Method | Pub | Date | Methodology |
| :--- | :---: | :---: | :--- |
| [ObjMLM](https://arxiv.org/pdf/2210.07688.pdf) | arXiv'23 | 2023.2.10 | **Pre-training**: Proposes a novel vision-language pre-training (VLP) objective to suppress hallucinations. |
| [MMCoT](https://arxiv.org/pdf/2302.00923.pdf) | arXiv'23 | 2023.2.17 | **Fine-tuning**: Adopts a two-stage fine-tuning framework, training the model to generate a CoT reasoning process before the answer. |
| [LRV-GAVIE](https://arxiv.org/pdf/2306.14565.pdf) | **ICLR'24** | 2023.6.26 | **Instruction Tuning**: Constructs a robust instruction tuning dataset with positive and negative samples to update the model. |
| [LLaVA-RLHF](https://arxiv.org/pdf/2309.14525.pdf) | **ACL-F'24** | 2023.9.25 | **RLHF**: Introduces a factually augmented mechanism, using reinforcement learning from human feedback to align the model. |
| [VOLCANO](https://arxiv.org/pdf/2311.07362.pdf) | **NAACL'24** | 2023.11.14 | **Fine-tuning**: Specifically trains the MLLM to generate self-feedback and revise its output based on it. |
| [HalluciDoctor](https://arxiv.org/pdf/2311.13614.pdf) | **CVPR'24** | 2023.11.22 | **Data Curation**: Cleans "hallucinatory toxicity" in existing visual instruction datasets and generates counterfactual data for fine-tuning. |
| [RAH-Bench](https://arxiv.org/pdf/2311.16479.pdf) | arXiv'23 | 2023.11.27 | **Instruction Tuning**: Constructs a fine-grained RAI-30k dataset and integrates the SAM model during instruction tuning. |
| [HA-DPO](https://arxiv.org/pdf/2311.16839.pdf) | **ICME'25** | 2023.11.28 | **Preference Optimization**: Constructs hallucination-aware data pairs and applies the DPO algorithm directly to update model weights. |
| [RLHF-V](https://arxiv.org/pdf/2312.00849.pdf) | **CVPR'24** | 2023.12.1 | **RLHF**: Collects fine-grained, segment-level human correctional feedback for reward modeling and PPO optimization. |
| [FGHE](https://arxiv.org/pdf/2312.01701.pdf) | arXiv'23 | 2023.12.4 | **Fine-tuning**: Uses ChatGPT to rewrite image captions for data construction and performs two-stage fine-tuning. |
| [MOCHa](https://arxiv.org/pdf/2312.03631.pdf) | arXiv'23 | 2023.12.6 | **RLHF**: Trains a reward model based on Natural Language Inference (NLI) and uses RL to fine-tune the MLLM. |
| [HACL](https://arxiv.org/pdf/2312.06968.pdf) | arXiv'23 | 2023.12.12 | **Contrastive Learning**: Introduces a hallucination-augmented contrastive learning loss function during the training phase. |
| [SILKIE](https://arxiv.org/pdf/2312.10665.pdf) | arXiv'23 | 2023.12.17 | **Preference Distillation**: Uses AI to construct the VLFeedback dataset and distills preferences into the model via DPO. |
| [KAM-CoT](https://arxiv.org/pdf/2401.12863.pdf) | arXiv'24 | 2024.1.23 | **Joint Training**: Jointly trains a language model, a vision encoder, and a Graph Neural Network (GNN) to integrate knowledge graphs for reasoning. |
| [ViGoR](https://arxiv.org/pdf/2402.06118.pdf) | **CVPR'24** | 2024.2.9 | **Reward Modeling**: Trains a fine-grained visual reward model to guide the model toward better visual alignment. |
| [IDK-Instructions](https://arxiv.org/pdf/2402.09717.pdf) | **ACL'24** | 2024.2.15 | **Instruction Tuning**: Teaches the model to actively output "I don't know" when evidence is insufficient via specialized instruction tuning. |
| [EFUF](https://arxiv.org/pdf/2402.09801.pdf) | arXiv'24 | 2024.2.15 | **Unlearning**: Proposes an efficient fine-grained unlearning framework to "forget" the tendency to hallucinate via reverse parameter updates. |
| [POVID](https://arxiv.org/pdf/2402.11411.pdf) | **NeurIPS'24** | 2024.2.18 | **Preference Fine-tuning**: Constructs a preference-based dataset to align the model with high-quality image descriptions via preference fine-tuning. |
| [Less is More](https://arxiv.org/pdf/2402.14545.pdf) | **ACL'24** | 2024.2.22 | **Instruction Tuning**: Reconstructs the fine-tuning dataset to teach the model to output the End-Of-Sequence (EOS) token early to truncate generation. |
| [AIT](https://arxiv.org/pdf/2403.10492.pdf) | **ACL'24** | 2024.3.15 | **Instruction Tuning**: Introduces adversarial instruction tuning to improve model robustness against misleading user queries. |
| [FGAIF](https://arxiv.org/pdf/2404.05046.pdf) | arXiv'24 | 2024.4.7 | **Preference Optimization**: Uses fine-grained AI feedback to construct preference data and applies DPO for alignment training. |
| [Prescribing the Right Remedy](https://arxiv.org/pdf/2404.10332.pdf) | arXiv'24 | 2024.4.16 | **Fine-tuning**: Constructs targeted repair instruction datasets for different hallucination types to perform targeted fine-tuning. |
| [FACT](https://arxiv.org/pdf/2404.11129) | arXiv'24 | 2024.4.17 | **Rationale Training**: Introduces faithful and concise reasoning rationales as supervision signals during training to enhance logical generation. |
| [TextSquare](https://arxiv.org/pdf/2404.12803) | arXiv'24 | 2024.4.19 | **Instruction Tuning**: Massively scales up text-centric visual instruction tuning data to specifically address text hallucinations in OCR tasks. |
| [HSA-DPO](https://arxiv.org/pdf/2404.14233) | arXiv'24 | 2024.4.22 | **Preference Optimization**: Proposes hallucination-aware DPO, utilizing fine-grained AI feedback to construct positive and negative pairs for weight updates. |
| [CSR](https://arxiv.org/pdf/2405.14622) | **NeurIPS'24** | 2024.5.23 | **Self-Rewarding Learning**: Proposes a self-calibrating reward mechanism enabling iterative self-generated feedback and preference alignment. |
| [HIO](https://arxiv.org/pdf/2405.15356) | arXiv'24 | 2024.5.24 | **Contrastive Tuning**: Introduces a hallucination-inducing mechanism during training to construct sample pairs for parameter optimization. |
| [RLAIF-V](https://arxiv.org/pdf/2405.17220) | **CVPR'25** | 2024.5.27 | **RLAIF**: Utilizes fine-grained feedback from open-source AIs to build a preference dataset and updates weights using alignment algorithms. |
| [HALVA](https://arxiv.org/pdf/2405.18654) | arXiv'24 | 2024.5.28 | **Contrastive Tuning**: Constructs hard negative samples via data augmentation and introduces a contrastive loss to strengthen visual grounding. |
| [mDPO](https://arxiv.org/pdf/2406.11839) | arXiv'24 | 2024.6.17 | **Preference Optimization**: Proposes a conditional preference optimization algorithm to reduce hallucinations without degrading general capabilities. |
| [BDHS](https://arxiv.org/pdf/2407.02477) | arXiv'24 | 2024.7.2 | **Fine-tuning**: Systematically builds datasets covering various alignment strategies to empirically verify their impact on hallucinations. |
| [REVERIE](https://arxiv.org/pdf/2407.11422) | **ECCV'24** | 2024.7.16 | **Instruction Tuning**: Constructs a reflective instruction dataset to teach the model to perform internal visual fact-checking before outputting answers. |
| [MHR](https://arxiv.org/pdf/2408.00550) | arXiv'24 | 2024.8.1 | **Instruction Tuning**: Builds a correctional dataset specifically for multilingual scenarios to mitigate cross-lingual hallucinations caused by language bias. |
| [CLIP-DPO](https://arxiv.org/pdf/2408.10433) | arXiv'24 | 2024.8.19 | **Preference Optimization**: Uses a pre-trained CLIP model directly as an AI judge to generate preference pairs for DPO training. |
| [RoVRM](https://arxiv.org/pdf/2408.12109) | arXiv'24 | 2024.8.22 | **Reward Modeling**: Optimizes a visual reward model using auxiliary text-only preference data during RLHF to enhance hallucination discrimination. |
| [See or Guess](https://arxiv.org/pdf/2408.16809) | arXiv'24 | 2024.8.29 | **Regularization Training**: Introduces a counterfactual regularization term during training to force distinction between seen visuals and guessed priors. |
| [FaithD2T](https://arxiv.org/pdf/2409.03961) | arXiv'24 | 2024.9.6 | **Fine-tuning**: Constructs a multimodal factual consistency dataset and fine-tunes the model to improve faithfulness in data-to-text generation. |
| [HELPD](https://arxiv.org/pdf/2409.20429) | arXiv'24 | 2024.9.30 | **Feedback Learning**: Proposes a fine-tuning framework combining vision-enhanced penalty decoding with hierarchical feedback learning for behavior alignment. |
| [OHD-Caps](https://arxiv.org/pdf/2410.03176) | **EMNLP'24** | 2024.10.4 | **Pre-training Intervention**: Cleans and rewrites captions in CLIP pre-training data to reduce object hallucinations at the vision-language source. |
| [Fine-Grained Verifiers](https://arxiv.org/pdf/2410.14148) | arXiv'24 | 2024.10.18 | **Preference Modeling**: Formulates preference modeling as a next-token prediction task to update the model using fine-grained verifier data. |
| [MFPO](https://arxiv.org/pdf/2410.15334) | arXiv'24 | 2024.10.20 | **Preference Optimization**: Proposes a modality-fair preference optimization algorithm to balance penalties and prevent language prior dominance. |
| [V-DPO](https://arxiv.org/pdf/2411.02712) | **EMNLP'24** | 2024.11.5 | **Preference Optimization**: Uses a vision-guided mechanism to construct high-quality positive and negative preference pairs for DPO. |
| [HDPO](https://arxiv.org/pdf/2411.10436) | arXiv'24 | 2024.11.15 | **Preference Optimization**: Generates targeted preference data specifically for hallucinations and applies DPO to penalize hallucination-prone features. |
| [Verb Mirage](https://arxiv.org/pdf/2412.04939) | arXiv'24 | 2024.12.6 | **Instruction Tuning**: Constructs a dataset targeting verb concept hallucinations and applies specific instruction tuning to correct action biases. |
| [TPO](https://arxiv.org/pdf/2412.14487) | arXiv'24 | 2024.12.19 | **Preference Optimization**: Proposes a token-level preference optimization strategy based on self-calibrated visual-anchored rewards. |
| [SENA](https://arxiv.org/pdf/2412.15650) | arXiv'24 | 2024.12.20 | **Self-Evolution Learning**: Automatically generates and filters high-quality alignment data through an iterative self-evolution mechanism. |
| [OPA-DPA](https://arxiv.org/search/cs?query=hallucination+vision+&searchtype=all&abstracts=show&order=-announced_date_first&size=50) | **CVPR'25** | 2025.1.16 | **Preference Optimization**: Demonstrates the critical role of on-policy data in DPO and constructs on-policy preference data to update parameters. |
| [CHiP](https://arxiv.org/pdf/2501.16629) | arXiv'25 | 2025.1.28 | **Preference Optimization**: Proposes cross-modal hierarchical DPO to penalize global image-text matching and local object features at different levels. |
| [RE-ALIGN](https://arxiv.org/pdf/2502.13146) | arXiv'25 | 2025.2.18 | **Preference Optimization**: Introduces Retrieval-Augmented Generation (RAG) into preference data construction to guide DPO training. |
| [Symmetrical Visual Contrastive Optimization](https://arxiv.org/pdf/2502.13928) | arXiv'25 | 2025.2.19 | **Contrastive Optimization**: Proposes symmetrical visual contrastive optimization using minimal contrastive images for alignment fine-tuning. |
| [PerturboLLaVA](https://arxiv.org/pdf/2503.06486) | arXiv'25 | 2025.3.9 | **Visual Perturbation Training**: Introduces subtle visual perturbations during training forward passes to force the learning of robust visual representations. |
| [HLPU](https://arxiv.org/pdf/2503.20673) | arXiv'25 | 2025.3.27 | **Negative Sample Fine-tuning**: Builds a low-level visual hallucination database and applies negative sampling to enhance awareness of low-level features. |
| [Critique Before Thinking](https://arxiv.org/pdf/2505.07172) | arXiv'25 | 2025.5.12 | **Instruction Tuning**: Adopts rationale-augmented instruction tuning to teach the model to generate critique logic before providing an answer. |
| [OViP](https://arxiv.org/pdf/2505.15963) | arXiv'25 | 2025.5.21 | **Preference Learning**: Proposes an online preference learning framework to dynamically generate preference pairs during training. |
| [BIMA](https://arxiv.org/pdf/2505.24649) | arXiv'25 | 2025.5.30 | **Maximum Likelihood Learning**: Employs a bijective maximum likelihood learning approach to suppress hallucinations by optimizing joint probability distributions. |
| [EMPO](https://arxiv.org/pdf/2506.04039) | arXiv'25 | 2025.6.4 | **Preference Optimization**: Proposes entity-centric multimodal preference optimization, focusing penalty granularity precisely on specific visual entity tokens. |
| [TL-DPO](https://arxiv.org/pdf/2506.11417) | arXiv'25 | 2025.6.13 | **Target-Localized DPO**: Stops learning redundant backgrounds and forces weight updates to focus exclusively on target areas causing hallucinations. |
| [Seeing is Believing](https://arxiv.org/abs/2506.20168) | **NeurIPS'25** | 2025.06.24 | **GRPO Uncertainty Calibration**: Trains MLLMs with GRPO and an uncertainty-aware reward to abstain on degraded OCR regions rather than hallucinating. |
| [SEED](https://arxiv.org/pdf/2507.04680) | arXiv'25 | 2025.7.7 | **Knowledge Distillation**: Identifies and purges hallucinated samples from fine-tuning data, using the refined high-quality data for knowledge distillation. |
| [ReLoop](https://arxiv.org/pdf/2507.04943) | arXiv'25 | 2025.7.7 | **Closed-loop Training**: Proposes a closed-loop framework where the model generates predictions, performs backward verification, and uses errors as training signals. |
| [Obliviate](https://arxiv.org/pdf/2508.04567) | **AAAI'26** | 2025.8.6 | **Bias Unlearning**: Analyzes object biases introduced during pre-training and debiases the model using a reverse objective function during fine-tuning. |
| [TARS](https://arxiv.org/pdf/2507.21584) | arXiv'25 | 2025.8.9 | **Adaptive Preference Strategy**: Adopts an adaptive MinMax Token preference strategy to dynamically adjust reward allocation. |
| [CHAIR-DPO](https://arxiv.org/pdf/2508.20181) | arXiv'25 | 2025.8.27 | **Object-Aware DPO**: Integrates the CHAIR metric, utilizing object-level matching scores as the preference reward for DPO. |
| [VPFC](https://arxiv.org/pdf/2509.00371) | arXiv'25 | 2025.8.30 | **Decoupled Fine-Tuning**: Distinguishes "omission" and "fabrication" hallucination causes and constructs respective fine-tuning data for decoupled training. |
| [OmniDPO](https://arxiv.org/abs/2509.00723) | **AAAI'26** | 2025.09.01 | **Omni-Modal DPO**: Constructs targeted audio-visual preference pairs to suppress cross-modal hallucinations in omni-modal models. |
| [SCPO](https://arxiv.org/pdf/2509.24491) | arXiv'25 | 2025.9.29 | **Curriculum Preference Optimization**: Proposes semantic curriculum preference optimization, training the model in increasing difficulty to smoothly eliminate hallucinations. |
| [Unified Mitigation](https://arxiv.org/pdf/2511.17254v2) | arXiv'25 | 2025.11.21 | **Unified Alignment Framework**: Proposes a universal training framework across multiple alignment formats (e.g., DPO, PPO) to eliminate vision-language biases. |
| [Attention Guided Alignment](https://arxiv.org/pdf/2511.17793v1) | arXiv'25 | 2025.11.21 | **Attention-Guided Alignment**: Introduces an attention-based regularization term during fine-tuning to force the model to align with correct visual regions. |
| [Optimizing LVLMs with On-Policy Data](https://arxiv.org/pdf/2512.00706v1) | arXiv'25 | 2025.11.30 | **On-Policy Optimization**: Emphasizes using on-the-fly model-generated data for alignment fine-tuning to mitigate distribution shifts. |
| [Mitigating Object and Action Hallucinations](https://arxiv.org/pdf/2512.04356v1) | arXiv'25 | 2025.12.04 | **Contrastive Alignment**: Constructs multimodal action and object contrastive data via self-augmentation for alignment training. |
| [Cost-efficient Difficulty-aware Preference Optimization](https://arxiv.org/pdf/2601.00623v1) | arXiv'26 | 2026.01.02 | **Difficulty-Aware DPO**: Introduces a difficulty-aware mechanism for low-cost preference optimization, prioritizing hard hallucination samples. |
| [Beyond Superficial Unlearning](https://arxiv.org/pdf/2601.16527v1) | arXiv'26 | 2026.01.23 | **Robust Unlearning**: Proposes a sharpness-aware unlearning mechanism to thoroughly erase deep associations causing hallucinations in model parameters. |
| [IRIS](https://arxiv.org/pdf/2602.01769) | arXiv'26 | 2026.02.02 | **On-Policy Preference Optimization**: Sifts self-generated pairs with continuous implicit rewards that expose fine-grained modal competition. |
| [Seeing Through the Chain](https://arxiv.org/pdf/2602.03380) | arXiv'26 | 2026.02.03 | **CoT Preference Optimization**: Compresses redundant reasoning tokens and applies contrastive preference optimization to hallucination-inducing traces. |
| [HII-DPO](https://arxiv.org/pdf/2602.10425) | arXiv'26 | 2026.02.11 | **Counterfactual Preference Alignment**: Synthesizes scene-conditioned hallucination-inducing images to construct fine-grained preference pairs. |
| [MIRROR](https://arxiv.org/pdf/2602.18746) | arXiv'26 | 2026.02.21 | **Reflective Supervision**: Trains closed-loop drafting, critique, region verification, and revision with the ReflectV multi-turn dataset. |
| [CCCaption](https://arxiv.org/pdf/2602.21655) | arXiv'26 | 2026.02.25 | **Dual-Reward Reinforcement Learning**: Jointly rewards visual completeness and penalizes hallucinated sub-caption claims. |
| [Hallucination-Resistant Multimodal Content Generation](https://doi.org/10.1016/j.inffus.2025.103783) | **Information Fusion'26** | 2026.03 | **Knowledge-Graph Reinforcement Learning**: Grounds multimodal generation in structured knowledge and optimizes graph-based rewards to suppress unsupported content. |
| [MoD-DPO](https://arxiv.org/pdf/2603.03192) | arXiv'26 | 2026.03.03 | **Modality-Decoupled DPO**: Enforces sensitivity to relevant modalities and invariance to irrelevant audiovisual corruption while debiasing language priors. |
| [Adaptive Hallucination Alleviation](https://doi.org/10.1609/aaai.v40i32.39955) | **AAAI'26** | 2026.03.14 | **Severity-Guided DPO**: Selects hallucination-oriented samples, assigns severity-specific loss weights, and modulates localized visual attention during HD-DPO. |
| [EchoBat](https://doi.org/10.1609/aaai.v40i42.40875) | **AAAI'26** | 2026.03.14 | **Audiovisual Preference Optimization**: Builds temporally grounded video preferences from visual and audio evidence and improves supervision with echo-layered keyframe sampling. |
| [FINER-Tuning](https://arxiv.org/pdf/2603.17662) | arXiv'26 | 2026.03.18 | **Fine-Grained DPO**: Trains on hard negative queries spanning object, attribute, and relation mismatches to reduce subtle hallucinations. |
| [VRE](https://arxiv.org/pdf/2603.26348) | arXiv'26 | 2026.03.27 | **Self-Evolving Visual Re-Examination**: Learns reflection traces that reactivate late-stage visual verification during long-chain reasoning. |
| [AVES-DPO](https://arxiv.org/pdf/2604.24395) | arXiv'26 | 2026.04.27 | **Verified Self-Correction DPO**: Builds in-distribution preference pairs through consensus diagnosis and model-native self-correction. |
| [OSCAR](https://arxiv.org/pdf/2605.00323) | arXiv'26 | 2026.05.01 | **Online Self-Calibration**: Uses tree search and dual-granularity rewards to generate online preference data for iterative DPO. |
| [UE-DPO](https://arxiv.org/pdf/2605.04874) | arXiv'26 | 2026.05.06 | **Uncertainty-Aware DPO**: Concentrates learning pressure on visually deficient tokens using token-level epistemic uncertainty. |
| [Stage-wise Preference Optimization](https://arxiv.org/pdf/2605.16411) | arXiv'26 | 2026.05.13 | **Failure-Boundary DPO**: Progressively constructs minimally perturbed preference pairs around spatial, relational, OCR, and false-premise errors. |
| [Emphasizing Image-Negative Tokens](https://arxiv.org/pdf/2605.21300) | arXiv'26 | 2026.05.20 | **Visual-Dependence Reweighting**: Reweights training tokens by image dependence and filters hallucination-prone samples. |
| [RC-DPO](https://arxiv.org/pdf/2605.27906) | arXiv'26 | 2026.05.27 | **Reasoning-Conditioned DPO**: Separately optimizes CoT quality by contrasting the same answer under grounded and pruned reasoning traces. |
| [P²-DPO](https://arxiv.org/pdf/2606.03376) | arXiv'26 | 2026.06.02 | **Perceptual Processing DPO**: Learns on-policy focus-and-enhance preferences with calibration loss for visually causal token generation. |
| [VGL-DPO](https://doi.org/10.1145/3796715) | **TOMM'26** | 2026.06.24 | **Vision-Guided Lexical DPO**: Reweights positive words by visual relevance and adapts the negative preference loss using lexical importance differences. |
| [VIGIL](https://arxiv.org/pdf/2606.26387) | arXiv'26 | 2026.06.24 | **Counterfactual Visual Alignment**: Penalizes confidence under masked visual attention to maximize visual information gain during RL post-training. |
| [ViPSy](https://arxiv.org/pdf/2606.28401) | arXiv'26 | 2026.06.24 | **Vision-Driven Preference Synthesis**: Derives recurring visual cues across aligned image variants and conditions policy-native rollouts on them. |
| [Reflect-R1](https://arxiv.org/pdf/2606.27922) | arXiv'26 | 2026.06.26 | **Stage-Decoupled Reinforcement Learning**: Trains intuition, evidence verification, and arbitration stages independently for long-video self-correction. |
| [OPPO](https://arxiv.org/pdf/2606.29805) | arXiv'26 | 2026.06.29 | **Evidence-Strength Preference Optimization**: Orders preference views by visual-evidence strength and adds span- and token-level regularization. |
| [ADAPT](https://arxiv.org/pdf/2606.31054) | arXiv'26 | 2026.06.30 | **Attention Dynamics Alignment**: Combines cross-attention anchors, online drift correction, and visual-attention-guided DPO. |
| [CORAL](https://arxiv.org/pdf/2607.03647) | arXiv'26 | 2026.07.04 | **Hard-Negative Contrastive Training**: Penalizes answer invariance under medically plausible but visually incorrect image substitutions. |
| [Groc-PO](https://arxiv.org/pdf/2607.13712) | arXiv'26 | 2026.07.15 | **Grounded Context Preference Optimization**: Assigns stage-specific preferences to object grounding, contextual grounding, and grounded reasoning. |
| [What Does Anti-Hallucination Training...](https://arxiv.org/abs/2611.25814) | arXiv'26 | 2026.11.19 | **What Does Anti-Hallucination Training...**: Preference training is the standard recipe for reducing object hallucination in vision-language models, and each new method reports a lower CHAIR score. |
| [SAVOR](https://arxiv.org/abs/2609.16601) | arXiv'26 | 2026.11.27 | **SAVOR**: Addresses hallucination in multimodal large language models. |
| [From Squeezing to Grounding](https://arxiv.org/abs/2612.24442) | arXiv'26 | 2026.12.15 | **From Squeezing to Grounding**: We propose Visual Guided Direct Preference Optimization (VGDPO), which relaxes negative updates on rejected responses according to multimodal squeezing risk. |

| [Adversarial Orthogonal Disentanglement for LVLM Hallucination Mitigation](https://arxiv.org/abs/2605.25377) | arXiv'26 | 2026.05.25 | **Alignment / Tuning**: Large Vision-Language Models (LVLMs) have advanced multimodal understanding, yet their reliability is limited by hallucination, where generated content conflicts with visual facts. |
| [VES-RFT](https://doi.org/10.1109/cvpr54509.2026.00392) | **CVPR'26** | 2026.06.01 | **Alignment / Tuning**: Vision-Language Models (VLMs) often over-rely on linguistic priors even when images are provided, leading to object hallucinations. |
| [Internalizing Visual Retracing](https://doi.org/10.1109/icme66108.2026.11791757) | **ICME'26** | 2026.07.01 | **Alignment / Tuning**: Existing mitigation strategies face a dilemma: inference-time interventions incur high latency, while training-based methods rely on expensive, style-inconsistent external supervision. |
| [Looking Back and Forth](https://arxiv.org/abs/2603.07048) | **LNCS'26** | 2026.09.14 | Looking Back and Forth: Cross-Image Attention Calibration and Attentive Preference Learning for Multi-image Hallucination Mitigation. |
| [Context Blindness in DPO](https://arxiv.org/abs/2608.12158) | **LNCS'26** | 2026.09.15 | Context Blindness in DPO: Mitigating Object Hallucination in MLLMs via Context-Calibrated Preference Optimization. |
| [Contrastive-Guided Self-supervised Latent Visual Reasoning for Hallucination Mitigation](https://doi.org/10.1007/978-3-032-37490-5_28) | **LNCS'26** | 2026.09.16 | **Alignment / Tuning**: Contrastive-Guided Self-supervised Latent Visual Reasoning for Hallucination Mitigation. |
| [DEEPO](https://arxiv.org/abs/2609.28570) | arXiv'26 | 2026.09.23 | **Alignment / Tuning**: Dual-Entropy Enhanced Policy Optimization for Hallucination in MLLMs: Reinforcement learning (RL) is widely used to sharpen reasoning in multimodal large language models (MLLMs), yet its effect on hallucination is uneven. |
| [MergeHEIR](https://arxiv.org/abs/2609.32422) | arXiv'26 | 2026.09.26 | **Alignment / Tuning**: Mitigating Multimodal Hallucinations as the Tax of Model Merging: Model merging consolidates task-specialized experts into a single deployable model. |
| [Hallucination Reduction for LLM-Based Audio Understanding via Multimodal Direct Preference Optimization](https://arxiv.org/abs/2610.04004) | arXiv'26 | 2026.10.02 | **Alignment / Tuning**: Large Audio Language Models (LALMs) are prone to hallucinating and over-relying on text priors when simultaneously presented with audio and text inputs. |
| [DVLA](https://doi.org/10.1145/3767308.3836086) | **ACMMM'26** | 2026.11.09 | DVLA: A Dynamic Vision-Language Alignment Framework for Mitigating Hallucination in LVLMs. |
| [Mitigating Hallucinations in Large Multimodal Reasoning Models by Regulating Parametric Prior Drift](https://doi.org/10.1145/3767308.3835890) | **ACMMM'26** | 2026.11.09 | **Alignment / Tuning**: However, they remain highly vulnerable to multimodal hallucinations over extended reasoning trajectories. |
| [VEPO](https://arxiv.org/abs/2611.18096) | arXiv'26 | 2026.11.13 | **Alignment / Tuning**: Large vision-language models (LVLMs) achieve strong multimodal performance, yet they remain prone to object hallucination---generating answers that are linguistically fluent but visually ungrounded. |
| [SARGO](https://arxiv.org/abs/2611.19388) | arXiv'26 | 2026.11.14 | **Alignment / Tuning**: Vision-language models remain susceptible to visual hallucinations, often mixing grounded information with unsupported claims in the same response. |
| [GEM-MM](https://arxiv.org/abs/2611.20016) | arXiv'26 | 2026.11.15 | **Alignment / Tuning**: Reducing VLM Hallucination with Entropy-Guided Preference Alignment: Vision-language models (VLMs) are routinely aligned with offline pairwise RLHF objectives, but multimodal preference data is scarce and treats every response token as equally informative. |
| [Beyond Seeing](https://arxiv.org/abs/2611.20478) | arXiv'26 | 2026.11.16 | **Alignment / Tuning**: Large vision-language models can produce fluent responses containing objects, attributes, or relations unsupported by the image. |
| [More Powerful, Less Verifiable? Mitigating Hard-to-Verify Hallucinations in MLLM's Reinforcement Learning](https://arxiv.org/abs/2611.32055) | arXiv'26 | 2026.11.24 | **Alignment / Tuning**: However, emerging evidence suggests that reward optimization can produce outputs whose errors are harder for humans to detect. |
| [Seeing Only What Exists](https://arxiv.org/abs/2612.00656) | arXiv'26 | 2026.12.01 | **Alignment / Tuning**: Vision-Language Models (VLMs) such as CLIP achieve strong performance in zero-shot recognition, but often suffer from hallucination, assigning high confidence to visual attributes absent from the image. |
</details>

<details>
<summary><strong>🎛️ Decoding Strategies (118 papers)</strong> &nbsp;<em>(click to expand)</em></summary>

| Method | Pub | Date | Methodology |
| :--- | :---: | :---: | :--- |
| [HallE-Switch](https://arxiv.org/pdf/2310.01779.pdf) | arXiv'23 | 2023.10.3 | **Inference Intervention**: Introduces a control parameter during decoding to force switching between pure contextual description and parameterized knowledge imagination. |
| [VCD](https://arxiv.org/pdf/2311.16922.pdf) | **CVPR'24** | 2023.11.28 | **Contrastive Decoding**: Penalizes decoding by contrasting the logit output distributions of original and distorted images during inference. |
| [MARINE](https://arxiv.org/pdf/2402.08680.pdf) | **CVPR'24** | 2024.2.13 | **Inference Guidance**: Introduces Classifier-Free Guidance (CFG) during inference to amplify the influence of visual features in the generation process. |
| [CGD](https://arxiv.org/pdf/2402.15300.pdf) | arXiv'24 | 2024.2.23 | **External Guided Decoding**: Introduces an external CLIP model to score and guide candidate tokens during decoding to improve image-text consistency. |
| [IBD](https://arxiv.org/pdf/2402.18476.pdf) | **ECCV'24** | 2024.2.28 | **Image-Biased Decoding**: Penalizes pure language priors by contrasting the logits of inputs with and without images. |
| [HALC](https://arxiv.org/pdf/2403.00425.pdf) | **ICML'24** | 2024.3.1 | **Focal Contrastive Decoding**: Proposes adaptive focal-contrast decoding to fine-grainedly suppress hallucinations at the local token level. |
| [M3ID](https://arxiv.org/pdf/2403.14003.pdf) | **CVPR'24** | 2024.3.20 | **Visual Information Contrast**: Introduces a visual grounding mechanism during decoding to correct biases by contrasting different information streams. |
| [ICD](https://arxiv.org/pdf/2403.18715.pdf) | **ACL-F'24** | 2024.3.27 | **Instruction Contrastive Decoding**: Constructs positive and negative instructions, contrasting their logits during inference to guide decoding. |
| [CODE](https://arxiv.org/pdf/2406.01920v1) | arXiv'24 | 2024.6.4 | **Contrastive Decoding**: Contrasts logit distributions based on the original image versus self-generated descriptions to penalize text-reliant tokens. |
| [Residual Visual Decoding](https://arxiv.org/pdf/2407.00569) | **ACL'24** | 2024.6.30 | **Residual Decoding**: Introduces residual visual connections to add early visual features directly into subsequent decoding computations. |
| [VACoDe](https://arxiv.org/pdf/2408.05337) | arXiv'24 | 2024.7.26 | **Visual Augmented Contrastive Decoding**: Contrasts the logits of visually augmented images and original images to penalize inconsistent generations. |
| [SID](https://arxiv.org/pdf/2408.02032) | arXiv'24 | 2024.8.4 | **Self-Introspective Decoding**: Filters hallucinated words by comparing the confidence of different generation paths via the model's own introspective mechanism. |
| [LCD](https://arxiv.org/pdf/2408.04664) | arXiv'24 | 2024.8.6 | **Language Contrastive Decoding**: Constructs an image-free text input as a negative reference and subtracts language prior scores during logit calculation. |
| [LQCD](https://arxiv.org/pdf/2408.11261) | arXiv'24 | 2024.8.21 | **Contrastive Decoding**: Introduces language contrastive decoding to weaken misleading priors from user prompts to combat sycophancy-induced hallucinations. |
| [ConVis](https://arxiv.org/pdf/2408.13906) | **AAAI'25** | 2024.8.25 | **Visualized Contrastive Decoding**: Uses attention visualization to locate hallucination regions and constructs interference images for contrastive decoding. |
| [RBD](https://arxiv.org/pdf/2409.06485) | arXiv'24 | 2024.9.10 | **Re-Balancing Contrastive Decoding**: Dynamically adjusts the logit weight distribution of text and image features during inference. |
| [TCD](https://arxiv.org/pdf/2409.16597) | arXiv'24 | 2024.9.25 | **Temporal Contrastive Decoding**: Suppresses event hallucinations by contrasting output probabilities between full and truncated videos. |
| [SGD](https://arxiv.org/pdf/2410.13321) | arXiv'24 | 2024.10.17 | **Summary-Guided Decoding**: Utilizes image summaries as guidance signals to intervene in output probabilities for contextual consistency. |
| [CATCH](https://arxiv.org/pdf/2411.12713) | arXiv'24 | 2024.11.19 | **Adaptive Contrastive Decoding**: Dynamically switches contrastive penalty intensity based on local token features. |
| [VaLiD](https://arxiv.org/pdf/2411.15839) | arXiv'24 | 2024.11.24 | **Layer Fusion Contrastive Decoding**: Fuses deep and shallow visual signals for contrast to penalize language hallucinations during decoding. |
| [From Uncertainty to Trust](https://arxiv.org/pdf/2412.06474) | arXiv'24 | 2024.12.9 | **Dropout-Guided Decoding**: Utilizes uncertainty mechanisms to dynamically drop high-uncertainty tokens during generation. |
| [VCD Analysis](https://arxiv.org/pdf/2412.06775) | arXiv'24 | 2024.12.9 | **Mechanism Optimization**: Analyzes visual contrastive decoding and optimizes hyperparameters and sampling distributions to enhance suppression. |
| [VORD](https://arxiv.org/pdf/2412.15739) | arXiv'24 | 2024.12.20 | **Visual Ordinal Calibration**: Directly post-processes and calibrates logits during generation to mitigate overconfidence. |
| [IMCCD](https://arxiv.org/pdf/2501.01926) | arXiv'25 | 2025.1.3 | **Correlation Calibration Decoding**: Dynamically adjusts the correlation weights between text token generation probabilities and visual inputs. |
| [IFCD](https://arxiv.org/pdf/2502.01056) | arXiv'25 | 2025.2.3 | **Internal Fact Contrastive Decoding**: Extracts internally generated facts as references for contrastive decoding to suppress over-extrapolation. |
| [DeGF](https://arxiv.org/pdf/2502.06130) | **ICLR'25** | 2025.2.10 | **Self-Correcting Decoding**: Introduces a generative feedback loop to detect and correct the probability distribution of the current token in real time. |
| [Octopus](https://arxiv.org/pdf/2503.00361) | **CVPR'25** | 2025.3.1 | **Dynamic Contrastive Decoding**: Adaptively adjusts the contrastive penalty based on image complexity and local token features. |
| [Decoupling Contrastive Decoding](https://arxiv.org/pdf/2504.08809) | arXiv'25 | 2025.4.9 | **Decoupled Contrastive Decoding**: Decouples language penalties from visual enhancements in CD to handle complex hallucinations. |
| [ECD](https://arxiv.org/pdf/2504.12137) | arXiv'25 | 2025.4.16 | **Efficient Contrastive Decoding**: Combines probabilistic detection, triggering contrastive calculations only for tokens with high hallucination risks. |
| [CICD](https://arxiv.org/pdf/2505.10634) | arXiv'25 | 2025.5.20 | **Cross-Image Contrastive Decoding**: Losslessly suppresses language priors by contrasting logits from semantically similar but visually different images. |
| [ED](https://arxiv.org/pdf/2505.17529) | arXiv'25 | 2025.5.23 | **Attention-Guided Ensemble Decoding**: Integrates multiple generation paths processed with different attention masks. |
| [C-PMI](https://arxiv.org/pdf/2505.19678) | arXiv'25 | 2025.5.26 | **Mutual Information Calibration Decoding**: Reshapes candidate token probabilities by quantifying image-text Conditional Pointwise Mutual Information (PMI). |
| [RVCD](https://arxiv.org/pdf/2505.20569) | arXiv'25 | 2025.5.29 | **Retrieval Visual Contrastive Decoding**: Contrasts logits from the original image and retrieved similar reference images to highlight core facts. |
| [SECOND](https://arxiv.org/pdf/2506.08391) | arXiv'25 | 2025.6.10 | **Selective Contrastive Decoding**: Triggers penalty calculations only for specific perceptive vocabulary categories to avoid disrupting grammar. |
| [MoD](https://arxiv.org/pdf/2505.17061) | **ACL'25** | 2025.6.10 | **Mixture of Decoding**: Adaptively switches between different sampling algorithms based on attention strength. |
| [ReVisiT](https://arxiv.org/pdf/2506.09522) | arXiv'25 | 2025.6.11 | **Language Prior Guided Decoding**: Exposes language priors in visual tokens and uses them to guide the decoding direction. |
| [ASCD](https://arxiv.org/pdf/2506.14766) | arXiv'25 | 2025.6.17 | **Steerable Contrastive Decoding**: Dynamically alters the negative sample distribution for contrast based on underlying attention flows. |
| [DLC](https://arxiv.org/pdf/2506.21509) | arXiv'25 | 2025.6.26 | **Dynamic Logits Calibration**: Dynamically calibrates the output vocabulary in real-time based on multimodal feature responses. |
| [Energy-Guided Decoding](https://arxiv.org/pdf/2507.07731) | arXiv'25 | 2025.7.10 | **Energy-Guided Decoding**: Introduces a probability normalization term based on energy models for decoding constraints. |
| [INTER](https://arxiv.org/pdf/2507.05056) | arXiv'25 | 2025.7.22 | **Interaction Guidance Sampling**: Dynamically evaluates interaction strength between visual and text features to weight sampling probabilities. |
| [MRFD](https://arxiv.org/pdf/2508.10264) | arXiv'25 | 2025.8.14 | **Multi-Region Fusion Decoding**: Fuses feature logits from different local image regions combined with self-consistency during decoding. |
| [MRGD](https://arxiv.org/pdf/2508.11616) | arXiv'25 | 2025.8.15 | **Reward-Guided Decoding**: Introduces a lightweight reward model to score and reshape candidate token probabilities in real-time. |
| [LayerCD](https://arxiv.org/pdf/2509.25177) | arXiv'25 | 2025.9.29 | **Layer Contrastive Decoding**: Imposes penalties by contrasting logits from deep layers (language priors) and shallow layers (visual features). |
| [MaskCD](https://arxiv.org/pdf/2510.02790v1) | arXiv'25 | 2025.10.3 | **Masked Contrastive Decoding**: Masks specific image processing heads to construct negative distributions for contrastive calculation. |
| [Self-Augmented Visual Contrastive Decoding](https://arxiv.org/pdf/2510.13315v1) | arXiv'25 | 2025.10.15 | **Self-Augmented Contrastive Decoding**: The model self-generates augmented and decayed visual representations using internal features for CD. |
| [Watermarking for Factuality](https://arxiv.org/pdf/2510.14304v1) | arXiv'25 | 2025.10.16 | **Tri-layer Contrastive Decoding**: Combines factuality watermarking to guide outputs toward truth via contrast across three probability spaces. |
| [Token-Level Inference-Time Alignment](https://arxiv.org/pdf/2510.21794) | arXiv'25 | 2025.10.20 | **Inference-Time Alignment**: Applies a lightweight classifier to intervene alignment when generating each token. |
| [Beyond Single Models](https://arxiv.org/pdf/2510.18321v1) | arXiv'25 | 2025.10.21 | **Adaptive Ensemble Decoding**: Adaptively ensembles token probability distributions from multiple models during autoregression. |
| [Visual Inference-Time Intervention](https://arxiv.org/pdf/2512.03542v1) | arXiv'25 | 2025.12.03 | **Inference-Time Intervention**: Uses real-time feedback from visual features to block text generation inertia during decoding. |
| [Watch Closely](https://arxiv.org/pdf/2512.19070v1) | arXiv'25 | 2025.12.22 | **Disentangled Decoding**: Decouples attention mechanisms and output probabilities for independent calibration. |
| [CoFi-Dec](https://arxiv.org/pdf/2512.23453v1) | arXiv'25 | 2025.12.29 | **Coarse-to-Fine Feedback Decoding**: Generates multi-granularity hierarchical feedback to dynamically correct outputs. |
| [Med-VCD](https://doi.org/10.1016/j.compbiomed.2025.111347) | **Computers in Biology and Medicine'26** | 2026.01 | **Sparse Visual Contrastive Decoding**: Selects visually informed tokens on the fly, removing redundant tokens while retaining critical medical image context. |
| [Structure-Disrupted Contrastive Decoding](https://arxiv.org/pdf/2601.03500v1) | arXiv'26 | 2026.01.07 | **Structure-Disrupted Contrastive Decoding**: Contrasts the original image with a structure-broken image to highlight entity logic. |
| [Context-Aware Decoding](https://arxiv.org/pdf/2601.05939v1) | arXiv'26 | 2026.01.09 | **Context-Aware Decoding**: Dynamically adjusts the fusion ratio of visual and language logits based on the generated context length. |
| [Attention-space Contrastive Guidance](https://arxiv.org/pdf/2601.13707v1) | arXiv'26 | 2026.01.20 | **Attention-Space Contrastive Guidance**: Shifts the scope of the contrastive mechanism from the output logit layer to the attention space. |
| [Residual Decoding](https://arxiv.org/pdf/2602.01047v1) | arXiv'26 | 2026.02.01 | **Residual Guidance Decoding**: Uses history-aware residual information to guide current token generation for consistency. |
| [MACD](https://arxiv.org/pdf/2602.01740v1) | **ICML'26** | 2026.02.02 | **Model-Aware Contrastive Decoding**: Uses counterfactual data as negative references to apply adaptive contrastive penalties based on the model's perception tendencies. |
| [SAKED](https://arxiv.org/pdf/2602.09825) | arXiv'26 | 2026.02.10 | **Stability-Aware Decoding**: Contrasts stability-aware and unstable layers to suppress fluctuating internal knowledge during token generation. |
| [Mask What Matters](https://arxiv.org/pdf/2602.11737) | arXiv'26 | 2026.02.12 | **Object-Aligned VCD**: Removes the most salient object evidence to create a stronger auxiliary contrastive view. |
| [Causal Decoding](https://arxiv.org/pdf/2602.21441) | arXiv'26 | 2026.02.24 | **Causal Logit Intervention**: Reshapes decoding dynamics to attenuate spurious dependencies that trigger unsupported object tokens. |
| [NoLan](https://arxiv.org/pdf/2602.22144) | arXiv'26 | 2026.02.25 | **Language-Prior Suppression**: Dynamically calibrates logits using the distribution gap between multimodal and text-only inputs. |
| [Entropy-Optimized Contrastive Decoding](https://doi.org/10.1016/j.neucom.2025.132507) | **Neurocomputing'26** | 2026.03 | **Entropy-Optimized Decoding**: Uses uncertainty-aware contrastive calibration to suppress hallucinated actions in vision-language-action generation. |
| [LEAD](https://arxiv.org/pdf/2603.13366) | arXiv'26 | 2026.03.09 | **Latent Entropy-Aware Decoding**: Switches high-entropy steps to probability-weighted latent embeddings and injects visual anchors. |
| [VCGD](https://doi.org/10.1609/aaai.v40i24.39089) | **AAAI'26** | 2026.03.14 | **Visual-Clue-Guided Decoding**: Uses a reinforcement-learned caption model as an auxiliary visual clue source and applies image-confidence constraints during generation. |
| [VGS-Decoding](https://arxiv.org/pdf/2603.20314) | arXiv'26 | 2026.03.19 | **Visual Grounding Score Decoding**: Reweights medical VLM tokens by their probability drop under visual degradation. |
| [VISAGE](https://arxiv.org/pdf/2603.25711) | arXiv'26 | 2026.03.26 | **Diffusion-Model Decoding Calibration**: Re-ranks parallel token commitments using cross-attention localization consensus. |
| [Divergent-Thinking Intervention](https://arxiv.org/pdf/2603.27201) | arXiv'26 | 2026.03.28 | **MCoT Step Intervention**: Localizes associative reasoning steps where fabricated content emerges and intervenes during decoding. |
| [SAGE](https://arxiv.org/pdf/2603.27898) | arXiv'26 | 2026.03.29 | **Sink-Aware Grounded Decoding**: Uses attention-sink triggers and spatial attribution agreement to recalibrate self-attention in real time. |
| [First Logit Boosting](https://arxiv.org/pdf/2604.00455) | arXiv'26 | 2026.04.01 | **Long-Term Visual Grounding**: Reuses the first-token logit in later predictions to counter visual-information decay. |
| [HaloProbe](https://arxiv.org/pdf/2604.06165) | arXiv'26 | 2026.04.07 | **Bayesian-Guided Decoding**: Estimates token-level hallucination posteriors from internal and description statistics to guide non-invasive decoding. |
| [DaID](https://arxiv.org/pdf/2604.10071) | arXiv'26 | 2026.04.11 | **Dual-Anchor Introspective Decoding**: Contrasts a visual-fact Spotlight layer with a text-inertia Shadow layer for token-specific calibration. |
| [HTDC](https://arxiv.org/pdf/2604.12115) | arXiv'26 | 2026.04.13 | **Hesitation-Triggered Calibration**: Activates visual- and semantic-nullification probes only when intermediate layers disagree. |
| [DeP](https://arxiv.org/pdf/2604.12424) | arXiv'26 | 2026.04.14 | **Textual-Perturbation Decoding**: Probes phrasing sensitivity to expose language-prior drift and stabilize evidence regions. |
| [PSRD](https://arxiv.org/pdf/2604.17982) | arXiv'26 | 2026.04.20 | **Phase-Wise Self-Reward Decoding**: Uses a distilled reward model to intervene at semantic-phase boundaries where hallucinations peak. |
| [PND](https://arxiv.org/pdf/2604.24396) | arXiv'26 | 2026.04.27 | **Positive-and-Negative Decoding**: Contrasts amplified salient evidence with a counterfactual branch whose core-object features are degraded. |
| [IECD²](https://arxiv.org/pdf/2604.25809) | arXiv'26 | 2026.04.28 | **Dual-Stream Decoding**: Adaptively fuses instruction-driven and evidence-driven token distributions with a symmetric-KL gate. |
| [SIRA](https://arxiv.org/pdf/2605.14621) | arXiv'26 | 2026.05.14 | **Internal Contrastive Decoding**: Forks a late-layer visual-masked branch from a shared multimodal prefix to isolate language priors. |
| [CHASD](https://arxiv.org/pdf/2605.23344) | arXiv'26 | 2026.05.22 | **On-Demand Contrastive Decoding**: Triggers localized negative-branch calibration only at uncertain token steps. |
| [YARD](https://arxiv.org/pdf/2605.31429) | arXiv'26 | 2026.05.29 | **Y-Architecture Register Decoding**: Shares shallow computation and replaces visual patches with register tokens only in an internal degraded branch. |
| [MGAP](https://arxiv.org/pdf/2606.09859) | arXiv'26 | 2026.05.31 | **Manifold-Guided Projection**: Selectively attenuates inconsistent language-prior subspace components while preserving orthogonal semantics. |
| [Fox](https://arxiv.org/pdf/2606.27596) | arXiv'26 | 2026.06.25 | **Causal Shortcut Decoding**: Locates risky attention mediators, severs prior-dominant paths, and gates interventional logits against fluent output. |
| [FADE](https://arxiv.org/pdf/2606.29431) | arXiv'26 | 2026.06.28 | **FFN Attenuation Decoding**: Weakens critical feed-forward layers identified as the source of language-prior dominance. |
| [CTDD](https://doi.org/10.1007/978-981-92-3432-5_49) | **LNCS'26** | 2026.07.14 | **Cumulative Trend-Divergence Decoding**: Tracks accumulated divergence in token-distribution trends and calibrates generation when visual and linguistic evidence separate. |
| [VADER](https://arxiv.org/abs/2608.08622) | arXiv'26 | 2026.08.09 | **VADER**: Large vision-language models (LVLMs) have demonstrated strong performance in open-ended video understanding, yet they remain prone to fluent responses unsupported. |
| [ReWEIGH the Evidence](https://arxiv.org/abs/2608.19075) | arXiv'26 | 2026.08.19 | **ReWEIGH the Evidence**: We propose ReWEIGH, a training-free decoding intervention that aggregates these ranks across visual positions and compares each candidate with a token-specific. |
| [Mitigating Object Hallucination in...](https://arxiv.org/abs/2609.38979) | arXiv'26 | 2026.09.30 | **Mitigating Object Hallucination in...**: To address this, we propose False Discovery Rate-COntRol of HALlucination (CORAL), a training-free framework that models visual uncertainty using an. |
| [RoCA](https://arxiv.org/abs/2612.16296) | arXiv'26 | 2026.12.10 | **RoCA**: Motivated by these findings, we propose Recover-or-Calibrate Ambiguity-Aware Decoding (RoCA), a training-free framework that explicitly models recoverability to. |
| [Mitigating Hallucinations in Multi-Turn...](https://arxiv.org/abs/2612.24565) | arXiv'26 | 2026.12.15 | **Mitigating Hallucinations in Multi-Turn...**: To address this trade-off without fine-tuning backbone parameters, we propose History-Vision Mixture Decoding (HVMD), which formulates multi-turn evidence balancing. |

| [CCD](https://arxiv.org/abs/2509.23379) | **ACL-F'26** | 2026.01.01 | **Decoding**: Multimodal large language models (MLLMs) have recently achieved remarkable progress in radiology by integrating visual perception with natural language understanding. |
| [Mitigating Hallucinations in Large Vision-Language Models via Visual-Enhanced Contrastive Decoding](https://doi.org/10.1109/tmm.2026.3651099) | **IEEE TMM'26** | 2026.01.01 | **Decoding**: Despite significant advancements in large visual-language models (LVLMs), hallucinations remain a major bottleneck in their practical applications. |
| [Anatomical Region-Guided Contrastive Decoding: A Plug-and-Play Strategy for Mitigating Hallucinations in Medical VLMs](https://arxiv.org/abs/2512.17189) | **AAAI'26** | 2026.03.14 | **Decoding**: Medical Vision-Language Models (MedVLMs) show immense promise in clinical applicability. |
| [Multi-Agent Diagnostic Collaboration and Segmentation-Aware Residual Decoding for Hallucination-Resistant Medical VQA](https://doi.org/10.1109/icassp55912.2026.11464397) | **ICASSP'26** | 2026.04.21 | **Decoding**: We propose a training-free framework termed multi-agent diagnostic collaboration with segmentation-aware residual decoding. |
| [Mitigating Language Prior-Induced Hallucinations via Bi-Level Contrastive Decoding](https://doi.org/10.1109/icassp55912.2026.11463602) | **ICASSP'26** | 2026.04.21 | **Decoding**: However, they remain highly susceptible to hallucinations, largely due to an over-reliance on language priors from prompts and inherent model priors. |
| [SEASON](https://arxiv.org/abs/2512.04643) | **CVPR'26** | 2026.06.01 | **Decoding**: Video Large Language Models (VideoLLMs) have shown remarkable progress in video understanding. |
| [MAD](https://arxiv.org/abs/2601.21181) | **CVPR'26** | 2026.06.01 | **Decoding**: Multimodal Large Language Models (MLLMs) suffer from cross-modal hallucinations, where one modality inappropriately influences generation about another, leading to fabricated output. |
| [3D-VCD](https://arxiv.org/abs/2604.08645) | **CVPR'26** | 2026.06.01 | **Decoding**: Large multimodal models are increasingly used as the reasoning core of embodied agents operating in 3D environments, yet they remain prone to hallucinations that can produce unsafe and ungrounded decisions. |
| [Alleviating Hallucinations in Large Vision-Language Models via Decoding-Time Perturbation Adaptation](https://doi.org/10.1109/cvprf71909.2026.00944) | **CVPR'26** | 2026.06.01 | **Decoding**: Large-Vision Language Models (LVLMs) have demonstrated remarkable progress in narrowing the modality gap between vision and language. |
| [Mitigating Multimodal Hallucinations via Uncertainty-aware Adaptive Decoding](https://doi.org/10.1109/icme66108.2026.11790705) | **ICME'26** | 2026.07.01 | **Decoding**: Multimodal Large Language Models (MLLMs) perform strongly on multimodal tasks but remain prone to hallucinations, posing challenges to their reliability in practical applications. |
| [TokTic](https://doi.org/10.1109/icme66108.2026.11790507) | **ICME'26** | 2026.07.01 | TokTic: Alleviating Multimodal Hallucinations via Token-Intervention Decoding. |
| [Att-VCD](https://doi.org/10.1007/978-981-92-3432-5_43) | **LNCS'26** | 2026.07.14 | Att-VCD: Mitigating Hallucination in MLLMs via Attention-Guided Visual Contrastive Decoding. |
| [Which Tone Hurts? Calibrated Tone Contrastive Decoding for Fabrication Hallucination in Vision-Language Models](https://arxiv.org/abs/2607.26536) | arXiv'26 | 2026.07.29 | **Decoding**: Large vision-language models (LVLMs) often fabricate answers to questions that the image cannot answer. |
| [Hallucinations Leave a Grounding Signature:Verifier-Guided Decoding for Selective Object Correction](https://arxiv.org/abs/2607.27823) | arXiv'26 | 2026.07.30 | **Decoding**: Large vision-language models (LVLMs) often hallucinate objects that are absent from an image. |
| [CAD](https://arxiv.org/abs/2609.04247) | arXiv'26 | 2026.08.26 | **Decoding**: By avoiding the additional parameter updates required by training-based methods, training-free decoding offers an appealing approach to mitigating these hallucinations. |
| [Proximity-Constrained Counterfactual Decoding for Hallucination-Robust Medical VQA](https://doi.org/10.1007/978-3-032-37335-9_23) | **LNCS'26** | 2026.09.13 | **Decoding**: Proximity-Constrained Counterfactual Decoding for Hallucination-Robust Medical VQA. |
| [Unmasking-Time Visual Calibration for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models](https://doi.org/10.1007/978-3-032-37422-6_19) | **LNCS'26** | 2026.09.19 | **Decoding**: Unmasking-Time Visual Calibration for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models. |
| [Counterfactual Anatomy-Guided Spatial-Temporal Decoding for Annotation-Free Hallucination Mitigation in Medical VLMs](https://arxiv.org/abs/2608.17427) | **LNCS'26** | 2026.09.22 | **Decoding**: Counterfactual Anatomy-Guided Spatial-Temporal Decoding for Annotation-Free Hallucination Mitigation in Medical VLMs. |
| [TAD](https://arxiv.org/abs/2609.07286) | **Interspeech'26** | 2026.09.27 | **Decoding**: We propose Token-Adaptive Decoding (TAD), a training-free strategy for hallucination mitigation that grounds the initial yes/no decision by contrasting logits under real audio with a matched silent reference. |
| [Beyond Logits](https://arxiv.org/abs/2611.34207) | **ICML'26** | 2026.09.29 | **Decoding**: Coherent Hallucination Mitigation via Attention Contrastive Decoding: Large Vision-Language Models (LVLMs) demonstrate impressive multimodal capabilities, yet suffer from hallucination - generating factually inaccurate content. |
| [Relevant Evidence Decoding for Audio-Visual Hallucination Mitigation](https://arxiv.org/abs/2610.02976) | arXiv'26 | 2026.10.02 | **Decoding**: Audio-Visual Large Language Models (AV-LLMs) remain prone to cross-modal hallucinations, where one modality incorrectly affects predictions about another. |
| [Risk Decomposition for Hallucination-Aware Video Sampling](https://arxiv.org/abs/2610.26069) | arXiv'26 | 2026.10.19 | **Decoding**: Despite achieving high visual fidelity, video models still suffer from physical hallucinations, limiting their reliability as world simulators. |
| [Entropy-Gated Dynamic Rectification for Object Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2611.04438) | arXiv'26 | 2026.11.03 | **Decoding**: Large Vision-Language Models (LVLMs) routinely name objects that are absent from the image. |
| [Awakening Visual Intuition](https://doi.org/10.1007/978-981-92-7201-3_26) | **LNCS'26** | 2026.11.08 | Awakening Visual Intuition: Mitigating Visual Hallucinations in LVLMs via Dynamic Decoding Intervention. |
| [PACD](https://arxiv.org/abs/2611.22456) | arXiv'26 | 2026.11.17 | **Decoding**: Existing training-free decoding methods mitigate these errors through modality perturbation or relevance-based weighting. |
| [Support-Guided Triadic Decoding for Hallucination Mitigation in Multimodal Dialogue with LVLMs](https://arxiv.org/abs/2611.25535) | arXiv'26 | 2026.11.19 | **Decoding**: In multimodal multi-turn dialogue, dialogue history plays a dual role: reliable responses provide useful context for subsequent turns, whereas hallucinated responses can propagate errors across turns. |
| [Contrast Where It Matters](https://arxiv.org/abs/2611.25524) | arXiv'26 | 2026.11.19 | **Decoding**: Training-free contrastive decoding mitigates hallucinations by contrasting the original prediction with an auxiliary one that exposes linguistic priors. |
| [Minimum-Sufficient Decoding for Hallucination Mitigation in Audio-Visual LLMs](https://arxiv.org/abs/2612.02269) | arXiv'26 | 2026.12.01 | **Decoding**: Audio-visual large language models answer every question under the joint audio-visual condition, even when the question is answerable from audio alone or from video alone. |
| [RaS](https://doi.org/10.1007/978-981-92-8964-6_27) | **LNCS'26** | 2026.12.06 | RaS: Mitigating Hallucinations in MLLMs via Input Unification and Contrastive Decoding. |
| [CaL-VCD](https://arxiv.org/abs/2612.16828) | arXiv'26 | 2026.12.10 | **Decoding**: Large vision-language models (LVLMs) can generate fluent responses containing objects, attributes, or relations unsupported by the input image. |
</details>

<details>
<summary><strong>🧩 Attention, Feature & Architecture Intervention (180 papers)</strong> &nbsp;<em>(click to expand)</em></summary>

| Method | Pub | Date | Methodology |
| :--- | :---: | :---: | :--- |
| [OPERA](https://arxiv.org/pdf/2311.17911.pdf) | **CVPR'24** | 2024.1.1 | **Attention Penalty**: Extracts self-attention matrices to find and penalize attention flows overly reliant on summary tokens. |
| [AvisC](https://arxiv.org/pdf/2405.17820) | arXiv'24 | 2024.5.28 | **Attention Calibration**: Calibrates the weight allocation of attention heads to weaken the implicit coverage of visual inputs by language priors. |
| [AGLA](https://arxiv.org/pdf/2406.12718) | **CVPR'25** | 2024.6.18 | **Attention Fusion**: Fuses global and local attention feature matrices internally to enhance fine-grained perception. |
| [PAI](https://arxiv.org/pdf/2407.21771) | **ECCV'24** | 2024.7.31 | **Attention Amplification**: Adjusts cross-modal attention by forcefully amplifying the weights of visual tokens. |
| [ProjectAway](https://arxiv.org/pdf/2410.02762) | **ICLR'25** | 2024.10.3 | **Representation Editing**: Identifies and edits vision-language feature vectors representing hallucinations in intermediate layers. |
| [DAMRO](https://arxiv.org/pdf/2410.04514) | **EMNLP'24** | 2024.10.6 | **Attention Masking**: Dives into the MLLM to mask specific attention connections overly dominated by text. |
| [CAUSALMM](https://arxiv.org/pdf/2410.04780) | **ICLR'25** | 2024.10.7 | **Causal Attention Disconnection**: Uses causal analysis to block specific causal attention paths causing hallucinations during inference. |
| [FROM PIXELS TO TOKENS](https://arxiv.org/pdf/2410.06795) | arXiv'24 | 2024.10.9 | **Early Layer Intervention**: Locates the evolution of object features and corrects visual tokens via early layer interventions. |
| [CCA](https://arxiv.org/pdf/2410.15926) | **NIPS'24** | 2024.10.21 | **Concentric Causal Attention**: Strengthens the causal association between local visual features and global semantics in attention matrices. |
| [VTI](https://arxiv.org/pdf/2410.15778) | arXiv'24 | 2024.10.22 | **Latent Space Steering**: Injects pre-trained steering vectors into the latent space to guide generation away from hallucinations. |
| [EAH](https://arxiv.org/pdf/2411.09968) | arXiv'24 | 2024.11.15 | **Head Intervention**: Accurately locates key attention heads and specifically enhances or suppresses them during forward propagation. |
| [Looking Beyond Text](https://arxiv.org/pdf/2411.14279) | arXiv'24 | 2024.11.21 | **Dual-Attention Balancing**: Introduces dual-attention mechanisms to internally rebalance language priors and image feature flows. |
| [ICT](https://arxiv.org/pdf/2411.15268) | arXiv'24 | 2024.11.22 | **Cross-Level Blocking**: Proposes cross-level trusted intervention to block the drift of object representations toward false language priors. |
| [Devils in Middle Layers](https://arxiv.org/pdf/2411.16724) | arXiv'24 | 2024.11.23 | **Middle Layer Masking**: Uses an attention lens to locate hallucinated features in middle layers and masks them for correction. |
| [WhoBrings the Frisbee](https://arxiv.org/pdf/2412.02946) | arXiv'24 | 2024.12.3 | **Causal Attention Intervention**: Implements causal intervention to cut off spurious feature maps hidden in attention matrices. |
| [DINO-HEAL](https://arxiv.org/abs/2412.03735) | **CVPR'25** | 2024.12.04 | **Saliency-Guided Feature Reweighting**: Incorporates DINOv2 spatial saliency maps at inference to reweight video features against temporal hallucinations. |
| [Nullu](https://arxiv.org/pdf/2412.13817) | **CVPR'25** | 2024.12.18 | **Latent Space Orthogonalization**: Projects hidden states into a hallucination space and strips them via orthogonalization to clear hallucinations. |
| [VHD](https://arxiv.org/pdf/2412.13949) | arXiv'24 | 2024.12.18 | **Attention Head Pruning**: Quantifies perception divergence and dynamically masks specific heads that lose visual alignment. |
| [VASparse](https://arxiv.org/pdf/2501.06553) | **CVPR'25** | 2025.1.11 | **Sparsification Dropping**: Introduces visual-aware sparsification to directly drop irrelevant visual tokens prone to inducing hallucinations. |
| [llava-fix-hallucination](https://arxiv.org/pdf/2501.12206) | arXiv'25 | 2025.1.21 | **Attention Rebalancing**: Corrects computation allocation to prevent long text prefixes from "hijacking" visual attention. |
| [MINT](https://arxiv.org/pdf/2502.00717) | arXiv'25 | 2025.2.2 | **Token Reduction**: Performs dynamic token reduction in deep layers to remove image features overly associated with the language model. |
| [UAC/DAC](https://arxiv.org/pdf/2502.01969) | arXiv'25 | 2025.2.4 | **Bidirectional Calibration**: Real-time bidirectional correction of attention shifts via Upward (UAC) and Downward (DAC) Attention Calibration. |
| [VISTA](https://arxiv.org/pdf/2502.03628) | arXiv'25 | 2025.2.5 | **Visual Steering Vector**: Uses visual information steering vectors to forcefully guide hidden states toward image fidelity. |
| [ADAVIB](https://arxiv.org/pdf/2502.20750) | **AAAI'25** | 2025.2.28 | **Information Flow Constraint**: Adaptively constrains inter-layer information flow to block false causal paths causing object hallucinations. |
| [TPC](https://arxiv.org/pdf/2503.04457) | arXiv'25 | 2025.3.6 | **Cross-Temporal Connection**: Establishes a cross-temporal network to pass early visual anchors to constrain subsequent tokens. |
| [EAZY](https://arxiv.org/pdf/2503.07772) | **ICCV'25** | 2025.3.10 | **Activation Zeroing**: A minimalist intervention that directly zeros out the activation values of specific image tokens causing hallucinations. |
| [Attention Reallocation](https://arxiv.org/pdf/2503.08342) | arXiv'25 | 2025.3.12 | **Attention Reallocation**: Reallocates Attention Maps during inference to pull misplaced attention back to visual targets. |
| [Attention Hijackers](https://arxiv.org/pdf/2503.08216) | arXiv'25 | 2025.3.14 | **Hijack Disentanglement**: Detects and disentangles the attention "hijacking" phenomenon within the model architecture. |
| [Through the Magnifying Glass](https://arxiv.org/pdf/2503.10183) | arXiv'25 | 2025.3.14 | **Perception Magnification**: Adaptively magnifies the visual feature strength of target perception regions in the feature layer. |
| [TruthPrInt](https://arxiv.org/pdf/2503.10602) | arXiv'25 | 2025.3.14 | **Latent Truth Guidance**: Implements intervention before the first token is generated by injecting true visual vectors into deep layers. |
| [ClearSight](https://arxiv.org/pdf/2503.13107) | **CVPR'25** | 2025.3.14 | **Signal Enhancement**: Amplifies low-level visual signals in multimodal layers to combat dilution by deep language features. |
| [IAVA](https://arxiv.org/pdf/2503.18556) | arXiv'25 | 2025.3.24 | **Aligned Attention Masking**: Dynamically masks attention flows of irrelevant image patches based on instruction focus. |
| [TARAC](https://arxiv.org/pdf/2504.04099) | arXiv'25 | 2025.4.5 | **Accumulative Connection**: Establishes real-time accumulative connections of temporal attention to reinforce factual memory. |
| [DCLA](https://arxiv.org/pdf/2505.12343) | arXiv'25 | 2025.5.18 | **Inter-Layer Aggregation**: Implements inter-layer consistency aggregation to fuse expressions across depths to correct single-layer drift. |
| [SEVI](https://arxiv.org/pdf/2505.14257) | arXiv'25 | 2025.5.20 | **Flow Alignment**: Forces multimodal attention distributions to align with correct information flows to block fictitious feature mapping. |
| [SSL](https://arxiv.org/pdf/2505.16146) | arXiv'25 | 2025.5.22 | **SAE Steering**: Uses pre-trained Sparse Autoencoders (SAE) to extract and steer internal hidden states. |
| [SPIN](https://arxiv.org/pdf/2505.16411) | arXiv'25 | 2025.5.22 | **Dynamic Head Suppression**: Uses image features to precisely identify and dynamically suppress language-dominated heads. |
| [VaLSe](https://arxiv.org/pdf/2505.17812) | arXiv'25 | 2025.5.23 | **Latent Counterfactual Intervention**: Generates counterfactual vectors in the latent layer for subtractive intervention (Latent Steering). |
| [CGC+VTD](https://arxiv.org/pdf/2505.21547) | **NeurIPS'25** | 2025.5.24 | **Discrete Mapping Editing**: Edits the mapping relationships of discrete visual tokens in the latent space to eliminate hallucinations. |
| [CAAC](https://arxiv.org/pdf/2505.21472) | arXiv'25 | 2025.5.27 | **Adaptive Calibration**: Adaptively triggers attention weight calibration mechanisms based on the degree of feature bias. |
| [CLAIM](https://arxiv.org/pdf/2506.11073) | arXiv'25 | 2025.6.3 | **Cross-Lingual Attention Intervention**: Cuts off implicit semantic biases introduced during cross-lingual transitions inside the model. |
| [Seeing Far and Clearly](https://arxiv.org/pdf/2505.16652) | arXiv'25 | 2025.6.7 | **Attention Causal Decoding**: Reconstructs causal connection chains of attention to enhance visual reliance. |
| [HalLoc](https://arxiv.org/pdf/2506.10286) | arXiv'25 | 2025.6.12 | **Token Localization & Pruning**: Pinpoints tokens sourcing hallucinations and excises them during forward propagation. |
| [TAI & HAI](https://arxiv.org/pdf/2506.12609) | arXiv'25 | 2025.6.14 | **Dual-Level Attention Intervention**: Performs attention intervention simultaneously at both the Token and Head granularity levels. |
| [HalluRNN](https://arxiv.org/pdf/2506.17587) | arXiv'25 | 2025.6.21 | **Recurrent Cross-Layer Intervention**: Builds a recurrent reasoning structure to repeatedly proofread feature vectors across Transformer layers. |
| [MDSAM](https://arxiv.org/pdf/2506.17664) | arXiv'25 | 2025.6.21 | **Memory-Driven Sparsification**: Constructs a sparse attention matrix using a memory-driven approach to mask redundant inputs. |
| [CAI](https://arxiv.org/pdf/2506.23590) | arXiv'25 | 2025.6.30 | **Sensitive Attention Interception**: Forcibly intercepts and truncates caption-sensitive attention branches. |
| [ONLY](http://arxiv.org/pdf/2507.00898) | arXiv'25 | 2025.7.1 | **Single-Layer Precise Intervention**: Proves that intervening on a specific single critical layer is sufficient to drastically suppress object hallucinations. |
| [EVA](https://arxiv.org/pdf/2507.15652) | arXiv'25 | 2025.7.21 | **Intermediate Feature Override**: Extracts true factual features at intermediate layers to forcibly override biased deep features. |
| [MCA-LLaVA](https://arxiv.org/pdf/2507.09184) | **ACMMM'25** | 2025.7.23 | **Manhattan Causal Replacement**: Reconstructs multimodal attention using a causal matrix based on Manhattan distance. |
| [LISA](https://arxiv.org/pdf/2507.19110) | arXiv'25 | 2025.7.25 | **Layer-wise Integration & Suppression**: Implements layer-wise feature accumulation and dynamic language prior suppression. |
| [MAP](https://arxiv.org/pdf/2508.01653) | arXiv'25 | 2025.8.3 | **Map-Level Smoothing**: Applies spatial smoothing filters to attention heatmaps to eliminate hallucination-inducing attention spikes. |
| [Modality Bias in LVLMs](https://arxiv.org/pdf/2508.02419) | arXiv'25 | 2025.8.4 | **Bias Lens Intervention**: Uses an attention lens to analyze modality biases and block underlying vectors. |
| [IKOD](https://arxiv.org/pdf/2508.03469) | arXiv'25 | 2025.8.5 | **Attention Degradation Recovery**: Recovers the model's visual attention that gradually degrades and gets lost during long-context generation. |
| [D-LEAF](https://arxiv.org/pdf/2509.07864) | arXiv'25 | 2025.9.9 | **Layer-to-Head Diagnostics**: Locates specific layers and heads causing hallucinations for dynamic interception during inference. |
| [VisionWeaver](https://arxiv.org/pdf/2509.13836) | **EMNLP'25** | 2025.9.17 | **Pure Vision Reinforcement**: Intervenes from the visual processing architecture to fundamentally alter how the model acquires visual information. |
| [Exposing Hallucinations](https://arxiv.org/pdf/2509.21997) | arXiv'25 | 2025.9.26 | **Latent Algebraic Editing**: Exposes latent space hallucination vectors via anchors and performs algebraic subtraction during forward passes. |
| [On Epistemic Uncertainty](https://arxiv.org/pdf/2510.09008v1) | arXiv'25 | 2025.10.10 | **Uncertainty Dropping**: Calculates the epistemic uncertainty of internal tokens to drop highly uncertain visual features. |
| [Functional Attention Control](https://arxiv.org/pdf/2510.10285v1) | arXiv'25 | 2025.10.11 | **Functional Hardcoding**: Hardcodes specific multimodal reasoning functions into the attention control flow to block interference. |
| [Hallu-Steer](https://arxiv.org/pdf/2510.11842v1) | arXiv'25 | 2025.10.13 | **Latent Steering Injection**: Injects pre-calculated anti-hallucination steering vectors into the hidden state space. |
| [Semantic Entanglement](https://arxiv.org/pdf/2510.12287v1) | arXiv'25 | 2025.10.14 | **Projector Disentanglement**: Analyzes and disentangles semantic entanglement in the visual projector to purify visual tokens. |
| [Suppressing Hallucinations](https://arxiv.org/pdf/2510.16596v1) | arXiv'25 | 2025.10.18 | **Encoder Low-Level Defense**: Deploys defense mechanisms at the visual encoder side to block hallucination source contamination. |
| [PruneHal](https://arxiv.org/pdf/2510.19183v1) | arXiv'25 | 2025.10.22 | **KV Cache Pruning**: Dynamically identifies and prunes KV Cache nodes representing pure language biases during inference. |
| [Refining Textual Embeddings](https://arxiv.org/pdf/2511.05017v1) | arXiv'25 | 2025.11.07 | **Input Purification**: Purifies textual embedding features at the architecture base to weaken their suppression of visual features. |
| [Causal Tracing](https://arxiv.org/pdf/2511.05923v3) | arXiv'25 | 2025.11.08 | **Causal Truncation**: Traces the flow of object representations across layers and implements precise mechanistic causal truncation. |
| [Causally-Grounded Dual-Path](https://arxiv.org/pdf/2511.09018v1) | arXiv'25 | 2025.11.12 | **Dual-Path Flow Separation**: Establishes dual attention paths to completely separate true visual information from false reasoning flows. |
| [Adaptive Residual-Update](https://arxiv.org/pdf/2511.10292v1) | arXiv'25 | 2025.11.13 | **Adaptive Residual Injection**: Injects adaptive steering vectors at Transformer residual connections with minimal computational overhead. |
| [Spectral Representation Filtering](https://arxiv.org/pdf/2511.12220v1) | arXiv'25 | 2025.11.15 | **High-Frequency Filtering**: Uses frequency-domain spectral analysis to filter hidden features and remove high-frequency hallucination noise. |
| [Tell Model Where to Look](https://arxiv.org/pdf/2511.20032v1) | arXiv'25 | 2025.11.25 | **Hard Mask Constraints**: Imposes hard attention masks to force the model to strictly follow salient image regions. |
| [Conscious Gaze](https://arxiv.org/pdf/2512.05546v1) | arXiv'25 | 2025.12.05 | **Simulated Gaze Refocusing**: Introduces an adaptive refocusing module simulating human gaze to converge scattered attention. |
| [Sparse Autoencoder-Driven](https://arxiv.org/pdf/2512.07730v2) | arXiv'25 | 2025.12.08 | **SAE Feature Enhancement**: Uses SAEs to extract visual activation features and amplifies their intensity during forward passes. |
| [VEGAS](https://arxiv.org/pdf/2512.12089v1) | **CVPR-F'26** | 2025.12.12 | **Encoder-Guided Steering**: Directly uses the vision encoder's attention distribution to steer the generation direction of the LLM layers. |
| [Look Closer!](https://arxiv.org/pdf/2512.21999v1) | arXiv'25 | 2025.12.26 | **Adversarial Parameter Editing**: Locates parameters storing false associations and directly corrects weight distributions via adversarial editing. |
| [Adaptive Factual-Guided](https://arxiv.org/pdf/2601.01957v1) | arXiv'26 | 2026.01.05 | **Neuron Activation Editing**: Dynamically modifies and edits neuron activation values during forward propagation under factual guidance. |
| [Text-Guided Layer Fusion](https://arxiv.org/pdf/2601.03100v1) | arXiv'26 | 2026.01.06 | **Dynamic Layer Fusion**: Dynamically fuses multi-layer visual features guided by text instructions. |
| [Vision-Language Introspection](https://arxiv.org/pdf/2601.05159v1) | arXiv'26 | 2026.01.08 | **Bi-Causal Intervention**: Proposes an interpretable bi-causal introspection mechanism for latent space intervention to reduce overconfidence. |
| [VIB-Probe](https://arxiv.org/pdf/2601.05547v1) | arXiv'26 | 2026.01.09 | **Information Bottleneck Probe**: Inserts an information bottleneck probe to compress redundant multimodal mutual information that triggers hallucinations. |
| [One-shot Optimized Steering](https://arxiv.org/pdf/2601.23041v1) | arXiv'26 | 2026.01.30 | **One-Shot Steering Vector**: Calculates optimal anti-hallucination control vectors via few-shot data and injects them during inference. |
| [Contrastive Neuron Steering](https://arxiv.org/pdf/2602.00621v1) | arXiv'26 | 2026.01.31 | **Neuron Steering Vector**: Pinpoints individual neurons causing differences and applies vector steering. |
| [ClueTracer](https://arxiv.org/pdf/2602.02004) | arXiv'26 | 2026.02.02 | **Question-to-Vision Tracing**: Traces task clues through the reasoning path to suppress attention on irrelevant image regions. |
| [KVSmooth](https://arxiv.org/pdf/2602.04268v1) | **CVPR'26** | 2026.02.04 | **Numerical Smoothing**: Applies smoothing operations to the KV Cache to mitigate attention collapse caused by extreme activation values. |
| [Visual-Aware Attention and Logits Enhancement](https://arxiv.org/pdf/2602.09521) | arXiv'26 | 2026.02.10 | **Task-Relevant Attention Reweighting**: Redistributes attention through vision-text similarity and injects visual scores into beam search. |
| [Scalpel](https://arxiv.org/pdf/2602.09541) | **WACV'26** | 2026.02.10 | **Attention Manifold Alignment**: Maps hallucination activations toward trusted attention regions with mixture-Gaussian bridges. |
| [REVIS](https://arxiv.org/pdf/2602.11824) | arXiv'26 | 2026.02.12 | **Sparse Latent Steering**: Orthogonally extracts pure visual directions and intervenes only where deep-layer suppression occurs. |
| [SAVAA](https://arxiv.org/pdf/2602.13600) | arXiv'26 | 2026.02.14 | **Adaptive Attention Amplification**: Estimates token-level grounding risk and adjusts visual attention strength step by step. |
| [PADE](https://arxiv.org/pdf/2602.15556) | arXiv'26 | 2026.02.17 | **Positive Attention Dynamics**: Locates core visual regions from internal attention motion and adaptively reinforces them per head. |
| [HIME](https://arxiv.org/pdf/2602.18711) | arXiv'26 | 2026.02.21 | **Layer-Adaptive Model Editing**: Uses hallucination-insensitivity scores to selectively edit vulnerable layers while preserving knowledge. |
| [Dynamic Multimodal Activation Steering](https://arxiv.org/pdf/2602.21704) | arXiv'26 | 2026.02.25 | **Context-Aware Activation Steering**: Selects semantic truthfulness vectors and applies them to influential perception heads. |
| [HulluEdit](https://arxiv.org/pdf/2602.22727) | arXiv'26 | 2026.02.26 | **Orthogonal Subspace Editing**: Separates visual evidence, conflicting priors, and residual uncertainty for single-pass selective suppression. |
| [AIR](https://arxiv.org/pdf/2602.24041) | arXiv'26 | 2026.02.27 | **Adaptive Visual Reinforcement**: Reduces redundant visual tokens and injects only patches aligned with current hidden states. |
| [ICLA](https://arxiv.org/pdf/2603.00437) | arXiv'26 | 2026.02.28 | **Cross-Layer Self-Correction**: Adds lightweight layer attention that retrieves preceding hidden states for internal refinement. |
| [AdaIAT](https://arxiv.org/pdf/2603.04908) | arXiv'26 | 2026.03.05 | **Generated-Text Attention Control**: Adaptively amplifies attention toward grounded prior text while avoiding repetition. |
| [CIPHER](https://arxiv.org/pdf/2603.10470) | arXiv'26 | 2026.03.11 | **Counterfactual Subspace Removal**: Learns vision-induced hallucination directions from diffusion-edited images and projects hidden states away from them. |
| [RFI](https://doi.org/10.1609/aaai.v40i5.37320) | **AAAI'26** | 2026.03.14 | **Rectified-Flow Intervention**: Predicts input-specific latent steering vectors with gradient correction in a single forward pass. |
| [Taming the Phantom](https://doi.org/10.1609/aaai.v40i10.37768) | **AAAI'26** | 2026.03.14 | **Token-Asymmetric Filtering**: Filters intermediate attention maps to isolate dominant phantom text tokens and strengthen visual anchor tokens. |
| [LTS-FS](https://arxiv.org/pdf/2603.16284) | arXiv'26 | 2026.03.17 | **Attribution-Guided Sparse Steering**: Scales layerwise steering according to causal hallucination-relevance scores. |
| [Segmentation-Based Attention Entropy](https://arxiv.org/pdf/2603.16558) | arXiv'26 | 2026.03.17 | **Object-Space Attention Adjustment**: Uses segmentation-derived attention entropy to detect risk and recalibrate visual attention. |
| [Attention Imbalance Rectification](https://arxiv.org/pdf/2603.24058) | arXiv'26 | 2026.03.25 | **Attention Redistribution**: Corrects modality- and token-level attention disparities linked causally to object hallucination. |
| [CLVA](https://arxiv.org/pdf/2603.25088) | arXiv'26 | 2026.03.26 | **Cross-Layer Visual Anchors**: Reinforces reliable middle-layer visual anchors while suppressing deep-layer regression to noise. |
| [HIRE](https://arxiv.org/pdf/2603.29405) | arXiv'26 | 2026.03.31 | **Dynamic Representation Editing**: Detects hallucination representations online and removes them with low-cost intermediate-state edits. |
| [IVE](https://arxiv.org/pdf/2604.01989) | arXiv'26 | 2026.04.02 | **Visual Inertia Intervention**: Promotes newly relevant regions and penalizes persistent localized attention during relational inference. |
| [MESA](https://arxiv.org/pdf/2604.07914) | arXiv'26 | 2026.04.09 | **Disentangled Latent Steering**: Suppresses hallucination-relevant representations while preserving the native generation distribution. |
| [DOP-OBC](https://arxiv.org/pdf/2604.09749) | arXiv'26 | 2026.04.10 | **Equitable Attention Control**: Penalizes dominant objects and boosts rare but confidently detected visual regions. |
| [MPD](https://arxiv.org/pdf/2604.20366) | arXiv'26 | 2026.04.22 | **Selective Parameter Editing**: Disentangles pure hallucination components and updates only the parameters most responsible for them. |
| [PTI](https://arxiv.org/pdf/2604.25642) | arXiv'26 | 2026.04.28 | **Prefill-Time KV Intervention**: Steers visual keys toward grounded objects and filters noisy values before autoregressive errors accumulate. |
| [LIME](https://arxiv.org/pdf/2605.01766) | arXiv'26 | 2026.05.03 | **Relevance-Propagation KV Updates**: Optimizes inference-time key-value states to increase contributions from vision and audio tokens. |
| [CAST](https://arxiv.org/pdf/2605.04641) | arXiv'26 | 2026.05.06 | **Caption-Guided Attention Steering**: Transfers factual caption-query activation patterns into selected visual attention heads. |
| [HAVAE](https://arxiv.org/pdf/2605.10622) | arXiv'26 | 2026.05.11 | **Vocabulary-Hijacking Intervention**: Excludes semantically collapsed inert tokens and strengthens non-hijacked visual attention heads. |
| [RVE](https://arxiv.org/pdf/2605.11808) | arXiv'26 | 2026.05.12 | **Relation-Aware Visual Enhancement**: Locates action-sensitive heads and amplifies image regions supporting object interactions. |
| [MHSA](https://arxiv.org/pdf/2605.14966) | arXiv'26 | 2026.05.14 | **Learned Attention Correction**: Replaces hallucination-prone cross-modal attention with lightweight discriminator-guided corrections. |
| [ILVAD](https://arxiv.org/pdf/2605.20965) | arXiv'26 | 2026.05.20 | **Inter-Layer Evidence Enhancement**: Builds saliency maps from recurring cross-layer attention and reinforces grounded visual and text tokens. |
| [Causal Route Gating](https://arxiv.org/pdf/2605.24024) | arXiv'26 | 2026.05.20 | **Decision-Aligned Route Suppression**: Separates visual and textual routes within heads and gates only prior-dominant text paths. |
| [Region-Aware Attention Recalibration](https://arxiv.org/pdf/2605.24957) | arXiv'26 | 2026.05.24 | **Continuous Attention Penalty**: Uses regional inter-head disagreement to allocate adaptive suppression budgets. |
| [CAS](https://arxiv.org/pdf/2605.27993) | arXiv'26 | 2026.05.27 | **Context-Preference Steering**: Applies signed residual vectors to control reliance on image, parametric knowledge, and textual context. |
| [TLVS](https://arxiv.org/pdf/2606.07647) | arXiv'26 | 2026.06.02 | **Token-Level Visual Steering**: Applies calibrated activation directions only at visually sensitive, hallucination-prone generation steps. |
| [MultiToP](https://arxiv.org/pdf/2606.11792) | arXiv'26 | 2026.06.10 | **Video Token Patching**: Learns to replace unreliable frame tokens with a dynamic global token before language generation. |
| [QK Product Steering](https://arxiv.org/pdf/2606.20419) | arXiv'26 | 2026.06.18 | **Spectral Weight Editing**: Suppresses dominant singular modes in selected query-key products with a closed-form query update. |
| [CAI](https://arxiv.org/pdf/2606.29847) | arXiv'26 | 2026.06.29 | **Context-Aware Attention Intervention**: Tilts only token-relevant regions at uncertainty spikes where deeper visual grounding degrades. |
| [SeeMe](https://arxiv.org/pdf/2607.04163) | arXiv'26 | 2026.07.05 | **Visual Token Engineering**: Restructures noisy visual tokens in three stages while retaining informative evidence. |
| [Look Before You Speak](https://doi.org/10.1007/978-981-92-3432-5_48) | **LNCS'26** | 2026.07.14 | **Visual Re-Focusing**: Reorients the model toward image evidence before response generation to reduce visually unsupported claims. |
| [SDPR](https://arxiv.org/pdf/2607.16841) | arXiv'26 | 2026.07.18 | **Perceptual Realignment**: Redistributes saliency, aligns spatial KV-cache structure, and constrains contrastive decoding with visual priors. |
| [UniProbe](https://arxiv.org/abs/2608.10835) | arXiv'26 | 2026.08.11 | **UniProbe**: We introduce \textbf{UniProbe}, a lightweight, unified, learnable detector that models a frozen LVLM's heterogeneous computational trace from a single forward pass. |
| [EviAnchor](https://arxiv.org/abs/2608.29092) | arXiv'26 | 2026.08.29 | **EviAnchor**: Based on this observation, we propose EviAnchor, a training-free and single-branch inference framework that preserves and reactivates visual evidence throughout. |
| [Hallucination Mitigation for Large...](https://arxiv.org/abs/2608.29924) | arXiv'26 | 2026.08.30 | **Hallucination Mitigation for Large...**: We propose implicit stabilization instead: perturbation-invariance is built into the model weights during fine-tuning, and nothing extra runs at deployment. |
| [Correcting Visual Blur Induced...](https://arxiv.org/abs/2605.24602) | arXiv'26 | 2026.09.29 | **Correcting Visual Blur Induced...**: In this work, we reveal that hallucinations are strongly associated with a human-like attention distraction phenomenon, where humans under divided focus experience. |
| [Beyond Visual Enhancement](https://arxiv.org/abs/2610.11907) | arXiv'26 | 2026.10.08 | **Beyond Visual Enhancement**: In this work, we investigate and quantify how LVLMs coordinate multiple context sources during decoding and examine how this intrinsic behavior can guide. |
| [Mitigating Cross-Modal Hallucinations by...](https://arxiv.org/abs/2610.18141) | arXiv'26 | 2026.10.13 | **Mitigating Cross-Modal Hallucinations by...**: We propose CaRe (Conflict-aware Residual Intervention), a training-free inference-time method for identifying and correcting modality misrouting. |
| [Reducing Hallucinations in Multimodal...](https://arxiv.org/abs/2611.36866) | arXiv'26 | 2026.11.27 | **Reducing Hallucinations in Multimodal...**: Multimodal large language models (MLLMs) often hallucinate visual content absent from input images. |
| [Tell Models Where to Deviate](https://arxiv.org/abs/2611.38994) | arXiv'26 | 2026.11.28 | **Tell Models Where to Deviate**: To explore the in-depth causes of hallucinations and address this limitation, we propose a novel attention-dynamics-aware metric, Visual Attention Discrepancy. |
| [When Instruction-Visual Binding Weakens:...](https://arxiv.org/abs/2611.39304) | arXiv'26 | 2026.11.29 | **When Instruction-Visual Binding Weakens:...**: To bridge this gap, we introduce a novel hallucination diagnostic metric called the Instruction--Visual Binding Score (IVBS), which quantifies the visual. |
| [InVEST](https://arxiv.org/abs/2612.20913) | arXiv'26 | 2026.12.13 | **InVEST**: Building on these insights, we propose \textbf{InVEST}, a training-free framework that steers LVLM generation using internal visual evidence from the current. |
| [COHPB](https://arxiv.org/abs/2612.22157) | arXiv'26 | 2026.12.14 | **COHPB**: We introduce Counterfactual-Oriented Hallucination Propagation Blocking (COHPB), a decoding framework that targets object-level hallucination before a false premise. |
| [LiMo](https://arxiv.org/abs/2612.32219) | arXiv'26 | 2026.12.19 | **LiMo**: Building on these findings, we propose LiMo, a training-free framework that enables collaboration between small and large models while retaining the large model as. |
| [The Relevance Trap](https://arxiv.org/abs/2612.34553) | arXiv'26 | 2026.12.21 | **The Relevance Trap**: To mitigate self-confirmation, we introduce SHARP, a training-free, concentration-adaptive pruning method that restores complementary context and attenuates. |
| [Attending Yet Hallucinating](https://arxiv.org/abs/2612.40377) | arXiv'26 | 2026.12.24 | **Attending Yet Hallucinating**: Motivated by this finding, we introduce Suppression-prioritized Evidence for Answer Recalibration (SPEAR), a training-free inference method. |

| [Overconfidence and Calibration in Medical VQA: Empirical Findings and Hallucination-Aware Mitigation](https://arxiv.org/abs/2604.02543) | arXiv'26 | 2026.01.01 | **Attention / Feature**: As vision-language models (VLMs) are increasingly deployed in clinical decision support, more than accuracy is required: knowing when to trust their predictions is equally critical. |
| [Mitigating Multimodal Hallucination Through Effective and Perception-Aware Granularity Alignment](https://doi.org/10.1109/taslpro.2026.3703183) | **IEEE TASLP'26** | 2026.01.01 | **Attention / Feature**: Hallucinations in Large Vision-Language Models (LVLMs) have garnered great attention in recent studies. |
| [Latent Attention Denoising](https://doi.org/10.18653/v1/2026.acl-long.1327) | **ACL'26** | 2026.01.01 | **Attention / Feature**: Visual hallucination remains a major obstacle to the reliability of Large Vision-Language Models (LVLMs). |
| [SmartSight](https://arxiv.org/abs/2512.18671) | **AAAI'26** | 2026.03.14 | **Attention / Feature**: Despite Video Large Language Models (Video-LLMs) having rapidly advanced in recent years, perceptual hallucinations pose a substantial safety risk, which severely restricts their real-world applicability. |
| [Listen like a Teacher](https://arxiv.org/abs/2511.14219) | **AAAI'26** | 2026.03.14 | **Attention / Feature**: The Whisper model, an open-source automatic speech recognition system, is widely adopted for its strong performance across multilingual and zero-shot settings. |
| [Focus Matters](https://arxiv.org/abs/2604.03556) | arXiv'26 | 2026.04.04 | **Attention / Feature**: In this work, we investigate hallucination from the perspective of attention-value dynamics inside LVLM vision encoders. |
| [HalluClear](https://arxiv.org/abs/2604.17284) | arXiv'26 | 2026.04.19 | **Attention / Feature**: Diagnosing, Evaluating and Mitigating Hallucinations in GUI Agents: While progress in GUI agents has been largely driven by industrial-scale training, ungrounded hallucinations often trigger cascading failures in real-world deployments. |
| [LLM-as-Judge Framework for Evaluating Tone-Induced Hallucination in Vision-Language Models](https://arxiv.org/abs/2604.18803) | arXiv'26 | 2026.04.20 | **Attention / Feature**: LLM-as-Judge Framework for Evaluating Tone-Induced Hallucination in Vision-Language Models. |
| [Hallucination reduction with CASAL: Contrastive Activation Steering For Amortized Learning](https://arxiv.org/abs/2510.02324) | **ICLR'26** | 2026.04.20 | **Attention / Feature**: Large Language Models (LLMs) exhibit impressive capabilities but often hallucinate, confidently providing incorrect answers instead of admitting ignorance. |
| [VCE](https://arxiv.org/abs/2604.19412) | **ICASSP'26** | 2026.04.21 | **Attention / Feature**: Large vision–language models (LVLMs) frequently suffer from Object Hallucination (OH), wherein they generate descriptions containing objects that are not actually present in the input image. |
| [Causal Evidence for Attention Head Imbalance in Modality Conflict Hallucination](https://arxiv.org/abs/2605.19250) | arXiv'26 | 2026.05.19 | **Attention / Feature**: Modality-conflict hallucination occurs when multimodal large language models (MLLMs) prioritize erroneous textual premises over contradictory visual evidence. |
| [Zina](https://arxiv.org/abs/2506.13130) | **CVPR'26** | 2026.06.01 | **Attention / Feature**: Multimodal Fine-grained Hallucination Detection and Editing: To this end, we propose a novel task of multimodal fine-grained hallucination detection and editing for MLLMs. |
| [One Token, Two Fates](https://arxiv.org/abs/2603.10360) | **CVPR'26** | 2026.06.01 | **Attention / Feature**: Current training-free methods tackle MLLM hallucination with separate strategies: either enhancing visual signals or suppressing text inertia. |
| [HAIT](https://doi.org/10.1109/cvprf71909.2026.00583) | **CVPR'26** | 2026.06.01 | **Attention / Feature**: Large vision-language models (LVLMs) often hallucinate objects due to language priors, including spurious cooccurrence patterns learned from pure text corpora. |
| [Attention Never Lie](https://doi.org/10.1109/cvprf71909.2026.00854) | **CVPR'26** | 2026.06.01 | Attention Never Lie: Visual Attention Defocus Reveals and Rectifies Hallucinations in MLLMs. |
| [CausalLens](https://doi.org/10.1109/cvpr54509.2026.00395) | **CVPR'26** | 2026.06.01 | **Attention / Feature**: Despite this progress, they remain prone to hallucination, where model outputs conflict with the visual input due to an over-reliance on textual priors. |
| [Envision, Attend, Then Respond](https://doi.org/10.1109/cvpr54509.2026.01704) | **CVPR'26** | 2026.06.01 | **Attention / Feature**: We propose Envision-Attend-Respond (EnAR), a training-free framework that leverages visual priors to steer the model’s attention toward counterfactual elements in the image. |
| [Unstitching the Chimera](https://doi.org/10.1109/cvpr54509.2026.00394) | **CVPR'26** | 2026.06.01 | **Attention / Feature**: We introduce a frame-first study of Chimera Hallucination: model stitches visual segments that exist in space and time but do not belong to the same event chain, producing a spurious continuous story. |
| [Evaluating and Easing Hallucinations for GUI Grounding](https://doi.org/10.1109/cvpr54509.2026.03748) | **CVPR'26** | 2026.06.01 | **Attention / Feature**: Evaluating and Easing Hallucinations for GUI Grounding. |
| [ReVCT](https://doi.org/10.1109/icme66108.2026.11790385) | **ICME'26** | 2026.07.01 | **Attention / Feature**: Unlike text-only large models, MLLMs are susceptible to hallucination when insufficient attention is allocated to vision tokens during image-grounded text generation. |
| [Unified Hallucination Fuzzing for Multimodal Large Language Models](https://arxiv.org/abs/2608.07525) | arXiv'26 | 2026.07.15 | **Attention / Feature**: Existing evaluations, predominantly based on static benchmarks, suffer from narrow taxonomical coverage and rapid performance saturation, failing to reflect model robustness in evolving real-world scenarios. |
| [Focus on This, Not That! Mitigating Hallucinations in LVLMs via Discriminative Visual Enhancement](https://doi.org/10.1007/978-981-92-3444-8_28) | **LNCS'26** | 2026.07.15 | **Attention / Feature**: Focus on This, Not That! Mitigating Hallucinations in LVLMs via Discriminative Visual Enhancement. |
| [Eliminating Object Hallucination in MLLMs via Convex Potential Flow Intervention](https://doi.org/10.1007/978-3-032-31441-3_33) | **LNCS'26** | 2026.07.25 | **Attention / Feature**: Eliminating Object Hallucination in MLLMs via Convex Potential Flow Intervention. |
| [When Model Priors Conflict with Visual Evidence: Mitigating Commonsense-Driven Hallucinations by Selective Prior Calibration](https://arxiv.org/abs/2607.29240) | arXiv'26 | 2026.07.31 | **Attention / Feature**: In vision--language models, commonsense-driven hallucination (CDH) occurs when a model's commonsense prior overrides clear visual evidence of an atypical state. |
| [Hallucination Risk Evaluation Framework for Question-Answering in Video-Language Models](https://arxiv.org/abs/2609.13288) | arXiv'26 | 2026.09.09 | **Attention / Feature**: We propose a black-box target-domain evaluation framework that improves the ranking of fixed VLM answers without updating the answering models. |
| [Multi-Faceted Evaluation and Mitigation of Emotion Hallucinations in MLLMs](https://arxiv.org/abs/2609.11154) | arXiv'26 | 2026.09.10 | **Attention / Feature**: Multimodal large language models (MLLMs) have shown strong potential in open-ended emotion understanding, yet they often generate emotion hallucinations. |
| [Grounding Whisper](https://doi.org/10.21437/interspeech.2026-1314) | **Interspeech'26** | 2026.09.27 | **Attention / Feature**: Whisper exhibits robust ASR performance but suffers from hallucinations on silence and non-speech audio, generating spurious transcriptions that undermine production reliability. |
| [Devils in Question Relay](https://arxiv.org/abs/2609.37568) | arXiv'26 | 2026.09.29 | **Relay Steering**: Identifies source-confused grounding hallucination in Audio-Visual LLMs and applies source-conditioned relay steering to suppress interference from unused modalities. |
| [MEDA](https://arxiv.org/abs/2612.16740) | **ICML'26** | 2026.09.29 | **Attention / Feature**: Editing LVLM activations has shown promise for mitigating hallucination with minimal cost. |
| [Beyond Attention Imbalance](https://arxiv.org/abs/2609.37263) | **ICML'26** | 2026.09.29 | **Attention / Feature**: While Large Vision-Language Models (LVLMs) achieve remarkable success, hallucinations remain a significant barrier to their reliable deployment. |
| [OmniConfess](https://arxiv.org/abs/2610.02999) | arXiv'26 | 2026.10.02 | **Attention / Feature**: Eliciting Token Confessions to Mitigate Omni-Modal Hallucination: Existing inference-time methods can reduce hallucinations, but rarely reveal which evidence sustains a generated commitment. |
| [Mitigating Video Hallucinations via Attention-Guided Representation Perturbation](https://arxiv.org/abs/2610.19728) | arXiv'26 | 2026.10.14 | **Attention / Feature**: Contrastive decoding (CD) can mitigate these hallucinations, but its effectiveness depends on how the negative branch weakens visual evidence. |
| [Omni-Woodpecker](https://arxiv.org/abs/2610.27103) | arXiv'26 | 2026.10.19 | **Evidence-Prior Rebalancing**: Training-free conflict diagnosis, orthogonal hidden-state decomposition, and representation rebalancing for cross-modal hallucination correction in Omni LLMs. |
| [DreamRealm](https://arxiv.org/abs/2611.06433) | arXiv'26 | 2026.11.04 | **Attention / Feature**: Multimodal large language models (MLLMs) remain prone to visual hallucinations when correct responses depend on subtle visual details. |
| [SADI](https://doi.org/10.1145/3799682.3841021) | **CIKM'26** | 2026.11.06 | **Attention / Feature**: Large Vision-Language Models (LVLMs) persistently suffer from object hallucinations, generating plausible yet factually incorrect outputs that fabricate objects non-existent in the visual input. |
| [VOPE](https://arxiv.org/abs/2511.13420) | **ACMMM'26** | 2026.11.09 | **Attention / Feature**: Most research on hallucinations in Large Vision-Language Models (LVLMs) focuses on factual description tasks that prohibit any output absent from the image. |
| [Geo3R](https://arxiv.org/abs/2607.21085) | **ACMMM'26** | 2026.11.09 | **Attention / Feature**: Geo3R: Mitigating Spatial Reasoning Hallucination in Multimodal Large Language Models. |
| [Mitigating Hallucinations in Large Vision-Language Models via Visual Consistency-Guided Intervention](https://doi.org/10.1145/3767308.3836340) | **ACMMM'26** | 2026.11.09 | **Attention / Feature**: Mitigating Hallucinations in Large Vision-Language Models via Visual Consistency-Guided Intervention. |
| [Ensuring Semantic Convergence to Visual Evidence for Hallucination Mitigation in MLLMs](https://doi.org/10.1145/3767308.3836339) | **ACMMM'26** | 2026.11.09 | **Attention / Feature**: Multimodal Large Language Models (MLLMs) have demonstrated remarkable performance in vision–language reasoning. |
| [Beyond the Logits](https://doi.org/10.1145/3767308.3835945) | **ACMMM'26** | 2026.11.09 | **Attention / Feature**: Multimodal Large Language Models (MLLMs) have shown remarkable capabilities, yet they are prone to visual hallucinations: generating text that contradicts visual evidence. |
| [Seeing Objects Is Not Enough: Mitigating Relation Hallucinations in Vision-Language Models](https://arxiv.org/abs/2612.05017) | arXiv'26 | 2026.12.03 | **Attention / Feature**: Although many prior studies have focused on mitigating object hallucinations, relation judgments pose a greater challenge because recognizing two objects does not by itself reveal how they are related. |
| [Modality-Decoupled Activation Steering for Hallucination Reduction in Audio-Visual Large Language Models](https://arxiv.org/abs/2612.10491) | arXiv'26 | 2026.12.03 | **Attention / Feature**: Hallucination remains a critical challenge in audio-visual large language models (avLLMs). |
| [Say What You See](https://arxiv.org/abs/2612.07587) | arXiv'26 | 2026.12.04 | **Attention / Feature**: Vision-language models hallucinate, emitting tokens whose semantics the image does not support. |
| [Mitigating Numerical Hallucinations in LVLMs via Counting-Sensitive Visual Enhancement](https://arxiv.org/abs/2612.16722) | arXiv'26 | 2026.12.10 | **Attention / Feature**: However, LVLMs still suffer from numerical hallucinations, generating quantities that are inconsistent with the visual input. |
| [FoRSE](https://arxiv.org/abs/2612.32055) | arXiv'26 | 2026.12.19 | **Attention / Feature**: Yet they often suffer from temporal hallucinations: they assert temporal information, such as the order or direction of events, that is not supported by the video. |
</details>

<details>
<summary><strong>💡 External Augmentation, Prompting & Verification (102 papers)</strong> &nbsp;<em>(click to expand)</em></summary>

| Method | Pub | Date | Methodology |
| :--- | :---: | :---: | :--- |
| [LURE](https://arxiv.org/pdf/2310.00754.pdf) | **ICLR'24** | 2023.10.1 | **Post-hoc Revision**: Trains an independent Reviser model specifically to detect and reconstruct hallucinated entities in outputs. |
| [Woodpecker](https://arxiv.org/abs/2310.16045) | **SCIS'24** | 2023.10.24 | **Agent Correction**: Calls external visual foundation models to verify entity facts, finally using an LLM to rewrite and correct. |
| [Enhancing Multimodal Large Language Models with Vision Detection Models](https://arxiv.org/pdf/2401.17981.pdf) | arXiv'24 | 2024.1.31 | **External Visual Guidance**: Feeds information identified by external object detection models directly to the MLLM as context. |
| [SKIP \N](https://arxiv.org/pdf/2402.01345.pdf) | arXiv'24 | 2024.2.12 | **Prompt Interruption**: Inserts newline characters into the prompt to break context formatting and alleviate language inertia. |
| [LogicCheckGPT](https://arxiv.org/pdf/2402.11622.pdf) | arXiv'24 | 2024.2.18 | **Logical Loop Verification**: Uses external language models to ask questions about generated claims for self-verification. |
| [Evaluating and Mitigating Number Hallucinations](https://arxiv.org/pdf/2403.01373.pdf) | arXiv'24 | 2024.3.3 | **Multi-Sampling Verification**: Designs a prompt repair strategy based on multi-sampling consistency specifically for number hallucinations. |
| [DVP](https://arxiv.org/pdf/2403.13513.pdf) | arXiv'24 | 2024.3.20 | **Counterfactual Prompting**: Introduces "What if" prompting to compel the model to self-reflect on its initial judgments. |
| [Pensieve (RCD)](https://arxiv.org/pdf/2403.14401.pdf) | **I&R'25** | 2024.3.21 | **Multi-Step Retrospective Prompting**: Adopts a "Retrospect-then-Compare" multi-step prompt to make the model review visual details for correction. |
| [ESREAL](https://arxiv.org/pdf/2403.16167.pdf) | arXiv'24 | 2024.3.26 | **Semantic Scoring & Reconstruction**: Extracts text for semantic reconstruction and uses external verifiers to score and block incorrect outputs. |
| [TVP](https://arxiv.org/pdf/2404.11207) | arXiv'24 | 2024.4.17 | **Original Image Overlay**: Overlays visual prompts (e.g., circles, bounding boxes) on the original image to force model attention. |
| [Visual Fact Checker](https://arxiv.org/pdf/2404.19752) | **CVPR'24** | 2024.4.30 | **Pipeline Agent**: Constructs a pipeline system containing claim extraction, external detection verification, and corrected generation. |
| [VDGD](https://arxiv.org/pdf/2405.15683) | arXiv'24 | 2024.5.24 | **Perception Detail Supplement**: Pre-supplements missing low-level visual perception details in the input prompt to bridge the gap. |
| [RITUAL](https://arxiv.org/pdf/2405.17821) | arXiv'24 | 2024.5.28 | **Multi-View Consistency**: Applies random geometric transformations to construct multiple views for consistency verification and correction. |
| [NoiseBoost](https://arxiv.org/pdf/2405.20081) | arXiv'24 | 2024.5.30 | **Noise Ensemble for Confidence Reduction**: Injects moderate noise and aggregates multiple outputs to lower model overconfidence. |
| [DBD](https://arxiv.org/pdf/2406.12663) | arXiv'24 | 2024.6.18 | **Prompt Detail Constraint**: Strictly controls the requested detail quantity via prompt to balance richness and hallucination rate. |
| [ARA](https://arxiv.org/pdf/2408.00555) | **TOMM'25** | 2024.8.1 | **Dynamic RAG Supplement**: Evaluates model uncertainty to actively trigger knowledge base retrieval for entity correction. |
| [Detect-then-Calibrate](https://arxiv.org/pdf/2408.09429) | arXiv'24 | 2024.8.18 | **External Detection Calibration**: Uses an external detector to locate relation errors, then applies template-based secondary correction. |
| [Look, Compare, Decide](https://arxiv.org/pdf/2408.17150) | arXiv'24 | 2024.8.30 | **Multi-Path Voting**: Adopts multi-view prompts and multi-path reasoning, aggregating and comparing answers. |
| [PACU](https://arxiv.org/pdf/2409.14484) | arXiv'24 | 2024.9.22 | **Joint Auxiliary Description**: Enhances prompt design and incorporates image auxiliary descriptions to provide richer visual anchors. |
| [Dentist](https://arxiv.org/pdf/2409.16494) | **TMLR'24** | 2024.9.24 | **External Discriminator System**: Builds a unified cross-modal diagnosis pipeline utilizing external discriminators to intercept and modify outputs. |
| [MemVR](https://arxiv.org/pdf/2410.03577) | **ICML'25** | 2024.10.4 | **Memory Retracing Confirmation**: Uses prompts to guide the model to actively re-extract visual clues for confirmation during generation. |
| [VHExpansion](https://arxiv.org/pdf/2410.11242) | arXiv'24 | 2024.10.15 | **Adversarial Test Cases**: Automatically generates adversarial complex prompts to expand input diversity and force the model to evade hallucinations. |
| [Thinking Before Looking](https://arxiv.org/pdf/2411.12591) | arXiv'24 | 2024.11.15 | **Explicit CoT Constraint**: Introduces Chain-of-Thought prompting, forcing the model to explicitly write out reasoning steps. |
| [TPO: A Topic-level Self-Correctional Approach](https://arxiv.org/pdf/2411.17265) | arXiv'24 | 2024.11.26 | **Topic-Level Self-Scoring**: The model generates a draft, then independently reviews and self-scores sub-topics for correction. |
| [VisVM](https://arxiv.org/pdf/2412.03704) | arXiv'24 | 2024.12.6 | **External Scoring Search**: Introduces an external Vision Value Model to assist tree search, guiding autoregressive generation. |
| [DEHALL](https://arxiv.org/pdf/2412.11124) | arXiv'24 | 2024.12.15 | **Multi-Perspective Cross-Checking**: Utilizes a bottom-up holistic reasoning framework combined with multi-perspective prompt verification. |
| [Toward Robust Hyper-Detailed Image Captioning](https://arxiv.org/pdf/2412.15484) | arXiv'24 | 2024.12.20 | **Multi-Agent Debate**: Deploys a multi-agent system with different roles for generation and cross-debate correction. |
| [EAGLE](https://arxiv.org/pdf/2501.02699) | arXiv'25 | 2025.1.6 | **Structured Coordinate Requirement**: Modifies prompt structures to force the model to output attached visual grounding coordinates. |
| [Socratic Questioning](https://arxiv.org/pdf/2501.02964) | arXiv'25 | 2025.1.7 | **Multi-Round Socratic Inquiry**: Employs Socratic questioning prompts to filter hallucinations through iterative self-inquiry. |
| [MIAVLM](https://arxiv.org/pdf/2501.10011) | arXiv'25 | 2025.1.17 | **Negative Instruction Constraint**: Explicitly introduces negative constraint instructions in the system prompt combined with multi-view verification. |
| [Poison as Cure](https://arxiv.org/pdf/2501.19164) | arXiv'25 | 2025.1.31 | **Physical Noise Injection**: Explicitly injects specific visual noise into the original image to inversely stimulate the model's evasion capability. |
| [CAP](https://arxiv.org/pdf/2502.08317) | arXiv'25 | 2025.2.12 | **Spatial Logic Rule Prompting**: Explicitly adds spatial relation logic rules into the prompt to correct spatial confusion. |
| [API Cutoff](https://arxiv.org/pdf/2502.15389) | arXiv'25 | 2025.2.21 | **API Truncation Focus**: Uses specific Cutoff prompts to truncate background processing, forcing the model to only describe foreground targets. |
| [Treble Counterfactual VLMs](https://arxiv.org/pdf/2503.06169) | arXiv'25 | 2025.3.6 | **Counterfactual Reasoning Injection**: Adds a causal reasoning prompt framework at the input to help the model identify illusions. |
| [MFP](https://arxiv.org/pdf/2503.14895) | arXiv'25 | 2025.3.19 | **Multi-Frequency Consensus Check**: Applies multi-frequency perturbations at the input and achieves consensus by contrasting answers across frequencies. |
| [Generate, but Verify](https://arxiv.org/pdf/2504.13169) | arXiv'25 | 2025.4.17 | **Resampling Verification**: Performs targeted retrospective resampling verification to filter errors after initial generation. |
| [Hydra](https://arxiv.org/pdf/2504.14395) | arXiv'25 | 2025.4.19 | **Agent Interaction Defense**: Deploys an agent containing reasoning, questioning, and summarization to defend against input attacks. |
| [BBVPE](https://arxiv.org/pdf/2504.21559) | arXiv'25 | 2025.4.30 | **Automated Patch Search**: Uses black-box optimization to automatically search for "visual prompt patches" that suppress hallucinations. |
| [EVRB](https://arxiv.org/pdf/2505.19498) | arXiv'25 | 2025.5.26 | **Bayesian Probability Check**: Applies a Bayesian perspective to strengthen the verification of the model's reliance on visual features during generation. |
| [When Semantics Mislead Vision](https://arxiv.org/pdf/2506.05551) | arXiv'25 | 2025.6.5 | **Scene Text Special Handling**: Adds specific interception prompts against semantic misleading in OCR scenarios. |
| [LPS](https://arxiv.org/pdf/2506.06729) | arXiv'25 | 2025.6.7 | **External Local Locking**: Locks onto local factual details in the image using an external retrieval system before answering. |
| [PostAlign](https://arxiv.org/pdf/2506.17901) | arXiv'25 | 2025.6.22 | **Grounding Lens Correction**: Uses multimodal grounding as an external lens to replace entities before finalizing the text generation. |
| [ReCo](https://arxiv.org/pdf/2506.22636) | arXiv'25 | 2025.6.27 | **Reminder Composition Prompt**: Attaches a structured "memo" in the prompt forcing the model to check essential elements. |
| [Preemptive Hallucination Reduction](https://arxiv.org/pdf/2506.22636) | arXiv'25 | 2025.6.27 | **Preemptive Input Interception**: Sets up an interception mechanism during the preprocessing of prompts and initial inputs. |
| [SENTINEL](https://arxiv.org/pdf/2507.12455) | **ICCV'25** | 2025.7.16 | **Early Sentence Truncation**: Implements factual truncation prompts in early sentence stages of generation to prevent error propagation. |
| [ViHallu](https://arxiv.org/pdf/2507.22003) | arXiv'25 | 2025.7.30 | **Variant Input Cross-Checking**: Constructs image perturbation variants and cross-checks their outputs to filter non-factual content. |
| [Prompt-in-Image](https://arxiv.org/pdf/2508.01678) | arXiv'25 | 2025.8.3 | **Physical Pixel Embedding**: Renders and embeds text instructions directly into image pixels to force the model's compliance. |
| [SAVER](https://arxiv.org/pdf/2508.03177) | arXiv'25 | 2025.8.5 | **Style Advance Notice**: External modules pre-identify image styles and entities, feeding the correct info via prompt. |
| [Hacking Hallucinations](https://arxiv.org/pdf/2508.04182) | arXiv'25 | 2025.8.6 | **Causal Element Disentanglement Scoring**: Executes causal sufficiency and necessity scoring via external algorithms from the black-box input side. |
| [APASI](https://arxiv.org/pdf/2509.11287) | arXiv'25 | 2025.9.14 | **Trap Pre-embedding & Evasion**: Intentionally prompts the model to generate hallucination traps first, then uses instructions to make it self-evade. |
| [Self-Consistency as a Free Lunch](https://arxiv.org/pdf/2509.23236) | arXiv'25 | 2025.9.27 | **Consistency Self-Reflection**: Utilizes self-consistency voting for reflective judgments in a purely black-box setting. |
| [GACD](https://arxiv.org/pdf/2509.03113) | arXiv'25 | 2025.10.1 | **Gradient-Guided Reflection**: Feeds back externally calculated gradient information as a prompt to trigger deep self-correction. |
| [ChainMPQ](https://arxiv.org/pdf/2510.06292v1) | arXiv'25 | 2025.10.7 | **Interleaved Step Constraint**: Requires the model to output reasoning chains following strict text-image interleaved steps to verify relations. |
| [When Images Speak Louder](https://arxiv.org/pdf/2510.10466v1) | arXiv'25 | 2025.10.12 | **External Reference Constraint**: Provides strong cross-modal retrieved information as references at the input to constrain free generation. |
| [Why LVLMs Are More Prone to Hallucinations in Longer Responses](https://arxiv.org/pdf/2510.20229v1) | arXiv'25 | 2025.10.23 | **Memory Management Prompt**: Analyzes the snowball effect and proposes long-context truncation strategies via prompts. |
| [Capturing Gaze Shifts for Guidance](https://arxiv.org/pdf/2510.22067) | arXiv'25 | 2025.11.10 | **Human Gaze Trajectory Input**: Inputs human eye-tracking gaze trajectories as additional features to guide model attention. |
| [Taming Object Hallucinations](https://arxiv.org/pdf/2511.09228v1) | arXiv'25 | 2025.11.12 | **Atomic Granularity Decomposition**: Requires the model to dismantle answers atomically with attached confidence, using external tools for verification. |
| [Hallucination Mitigation via Introspection](https://arxiv.org/pdf/2512.02981v1) | arXiv'25 | 2025.12.02 | **Cross-Modal Introspective Debate**: Deploys a network of introspective and external verification agents for interactive debate. |
| [CRoPS](https://arxiv.org/pdf/2601.00659v1) | arXiv'26 | 2026.01.02 | **Black-Box Universal Framework**: Integrates multiple plug-and-play external training-free methods into a universal suppression framework. |
| [Ground What You See](https://arxiv.org/pdf/2601.06224) | arXiv'26 | 2026.01.09 | **Diversified External Feedback**: Combines diversity sampling and external feedback loops for black-box optimization at generation. |
| [Hallucination Begins Where Saliency Drops](https://arxiv.org/pdf/2601.20279v1) | arXiv'26 | 2026.01.28 | **Saliency Interception Gate**: Actively refuses to answer when image saliency calculated by external tools falls below a threshold. |
| [Countering the Over-Reliance Trap](https://arxiv.org/pdf/2601.22451v1) | arXiv'26 | 2026.01.30 | **Pipeline Self-Verification**: Designs a black-box self-verification pipeline including proposition extraction, re-checking, and logic judgment. |
| [See It, Say It, Sorted](https://arxiv.org/pdf/2602.21497) | arXiv'26 | 2026.02.25 | **Iterative Evidence Pooling**: Expands a textual visual-evidence pool until each reasoning step is sufficiently grounded. |
| [GroundCount](https://arxiv.org/pdf/2603.10978) | arXiv'26 | 2026.03.11 | **Detector-Augmented Counting**: Converts object-detector outputs into structured prompts that ground spatial instance counts. |
| [V3Fusion](https://arxiv.org/pdf/2603.12669) | arXiv'26 | 2026.03.13 | **Diversity-Aware Model Fusion**: Selects complementary VLMs from visual-embedding disagreement and fuses their predictions. |
| [Multi-Agent Undercover Gaming](https://doi.org/10.1609/aaai.v40i8.37613) | **AAAI'26** | 2026.03.14 | **Counterfactual Multi-Agent Gaming**: Modifies reference images to expose hallucinating agents and replaces consensus-only debate with evidence-based factual verification. |
| [Kestrel](https://arxiv.org/pdf/2603.16664) | arXiv'26 | 2026.03.17 | **Evidence-Verified Self-Refinement**: Converts grounding-tool outputs into structured evidence and iteratively revises claims after verification. |
| [Look Twice](https://arxiv.org/pdf/2604.01280) | arXiv'26 | 2026.04.01 | **Prompt-Level Evidence Highlighting**: Marks query-relevant image regions and retrieved text so the model re-attends before answering. |
| [Dialectic-Med](https://arxiv.org/pdf/2604.11258) | arXiv'26 | 2026.04.13 | **Adversarial Multi-Agent Debate**: Uses proponent, visual-falsification opponent, and mediator agents to challenge unsupported diagnoses. |
| [R-CoV](https://arxiv.org/pdf/2604.20696) | arXiv'26 | 2026.04.22 | **Region-Aware Chain-of-Verification**: Extracts entities, requests coordinates and region descriptions, then verifies and rewrites the response. |
| [Multi-Agent Guidance](https://doi.org/10.1109/icassp55912.2026.11463505) | **ICASSP'26** | 2026.05.03 | **Multi-Agent Verification**: Coordinates specialized agents to identify and correct unsupported object and relationship claims. |
| [TIGER](https://arxiv.org/pdf/2606.00232) | arXiv'26 | 2026.05.29 | **Graph-Based Evidence Routing**: Separately builds observation and claim graphs, ranks unsupported facts, and repairs only high-risk claims. |
| [Reliability-Aware Multimodal RAG](https://arxiv.org/pdf/2606.15782) | arXiv'26 | 2026.06.14 | **Retrieval-Gated Abstention**: Aggregates external visual-neighbor evidence into reliability scores for answer, caution, or fallback decisions. |
| [BCEA](https://arxiv.org/pdf/2606.16667) | arXiv'26 | 2026.06.15 | **Conformal Evidence Acquisition**: Re-examines images under a bounded budget before choosing whether to answer or abstain. |
| [CoEV](https://arxiv.org/pdf/2606.18609) | arXiv'26 | 2026.06.17 | **Counter-Evidence Verification**: Bidirectionally checks medical assertions against localized visual evidence and corrects unsupported claims. |
| [CEBC](https://aclanthology.org/2026.acl-long.2142/) | **ACL'26** | 2026.07 | **Conformal Evidence-Bounded Editing**: Calibrates an external detector on held-out data and minimally revises unsupported object mentions under explicit risk bounds. |
| [ESC](https://arxiv.org/pdf/2607.02089) | arXiv'26 | 2026.07.01 | **Emotional Self-Correction**: Uses an external verifier and emotional feedback cues to trigger training-free reflective revision. |
| [Hallucination-Free GUI Grounding via...](https://arxiv.org/abs/2608.09654) | arXiv'26 | 2026.08.10 | **Hallucination-Free GUI Grounding via...**: We propose a regression-free framework where a frozen MLLM performs instruction parsing and a dedicated grounding model handles precise localization without. |
| [When Visual Signals Mislead](https://arxiv.org/abs/2608.11024) | arXiv'26 | 2026.08.11 | **When Visual Signals Mislead**: We present VISOR (Visual-Operational Remediation), a unified framework that couples null-image-based diagnosis with routed remediation. |
| [Test-Time Hallucination Control in...](https://arxiv.org/abs/2608.11474) | arXiv'26 | 2026.08.11 | **Test-Time Hallucination Control in...**: We propose Test-Time Hallucination Mitigation (TTH) method, a novel training-free method that addresses both limitations. |
| [Your VLM Knows the...](https://arxiv.org/abs/2608.21819) | arXiv'26 | 2026.08.22 | **Your VLM Knows the...**: Building on this finding, we propose PatchGate, a training-free, single-pass framework that reads patch-level lexical evidence from LM decoder layers to construct a. |
| [Learning to Decode Against...](https://arxiv.org/abs/2602.00559) | arXiv'26 | 2026.09.29 | **Learning to Decode Against...**: We introduce OmniVCHall, a benchmark designed to systematically evaluate both isolated and compositional hallucinations in video multimodal large language models. |
| [Instruction Lens Score](https://arxiv.org/abs/2605.12258) | arXiv'26 | 2026.09.29 | **Instruction Lens Score**: In this paper, we present an in-depth analysis of instruction token embeddings and reveal that they implicitly encode visual information while effectively filtering. |
| [Learning from Fine-Grained Visual...](https://arxiv.org/abs/2605.31312) | arXiv'26 | 2026.09.29 | **Learning from Fine-Grained Visual...**: In this work, we propose In-Context Visual Contrastive Optimization (IC-VCO). |
| [From Suppression to Repair](https://arxiv.org/abs/2610.11826) | arXiv'26 | 2026.10.08 | **From Suppression to Repair**: In this paper, we propose ResOT, a training-free method that repairs representations at inference time through localized distribution alignment. |
| [From Token Correction to...](https://arxiv.org/abs/2610.17706) | arXiv'26 | 2026.10.13 | **From Token Correction to...**: To mitigate this issue, we propose Evidence-Guided Visual Claim Admission (EGVCA), a training-free framework that admits a semantic claim only when it receives. |
| [Not Every Mention Is a Claim](https://arxiv.org/abs/2610.23610) | arXiv'26 | 2026.10.16 | **Not Every Mention Is a Claim**: To separate them from real hallucinations, we introduce NAME-Bench (Non-Assertive Mention Evaluation Benchmark), 25,497 object mentions from captions that five VLMs. |
| [Robustness of Internal Signals...](https://arxiv.org/abs/2610.27041) | arXiv'26 | 2026.10.19 | **Robustness of Internal Signals...**: When given an image and a text prompt, vision-language models (VLMs) can produce seemingly sophisticated text responses. |
| [HALMES](https://arxiv.org/abs/2611.09957) | arXiv'26 | 2026.10.26 | **HALMES**: To address this issue, we first analyze the relationship between internal attention features and hallucinated token segments in LVLMs, revealing that. |
| [CLOSE](https://arxiv.org/abs/2611.28589) | arXiv'26 | 2026.11.21 | **CLOSE**: Vision-language models frequently describe objects absent from the image because of language priors. |
| [SEAM](https://arxiv.org/abs/2611.34598) | arXiv'26 | 2026.11.25 | **SEAM**: To address these limitations, we propose SEAM, a self-evolving and adaptive probing framework for automatic MLLM hallucination evaluation. |
| [One Model, Two Failure Modes](https://arxiv.org/abs/2612.20803) | arXiv'26 | 2026.12.13 | **One Model, Two Failure Modes**: Large vision-language models (LVLMs) hallucinate objects in two regimes: open generation (free-form captioning) and factual probes (binary existence judgment). |
| [When Seeing Overrides Hearing](https://arxiv.org/abs/2612.21914) | arXiv'26 | 2026.12.14 | **When Seeing Overrides Hearing**: To address these limitations, we propose ABC (Attention Balancing and Cross-Modal Correction), a training-free decoding framework for AV-LLMs. |
| [CounterSign](https://arxiv.org/abs/2612.33263) | arXiv'26 | 2026.12.20 | **CounterSign**: In this work, we identify two complementary internal signals of these models: internal generation states, which are highly discriminative of hallucination as. |
| [Not Every ROI Is Reliable Evidence](https://arxiv.org/abs/2612.32899) | arXiv'26 | 2026.12.20 | **Not Every ROI Is Reliable Evidence**: We introduce \textbf{Med-GraphCURE}, a training-free framework that constructs graph-guided \textbf{C}ompact and \textbf{U}nified \textbf{R}egion \textbf{E}vidence. |
| [Where Medical Responses First...](https://arxiv.org/abs/2612.34602) | arXiv'26 | 2026.12.21 | **Where Medical Responses First...**: To address these limitations, we propose MedFH, a unified framework for First-Hallucination-aware detection and correction. |

| [Risk-aware Selective Prompting for Hallucination Mitigation in Large Vision-Language Models](https://arxiv.org/abs/2605.28123) | arXiv'26 | 2026.05.27 | **Verification / RAG**: Prompt-based verification is widely used to mitigate hallucinations in large vision-language models (LVLMs), yet when it helps remains poorly understood. |
| [RelCheck](https://arxiv.org/abs/2609.27890) | arXiv'26 | 2026.08.21 | **Verification / RAG**: Dual-Evidence Spatial Grounding for VLM Hallucination Correction: Multimodal large language models (MLLMs) frequently generate text that is inconsistent with the input image. |
| [Semantic-Spatial Agreement Verification for Mitigating Object Hallucination in Multimodal Large Language Models](https://arxiv.org/abs/2609.17269) | arXiv'26 | 2026.09.15 | **Verification / RAG**: We propose Semantic-Spatial Agreement Verification (SSAV), a training-free method for verifying object claims. |
| [TAVR-VLM](https://arxiv.org/abs/2606.26874) | **LNCS'26** | 2026.09.22 | TAVR-VLM: Risk-Conditioned Causal Grounding for Hallucination-Resistant Report Generation. |
| [Mitigating Visual Hallucinations via Evidence-Guided Multi-Image Reasoning in Visual Retrieval-Augmented Generation](https://arxiv.org/abs/2510.09733) | **ACMMM'26** | 2026.11.09 | **Verification / RAG**: However, in such multi-image settings, VLMs still often suffer from visual hallucinations and struggle to accurately identify the question-relevant evidence needed for reliable reasoning. |
| [EVA](https://arxiv.org/abs/2611.33706) | arXiv'26 | 2026.11.25 | **Verification / RAG**: Hallucinations in multimodal large language models (MLLMs) often arise from visual assumptions that go unchecked. |
</details>

<p align="right"><a href="#top">⬆ Back to Top</a></p>

---

## 🎯 Evaluation Metrics & Benchmarks

### 📏 Four Families of Evaluation Metrics

| Family | Representative Metrics | Granularity | Judge-Free? | Key Strength / Caveat |
| :--- | :--- | :---: | :---: | :--- |
| **I. Deterministic Lexical & Discriminative** | `CHAIR_i`, `CHAIR_s`, `POPE` (Acc/P/R/F1/FPR) | Object / Sentence / Binary QA | ✅ | Cheap and reproducible; vulnerable to Yes-bias and shorter captions |
| **II. Open-Vocabulary & Semantic Grounding** | `CCEval Coverage`, `OpenCHAIR`, `ALOHa`, `AMBER` | Open-Vocab / Joint | △ | Extends beyond fixed MSCOCO vocab; parser/LLM-extractor quality matters |
| **III. Model-Judged & Reasoning-Chain** | `FAITHSCORE`, `VALOR-EVAL`, `Reefknot R_score`, `MIRAGE` (F_step/F_claim/LHS) | Atomic Claim / CoT Step | ❌ | Captures intermediate reasoning & complex relations; check judge-human agreement |
| **IV. Abstention, Modality-Dominance & Multi-Image** | `VQAv2-IDK`, `CMM` (PA/HR), `POPEv2` (TNR/PBO), `MIHBench`, `VidHal` (NDCG) | Counterfactual / Multi-Img / Video | △ | Disentangles bias, abstention, cross-modal dominance, and temporal order |

<p align="center">
  <img src="./assets/fig7_benchmarks.png" width="94%" alt="Four-Quadrant Taxonomy of MLLM Hallucination Benchmarks" />
</p>

<details>
<summary><strong>📋 Comprehensive Benchmark List (145 benchmarks)</strong> &nbsp;<em>(click to expand)</em></summary>

| Benchmark | Pub | Date | Size | Task | Metric | Object | Attribute | Relation | Other / Focus | LLM Free | Human Ann. Free |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [CHAIR](https://arxiv.org/abs/1809.02156) | EMNLP'18 | 2018.09 | 5,000 | Gen | CHAIR | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ |
| [POPE](https://arxiv.org/pdf/2305.10355.pdf) | EMNLP'23 | 2023.05 | 3,000 | Dis | Acc/P/R/F1 | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ |
| [MME](https://arxiv.org/pdf/2306.13394.pdf) | NeurIPS’25 | 2023.06.23 | 1,457 | Dis | Acc/Score | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ |
| [M-HalDetect](https://arxiv.org/pdf/2308.06394.pdf) | AAAI'24 | 2023.08 | 16,000 | Dis | Reward Score | ✅ | ✅ | ✅ | Fine-grained | ❌ | ❌ |
| [CIEM](https://arxiv.org/pdf/2309.02301.pdf) | NeurIPS-W'23| 2023.09 | 40,367 | Dis | Acc/P/R/F1/Specificity | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ |
| [MMHal-Bench](https://arxiv.org/pdf/2309.14525.pdf) | ACL'24 | 2023.09.25 | 96 | Gen | LLM Rating | ✅ | ❌ | ❌ | Model Bias | ❌ | ✅ |
| [GAVIE](https://arxiv.org/pdf/2306.14565.pdf) | ICLR'24 | 2023.09.29 | 1,000 | Dis & Gen | LLM Rating | ✅ | ✅ | ✅ | Env/Action/Comp | ❌ | ✅ |
| [NOPE](https://arxiv.org/pdf/2310.05338.pdf) | **ACL-W'24** | 2023.10.09 | 36,133 | Gen | Acc/METEOR | ✅ | ❌ | ❌ | Negative Pronoun | ❌ | ✅ |
| [HaELM](https://arxiv.org/pdf/2308.15126.pdf) | arXiv'23 | 2023.10.10 | 25,000 | Gen | LLM Rating | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ |
| [FAITHSCORE](https://arxiv.org/pdf/2311.01477.pdf) | **EMNLP-F'24** | 2023.11.02 | 2,000 | Gen | FaithScore | ✅ | ✅ | ✅ | Obj. Counting | ❌ | ❌ |
| [Bingo](https://arxiv.org/pdf/2311.03287.pdf) | arXiv'23 | 2023.11.07 | 370 | Gen | Human Assessment | ✅ | ✅ | ✅ | Model Bias | ✅ | ❌ |
| [AMBER](https://arxiv.org/pdf/2311.07397.pdf) | arXiv'23 | 2023.11.13 | 15,220 | Dis & Gen | AMBER Score | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ |
| [RAH-Bench](https://arxiv.org/pdf/2311.16479.pdf) | arXiv'23 | 2023.11.27 | 3,000 | Dis | False Positive Rate | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ |
| [HallusionBench](https://arxiv.org/pdf/2310.14566.pdf) | **CVPR'24** | 2023.11.28 | 1,129 | Dis | LLM Rating | ✅ | ✅ | ✅ | Visual Illusion | ✅ | ❌ |
| [CCeval](https://arxiv.org/pdf/2310.01779.pdf) | arXiv'23 | 2023.12.03 | 100 | Gen | CHAIR/Coverage | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ |
| [MERLIM](https://arxiv.org/pdf/2312.02219.pdf) | **CVPR-W'25** | 2023.12.03 | 31,373 | Dis & Gen | Accuracy | ✅ | ❌ | ✅ | Visual Grounding | ✅ | ❌ |
| [FGHE](https://arxiv.org/pdf/2312.01701.pdf) | MMM'24 | 2023.12.04 | 200 | Dis | Acc/P/R/F | ✅ | ✅ | ✅ | Behaviour | ❌ | ❌ |
| [OpenCHAIR](https://arxiv.org/pdf/2312.03631.pdf) | **EMNLP'24** | 2023.12.06 | 4,863 | Gen | OpenCHAIR | ✅ | ✅ | ❌ | Open-Vocabulary | ❌ | ✅ |
| [CorrelationQA](https://arxiv.org/pdf/2402.03757.pdf) | arXiv'24 | 2024.02.06 | 7,308 | Dis | Acc | ✅ | ❌ | ❌ | Spurious Images | ❌ | ✅ |
| [ViGoR](https://arxiv.org/pdf/2402.06118.pdf) | arXiv'24 | 2024.02.09 | 16,000 | Gen | Fine-Grained Reward| ✅ | ✅ | ✅ | Grounding | ❌ | ❌ |
| [VQAv2-IDK](https://arxiv.org/pdf/2402.09717.pdf) | ICASSP'24 | 2024.02.15 | 6,624 | Dis | Acc | ❌ | ❌ | ❌ | IDK (IK) | ✅ | ❌ |
| [MHaluBench](https://arxiv.org/pdf/2402.03190.pdf) | ACL'24 | 2024.02.20 | 620 | Gen | Acc/P/R/F | ✅ | ✅ | ❌ | T2I | ✅ | ✅ |
| [MAD-Bench](https://arxiv.org/pdf/2402.13220.pdf) | arXiv'24 | 2024.02.20 | 1,000 | Gen | Acc | ✅ | ✅ | ❌ | Deceptive Prompts | ✅ | ✅ |
| [VHTest](https://arxiv.org/pdf/2402.14683v1.pdf) | ACL'24 | 2024.02.22 | 1,200 | Dis & Gen | Acc | ✅ | ✅ | ❌ | Visual Hallucination | ❌ | ❌ |
| [Hal-Eval](https://arxiv.org/pdf/2402.15721.pdf) | ACMMM'24 | 2024.02.24 | 10,000 | Dis & Gen | Acc/Score | ✅ | ✅ | ✅ | Event Hallucination | ✅ | ❌ |
| [Number Hallucinations](https://arxiv.org/pdf/2403.01373.pdf) | arXiv'24 | 2024.03.03 | 20,000 | Dis | Acc / Consistency | ✅ | ✅ | ❌ | Object Counting | ❌ | ✅ |
| [EvalDial](https://arxiv.org/pdf/2403.10492.pdf) | arXiv'24 | 2024.03.15 | N/A | Dis & Gen| Acc | ✅ | ✅ | ❌ | Dialogue Hallucination| ❌ | ✅ |
| [PHD](https://arxiv.org/pdf/2403.11116.pdf) | CVPR'25 | 2024.03.17 | 102,564 | Dis | PhD Index | ✅ | ✅ | ✅ | Sentiment | ❌ | ❌ |
| [MM-UPD](https://arxiv.org/pdf/2403.20331) | arXiv'24 | 2024.03.29 | 2,095 | Dis | Acc | ❌ | ❌ | ❌ | Unsolvable (UPD) | ❌ | ❌ |
| [ALOHa](https://arxiv.org/pdf/2404.02904v1.pdf) | arXiv'24 | 2024.04.03 | N/A | Gen | ALOHa | ✅ | ❌ | ❌ | Captioning Metric | ❌ | ❌ |
| [VALOR-EVAL](https://arxiv.org/pdf/2404.13874) | **ACL-F'24** | 2024.04.22 | 211 | Gen | Faithfulness & Coverage | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| [THRONE](https://arxiv.org/pdf/2405.05256) | CVPR'24 | 2024.05.08 | 5,000 | Gen | P/R/F | ✅ | ❌ | ❌ | Free-form Generations | ❌ | ✅ |
| [MRHal-Bench](https://arxiv.org/pdf/2405.11165) | NeurIPS'24 | 2024.05.18 | N/A | Gen | Preference Score | ✅ | ✅ | ❌ | Multi-round Conv | ❌ | ✅ |
| [VLind-Bench](https://arxiv.org/pdf/2406.08702) | arXiv'24 | 2024.06.13 | 2,576 | Dis | Acc (Y/N) | ✅ | ❌ | ❌ | Language Priors | ❌ | ✅ |
| [MMRel](https://arxiv.org/pdf/2406.09121) | arXiv'24 | 2024.06.13 | 22,500 | Dis & Gen | Acc | ✅ | ❌ | ✅ | Relation Understanding| ❌ | ❌ |
| [Med-HallMark](https://arxiv.org/pdf/2406.10185) | arXiv'24 | 2024.06.14 | 889,125 | Dis & Gen | MediHall Score | ✅ | ✅ | ❌ | Medical Context | ❌ | ✅ |
| [AutoHallusion](https://arxiv.org/pdf/2406.10900) | **EMNLP-F'24** | 2024.06.16 | 3,129 | Dis | Acc | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ |
| [MFC Bench](https://arxiv.org/pdf/2406.11288) | arXiv'24 | 2024.06.17 | 35,000 | Dis & Gen | Acc/F1 | ❌ | ❌ | ❌ | Manipulation/OOC/Veracity | ❌ | ❌ |
| [CHAIR-MEN](https://arxiv.org/pdf/2406.14492) | arXiv'24 | 2024.06.20 | N/A | Gen | CHAIR-MEN / FaithScore | ✅ | ❌ | ❌ | Metric Method | ✅ | ✅ |
| [HQHBench](https://arxiv.org/pdf/2406.17115) | arXiv'24 | 2024.06.24 | 4,000 | Dis & Gen | Hallucination Rate | ✅ | ✅ | ✅ | OCR/Action/Counting | ❌ | ✅ |
| [VideoHallucer](https://arxiv.org/pdf/2406.16338) | arXiv'24 | 2024.06.24 | 1,800 | Dis & Gen | Acc | ✅ | ❌ | ✅ | Temporal/Extrinsic | ❌ | ❌ |
| [R-Bench](https://arxiv.org/pdf/2406.16449) | ICML'24 | 2024.06.24 | 8,030 | Dis | Acc/P/R/F1 | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ |
| [MMHalSnowball](https://arxiv.org/pdf/2407.00569) | arXiv'24 | 2024.06.30 | 4,973 | Dis | Acc | ✅ | ✅ | ❌ | Generated Distractions | ❌ | ✅ |
| [MedVH](https://arxiv.org/pdf/2407.02730) | arXiv'24 | 2024.07.03 | 2,000 | Dis & Gen | Characterization Score| ✅ | ✅ | ❌ | Medical Context | ❌ | ❌ |
| [ROPE](https://arxiv.org/abs/2407.06192) | NeurIPS'24 | 2024.07.08 | 5,000 | Gen | Accuracy | ✅ | ✅ | ✅ | Multi-Object | ✅ | ✅ |
| [BEAF](https://arxiv.org/pdf/2407.13442) | ECCV'24 | 2024.07.18 | 26,064 | Dis | TU/IG/SB/ID | ✅ | ❌ | ❌ | Before-After Changes | ❌ | ✅ |
| [HaloQuest](https://arxiv.org/pdf/2407.15680) | ECCV'24 | 2024.07.22 | 7,748 | Gen | Acc | ✅ | ❌ | ❌ | Synthetic Images / VQA | ❌ | ❌ |
| [MMINSTRUCT](https://arxiv.org/pdf/2407.15838) | arXiv'24 | 2024.07.22 | 973,000 | Gen | Acc | ✅ | ✅ | ✅ | Instruction Tuning | ❌ | ❌ |
| [Hallu-PI](https://arxiv.org/pdf/2408.01355) | arXiv'24 | 2024.08.02 | 1,260 | Dis | Acc | ✅ | ✅ | ✅ | Perturbed Inputs | ❌ | ✅ |
| [Reefknot](https://arxiv.org/pdf/2408.09429) | ACL'25 | 2024.08.18 | 21,560 | Dis & Gen | R-score | ❌ | ❌ | ✅ | Perceptive / Cognitive | ❌ | ✅ |
| [Pfram](https://arxiv.org/pdf/2409.01151) | arXiv'24 | 2024.09.02 | N/A | Dis | Pfram | ✅ | ❌ | ❌ | Alignment Method | ✅ | ✅ |
| [ODE](https://arxiv.org/abs/2409.09318) | CVPR'25 | 2024.09.14 | 8,786 | Dis & Gen | AMBER/Acc | ✅ | ✅ | ❌ | Open-Set | ✅ | ❌ |
| [LLSAVisionQA](https://arxiv.org/pdf/2409.09748) | arXiv'24 | 2024.09.15 | 4,989 | Gen | Acc | ❌ | ✅ | ❌ | Low-level Perception | ❌ | ❌ |
| [CAST](https://arxiv.org/pdf/2409.11007) | arXiv'24 | 2024.09.17 | 15,000 | Dis & Gen | Similarity | ✅ | ✅ | ✅ | Self-consistency | ❌ | ✅ |
| [FIHA](https://arxiv.org/pdf/2409.13612) | arXiv'24 | 2024.09.20 | N/A | Dis & Gen | Acc/P/R/F1 | ✅ | ✅ | ✅ | Eval Method | ✅ | ✅ |
| [EventHallusion](https://arxiv.org/pdf/2409.16597) | arXiv'24 | 2024.09.25 | 711 | Dis & Gen | Accuracy | ❌ | ❌ | ❌ | Video Event | ❌ | ❌ |
| [JourneyBench](https://arxiv.org/pdf/2409.12953) | arXiv'24 | 2024.09.25 | 13,500 | Dis & Gen | Acc | ✅ | ✅ | ❌ | Imaginary VQA | ❌ | ❌ |
| [TUBench](https://arxiv.org/pdf/2410.04107) | arXiv'24 | 2024.10.05 | 2,354 | Dis | Acc | ✅ | ❌ | ✅ | Unanswerable Qs | ❌ | ❌ |
| [LongHallGen](https://arxiv.org/pdf/2410.09962) | arXiv'24 | 2024.10.13 | 6,485 | Dis & Gen | Accuracy | ✅ | ✅ | ❌ | Long Context | ❌ | ✅ |
| [MM-SY](https://arxiv.org/pdf/2410.11302) | arXiv'24 | 2024.10.15 | N/A | Dis | Sycophancy Rate | ✅ | ✅ | ✅ | Sycophancy Eval | ❌ | ✅ |
| [Magnifier Prompt](https://arxiv.org/pdf/2410.11701) | arXiv'24 | 2024.10.15 | N/A | Gen | Acc | ✅ | ❌ | ❌ | Prompt Method | ✅ | ✅ |
| [DeCo](https://arxiv.org/pdf/2410.11779) | **ICLR'25** | 2024.10.15 | N/A | Gen | Acc | ✅ | ❌ | ❌ | Decoding Method | ✅ | ✅ |
| [CMM](https://arxiv.org/pdf/2410.12787) | **NeurIPS'25** | 2024.10.16 | 2,400 | Dis | PA/HR | ✅ | ✅ | ✅ | Modality Dominance | ❌ | ❌ |
| [Trust but Verify](https://arxiv.org/pdf/2410.13121) | arXiv'24 | 2024.10.17 | 10,500 | Gen | hscore/tscore | ✅ | ✅ | ❌ | In the Wild Eval | ❌ | ✅ |
| [AVHBench](https://arxiv.org/abs/2410.18325) | **ICLR'25** | 2024.10.24 | 5,302 QAs / 1,106 captions | Dis & Gen | Acc/P/R/F1/METEOR/CIDEr | ✅ | ❌ | ❌ | Cross-Modal | ❌ | ❌ |
| [Tri-HE](https://arxiv.org/pdf/2410.23114) | arXiv'24 | 2024.11.03 | 1,920 | Dis | Acc | ✅ | ❌ | ✅ | Triplet-Level Eval | ❌ | ❌ |
| [H-POPE](https://arxiv.org/pdf/2411.04077) | arXiv'24 | 2024.11.06 | 1,920 | Dis | Acc/P/R/F1 | ✅ | ✅ | ❌ | Coarse-to-fine | ✅ | ❌ |
| [VIDHAL](https://arxiv.org/pdf/2411.16771) | **TMLR'26** | 2024.11.25 | 1,000 | Dis | NDCG | ✅ | ✅ | ❌ | Temporal | ❌ | ❌ |
| [VidHalluc](https://arxiv.org/abs/2412.03735) | **CVPR'25** | 2024.12.04 | 5,002 videos | Dis & Gen | ACH/TSH Acc, STH Score | ❌ | ❌ | ❌ | Temporal / Video | ❌ | ❌ |
| [HALLUCINOGEN](https://arxiv.org/pdf/2412.20622) | arXiv'24 | 2024.12.29 | 90,000 | Dis & Gen | Acc | ✅ | ❌ | ❌ | Object Hallucination | ❌ | ✅ |
| [CAOS](https://arxiv.org/pdf/2501.15046) | arXiv'25 | 2025.01.25 | 2,000 | Gen | CAOS Score | ✅ | ❌ | ❌ | Object Similarities | ❌ | ✅ |
| [Mirage in the Eyes](https://arxiv.org/pdf/2501.15269) | arXiv'25 | 2025.01.25 | 1,000 | Dis | Acc / HR | ✅ | ✅ | ✅ | Attack/Attention Sink | ✅ | ✅ |
| [LanP](https://arxiv.org/pdf/2502.12359) | arXiv'25 | 2025.02.17 | 340 | Dis | Acc | ✅ | ❌ | ❌ | Language Priors | ❌ | ❌ |
| [MedHallTune](https://arxiv.org/pdf/2502.20780) | arXiv'25 | 2025.02.28 | 1,000,000 | Dis & Gen | Acc | ✅ | ✅ | ❌ | Medical Context | ❌ | ✅ |
| [RePOPE](https://arxiv.org/pdf/2504.15707) | arXiv'25 | 2025.04.22 | 3,000 | Dis | Acc/F1 | ✅ | ❌ | ❌ | Annotation Errors | ✅ | ❌ |
| [QAVisualGenome & QA-FB15k](https://arxiv.org/pdf/2505.01958) | arXiv'25 | 2025.05.04 | N/A | Dis & Gen | Acc | ✅ | ✅ | ✅ | Visual Object Eval | ❌ | ❌ |
| [Localizing Before Answering](https://arxiv.org/pdf/2505.00744) | arXiv'25 | 2025.05.05 | 67,000 | Gen | Acc / Loc | ✅ | ❌ | ❌ | Grounded Medical | ❌ | ❌ |
| [Antidote](https://arxiv.org/pdf/2504.20468) | CVPR'25 | 2025.05.07 | N/A | Gen | Acc | ✅ | ❌ | ❌ | CP-Bench Mitigation | ✅ | ✅ |
| [EmotionHallucer](https://arxiv.org/pdf/2505.11405) | arXiv'25 | 2025.05.16 | 2,742 | Dis | Acc | ❌ | ✅ | ❌ | Emotion Psychology | ❌ | ❌ |
| [MIRAGE](https://arxiv.org/pdf/2505.24238) | **NeurIPS'25** | 2025.06.02 | 1,329 | Gen | F_step/F_claim/LHS | ❌ | ❌ | ✅ | Reasoning Chains | ❌ | ❌ |
| [KIE-HVQA](https://arxiv.org/abs/2506.20168) | **NeurIPS'25** | 2025.06.24 | N/A | Dis & Gen | Hallucination-Free Acc | ❌ | ❌ | ❌ | Degraded OCR | ❌ | ❌ |
| [MMMC](https://arxiv.org/pdf/2507.07151) | arXiv'25 | 2025.07.09 | 5,000 | Dis & Gen | Acc | ✅ | ✅ | ✅ | Modality Conflict | ❌ | ✅ |
| [LOTUS](https://arxiv.org/pdf/2507.19362) | arXiv'25 | 2025.07.25 | N/A | Dis | Alignment/Bias| ❌ | ❌ | ❌ | Societal Bias/Pref | ❌ | ❌ |
| [MIHBench](https://arxiv.org/pdf/2508.00726) | **ACMMM'25** | 2025.08.01 | 3,527 imgs / 4,000 Qs | Dis & Gen | Acc | ✅ | ❌ | ❌ | Multi-Image Reasoning | ❌ | ❌ |
| [HOPE](https://arxiv.org/pdf/2508.06530) | arXiv'25 | 2025.08.03 | N/A | Gen | Precision Drop| ✅ | ✅ | ❌ | Misleading Distractors | ❌ | ✅ |
| [POPEv2](https://arxiv.org/abs/2508.04567) | **AAAI'26** | 2025.08.06 | 1,000 | Dis | Acc/P/R/F1/TNR/PBO | ✅ | ❌ | ❌ | Counterfactual | ✅ | ✅ |
| [SHALE](https://arxiv.org/pdf/2508.09584) | arXiv'25 | 2025.08.14 | 30,100 | Dis & Gen | Acc | ✅ | ✅ | ✅ | Fine-grained | ❌ | ✅ |
| [HUmbleBench](https://arxiv.org/pdf/2509.09658) | arXiv'25 | 2025.09.11 | 22,831 | Dis | Rejection Acc | ✅ | ✅ | ✅ | Epistemic Humility | ❌ | ✅ |
| [VHBench-10](https://arxiv.org/pdf/2509.13836) | arXiv'25 | 2025.09.17 | 10,000 | Dis | Acc | ✅ | ✅ | ✅ | Vision Perspective | ❌ | ❌ |
| [ChartHal](https://arxiv.org/pdf/2509.17481) | arXiv'25 | 2025.09.22 | 1,062 | Dis & Gen | Acc | ❌ | ❌ | ❌ | Chart Understanding | ❌ | ❌ |
| [ColorBlindnessEval](https://arxiv.org/pdf/2509.19070) | arXiv'25 | 2025.09.23 | 500 | Dis & Gen | Acc | ❌ | ✅ | ❌ | Color Blindness Tests | ✅ | ❌ |
| [Common-O Bench](https://arxiv.org/pdf/2511.03768v1) | arXiv'25 | 2025.11.05 | 10,500 | Dis & Gen | Acc | ✅ | ❌ | ✅ | Reasoning Across Scenes| ❌ | ❌ |
| [Causal-HalBench](https://arxiv.org/pdf/2511.10268v1) | arXiv'25 | 2025.11.13 | N/A | Gen | Acc | ✅ | ❌ | ❌ | Causal Intervention | ❌ | ✅ |
| [What Color Is It](https://arxiv.org/pdf/2511.13400v2) | arXiv'25 | 2025.11.17 | N/A | Dis | Acc | ❌ | ✅ | ❌ | Text-Interference | ❌ | ✅ |
| [MVI-Bench](https://arxiv.org/pdf/2511.14159v1) | arXiv'25 | 2025.11.18 | 1,248 | Dis & Gen | MVI-Sensitivity | ✅ | ✅ | ✅ | Misleading Visual | ❌ | ❌ |
| [PIH](https://arxiv.org/pdf/2601.05201v1) | arXiv'26 | 2026.01.08 | N/A | Gen | PIH Ablation | ✅ | ❌ | ❌ | Prompt-Induced | ✅ | ✅ |
| [EH-Benchmark](https://doi.org/10.1016/j.inffus.2025.103631) | **Information Fusion'26** | 2026.02 | N/A | Dis & Gen | N/A | ❌ | ❌ | ❌ | Ophthalmology | ❌ | ❌ |
| [CFHR](https://arxiv.org/pdf/2602.05437v1) | arXiv'26 | 2026.02.05 | N/A | Dis | CFHR | ❌ | ❌ | ❌ | Counterfactual | ❌ | ❌ |
| [SPD-Faith Bench](https://arxiv.org/pdf/2602.07833) | arXiv'26 | 2026.02.08 | N/A | Dis & Gen | Faithfulness | ✅ | ✅ | ✅ | CoT Faithfulness | ❌ | ❌ |
| [VLM-UQBench](https://arxiv.org/pdf/2602.09214) | arXiv'26 | 2026.02.09 | 600 | Dis | UQ Sens./Corr. | ✅ | ✅ | ❌ | Multimodal Uncertainty | ✅ | ❌ |
| [RSHalluEval](https://arxiv.org/pdf/2602.10799) | arXiv'26 | 2026.02.11 | 2,023 | Dis & Gen | Hallucination-Free Rate | ✅ | ✅ | ✅ | Remote Sensing | ❌ | ❌ |
| [RSHBench](https://arxiv.org/pdf/2603.02754) | arXiv'26 | 2026.03.03 | N/A | Dis & Gen | Acc / Hallucination Rate | ✅ | ✅ | ✅ | Remote Sensing | ✅ | ❌ |
| [FINER](https://arxiv.org/pdf/2603.17662) | arXiv'26 | 2026.03.18 | N/A | Dis | Acc / Hallucination Rate | ✅ | ✅ | ✅ | Fine-Grained Negatives | ✅ | ❌ |
| [FREAK](https://arxiv.org/pdf/2603.19765) | arXiv'26 | 2026.03.20 | N/A | Dis | Accuracy | ✅ | ✅ | ✅ | Counter-Commonsense | ✅ | ❌ |
| [GameplayQA](https://arxiv.org/abs/2603.24329) | **ACL'26** | 2026.03.25 | 2.4K | Dis | Acc | ❌ | ❌ | ❌ | Gameplay Video | ❌ | ❌ |
| [CDH-Bench](https://arxiv.org/pdf/2603.27982) | arXiv'26 | 2026.03.30 | N/A | Dis | CF-Acc/CFAD/CCR/RPD | ✅ | ✅ | ✅ | Commonsense Conflict | ✅ | ❌ |
| [M2-Verify](https://arxiv.org/pdf/2604.01306) | arXiv'26 | 2026.04.01 | 469,000+ | Dis | Micro-F1 | ✅ | ✅ | ✅ | Scientific Claims | ✅ | ❌ |
| [DetailVerifyBench](https://arxiv.org/pdf/2604.05623) | arXiv'26 | 2026.04.07 | 1,000 | Dis | Span/Token Localization | ✅ | ✅ | ✅ | Long Captions | ✅ | ❌ |
| [VLM-DeflectionBench](https://arxiv.org/pdf/2604.12033) | arXiv'26 | 2026.04.13 | 2,775 | Dis & Gen | Acc / Deflection | ✅ | ✅ | ✅ | Retrieval Conflict | ✅ | ❌ |
| [DO-Bench](https://arxiv.org/pdf/2604.22822) | arXiv'26 | 2026.04.18 | N/A | Dis | PriorRobust/PerceptionAbility | ✅ | ❌ | ❌ | Error Attribution | ✅ | ❌ |
| [VisualTextTrap](https://arxiv.org/pdf/2604.17375) | arXiv'26 | 2026.04.19 | 6,057 | Dis & Gen | TOIH Level / Acc | ✅ | ✅ | ✅ | Text-Overlay Video | ✅ | ❌ |
| [Med-StepBench](https://arxiv.org/pdf/2605.10002) | arXiv'26 | 2026.05.11 | 1,000,000+ | Dis | Step Acc / Hallucination | ✅ | ✅ | ✅ | 3D Medical Reasoning | ✅ | ❌ |
| [HalluCXR](https://arxiv.org/pdf/2605.20469) | arXiv'26 | 2026.05.19 | 15,408 | Gen | F1 / Hallucination Rate | ✅ | ✅ | ❌ | Chest Radiographs | ❌ | ❌ |
| [MM-Snowball](https://arxiv.org/pdf/2606.00622) | arXiv'26 | 2026.05.30 | N/A | Dis & Gen | Snowballing Rate | ✅ | ✅ | ✅ | Multi-Turn Dialogue | ❌ | ❌ |
| [ChronoPhyBench](https://arxiv.org/pdf/2606.07962) | arXiv'26 | 2026.06.06 | 10,000+ | Dis | Acc / Hallucination Rate | ✅ | ✅ | ✅ | Physical Dynamics | ✅ | ❌ |
| [ClinHallu](https://arxiv.org/pdf/2606.14697) | arXiv'26 | 2026.06.12 | 7,031 | Dis | Stage-Wise HR | ✅ | ✅ | ✅ | Medical Reasoning | ❌ | ❌ |
| [MotionHalluc](https://arxiv.org/pdf/2606.23061) | arXiv'26 | 2026.06.22 | 1,540 | Dis & Gen | Acc / Hallucination Rate | ❌ | ❌ | ✅ | Video Motion | ✅ | ❌ |
| [GI Hallucination Detection](https://arxiv.org/pdf/2606.24115) | arXiv'26 | 2026.06.23 | 4,392 | Dis | AUC | ✅ | ✅ | ❌ | GI Endoscopy | ✅ | ❌ |
| [MedBench v5](https://arxiv.org/pdf/2606.24155) | arXiv'26 | 2026.06.23 | N/A | Dis & Gen | Process Audit | ✅ | ✅ | ✅ | Clinical Stressors | ❌ | ❌ |
| [CRISP](https://arxiv.org/pdf/2606.26535) | arXiv'26 | 2026.06.25 | N/A | Dis | Consistency | ❌ | ❌ | ✅ | Spatial Intelligence | ✅ | ❌ |
| [GAVEL](https://arxiv.org/pdf/2606.26923) | arXiv'26 | 2026.06.25 | N/A | Dis & Gen | Verification/Localization | ✅ | ✅ | ✅ | Grounded Caption Errors | ❌ | ❌ |
| [HalluAudio](https://aclanthology.org/2026.acl-long.1797/) | **ACL'26** | 2026.07 | 5,000+ | Dis & Gen | Acc / Hallucination Rate | ❌ | ❌ | ❌ | Speech/Sound/Music | ✅ | ❌ |
| [MissingBench-Verified](https://arxiv.org/pdf/2607.18673) | arXiv'26 | 2026.07.21 | N/A | Dis | Accuracy | ✅ | ✅ | ❌ | Missing Object Parts | ✅ | ❌ |
| [CONCOR](https://arxiv.org/abs/2611.30460) | arXiv'26 | 2026.11.23 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Contrastive Decoding | ❌ | ❌ |
| [LIVE](https://arxiv.org/abs/2611.35892) | arXiv'26 | 2026.11.26 | N/A | Dis | Acc / HR | ✅ | ❌ | ❌ | Multi-Image | ❌ | ❌ |
| [HalluWord](https://arxiv.org/abs/2611.40884) | arXiv'26 | 2026.11.30 | N/A | Dis | Acc / HR | ✅ | ❌ | ❌ | Word-Level | ❌ | ❌ |

| [OmniHalluc-L](https://arxiv.org/abs/2606.03614) | **EMNLP'26** | 2026.01.01 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Omni-Modal | ❌ | ❌ |
| [VERHallu](https://arxiv.org/abs/2601.10010) | arXiv'26 | 2026.01.15 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ✅ | Video / Temporal | ❌ | ❌ |
| [GHOST](https://doi.org/10.1109/wacv61042.2026.00596) | **WACV'26** | 2026.03.06 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Fine-Grained Eval | ❌ | ❌ |
| [Dr.V](https://arxiv.org/abs/2509.11866) | **IJCV'26** | 2026.05.20 | N/A | Dis & Gen | Acc / HR | ✅ | ✅ | ✅ | Video / Temporal | ❌ | ❌ |
| [ReactBench](https://arxiv.org/abs/2605.29579) | arXiv'26 | 2026.05.28 | N/A | Dis & Gen | Acc / HR | ✅ | ✅ | ❌ | Cause Attribution | ❌ | ❌ |
| [ELV-Halluc](https://arxiv.org/abs/2508.21496) | **CVPR'26** | 2026.06.01 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ✅ | Video / Temporal | ❌ | ❌ |
| [SVHalluc](https://arxiv.org/abs/2606.02642) | **CVPR'26** | 2026.06.01 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Audio / Speech | ❌ | ❌ |
| [Fine-Grained Multi-Image Object Hallucination Benchmark](https://arxiv.org/abs/2608.30653) | **CVPR'26** | 2026.06.01 | N/A | Dis & Gen | Acc / HR | ✅ | ✅ | ✅ | Multi-Image | ❌ | ❌ |
| [MoHallBench](https://arxiv.org/abs/2607.01117) | arXiv'26 | 2026.07.01 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ✅ | Video / Temporal | ❌ | ❌ |
| [FaithViP](https://doi.org/10.1109/tcsvt.2026.3708848) | **IEEE TCSVT'26** | 2026.07.01 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Visual Prompts | ❌ | ❌ |
| [KnowHal](https://arxiv.org/abs/2608.03782) | arXiv'26 | 2026.08.04 | N/A | Dis & Gen | Acc / HR | ✅ | ✅ | ✅ | Knowledge Conflict | ❌ | ❌ |
| [No Place to Hide](https://arxiv.org/abs/2606.31933) | **LNCS'26** | 2026.09.25 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ✅ | Video / Temporal | ❌ | ❌ |
| [Hallucination Benchmark for Speech Foundation Models](https://arxiv.org/abs/2510.16567) | **Interspeech'26** | 2026.09.27 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Audio / Speech | ❌ | ❌ |
| [MISHAP-Bench](https://arxiv.org/abs/2609.33893) | arXiv'26 | 2026.09.27 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Audio / Speech | ❌ | ❌ |
| [Before the Token Commits](https://arxiv.org/abs/2609.34772) | arXiv'26 | 2026.09.28 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Diffusion VLM | ❌ | ❌ |
| [Benchmarking VLM Medical Hallucination across 5 Modalities](https://arxiv.org/abs/2611.29934) | arXiv'26 | 2026.11.23 | N/A | Dis & Gen | Acc / HR | ✅ | ✅ | ❌ | Medical VLM | ❌ | ❌ |
| [Beyond Visual Hallucinations](https://arxiv.org/abs/2612.03202) | arXiv'26 | 2026.12.02 | N/A | Dis & Gen | Acc / HR | ✅ | ✅ | ✅ | Video / Temporal | ❌ | ❌ |
| [Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding](https://arxiv.org/abs/2612.04816) | arXiv'26 | 2026.12.03 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ✅ | Video / Temporal | ❌ | ❌ |
| [CrossExam](https://arxiv.org/abs/2612.20789) | arXiv'26 | 2026.12.13 | N/A | Dis & Gen | Acc / HR | ✅ | ✅ | ❌ | Fine-Grained Eval | ❌ | ❌ |
| [SBHA](https://doi.org/10.1007/978-981-92-9108-3_6) | **LNCS'26** | 2026.12.14 | N/A | Dis & Gen | Acc / HR | ✅ | ❌ | ❌ | Fine-Grained Eval | ❌ | ❌ |
</details>

*Legend: `Dis` = discriminative; `Gen` = generative. `LLM Free` and `Human Ann. Free` cover both benchmark construction and official scoring.*

<p align="right"><a href="#top">⬆ Back to Top</a></p>

---

## 🛠️ Popular Open-Source Codebases & Toolkits

Selected official repositories for evaluating and mitigating MLLM hallucinations:

| Project | Role / Pipeline Level | Official Repository | Highlights |
| :--- | :--- | :--- | :--- |
| **lmms-eval** | Evaluation Harness | [EvolvingLMMs-Lab/lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval) | Unified MLLM evaluation suite supporting POPE, HallusionBench, MME, and more |
| **VLMEvalKit** | Evaluation Harness | [open-compass/VLMEvalKit](https://github.com/open-compass/VLMEvalKit) | OpenCompass multimodal benchmark & model evaluation toolkit |
| **CHAIR** | Metric (`Gen`) | [LisaAnne/Hallucination](https://github.com/LisaAnne/Hallucination) | Classic caption object hallucination metrics (`CHAIR_i`, `CHAIR_s`) |
| **POPE** | Benchmark (`Dis`) | [RUCAIBox/POPE](https://github.com/RUCAIBox/POPE) | Standard polling-based object probing evaluation benchmark |
| **AMBER** | Benchmark (`Dis & Gen`) | [junyangwang0410/AMBER](https://github.com/junyangwang0410/AMBER) | LLM-free discriminative + generative hallucination benchmark |
| **HallusionBench** | Benchmark (`Dis`) | [tianyi-lab/HallusionBench](https://github.com/tianyi-lab/HallusionBench) | Visual illusion & entangled language-hallucination diagnostic suite |
| **RLHF-V** | Model-Level Alignment | [RLHF-V/RLHF-V](https://github.com/RLHF-V/RLHF-V) | Segment-level human correctional preference alignment |
| **RLAIF-V** | Model-Level Alignment | [RLHF-V/RLAIF-V](https://github.com/RLHF-V/RLAIF-V) | Open-source trustworthy MLLM feedback alignment |
| **VCD** | Token-Level Decoding | [DAMO-NLP-SG/VCD](https://github.com/DAMO-NLP-SG/VCD) | Visual Contrastive Decoding baseline for training-free mitigation |
| **OPERA** | Token-Level Decoding | [shikiw/OPERA](https://github.com/shikiw/OPERA) | Over-trust penalty & retrospection-allocation decoding |
| **MemVR** | Token-Level Intervention | [1zhou-Wang/MemVR](https://github.com/1zhou-Wang/MemVR) | Low-overhead visual retracing intervention during decoding |
| **Woodpecker** | Response-Level Revision | [BradyFU/Woodpecker](https://github.com/BradyFU/Woodpecker) | Training-free post-hoc visual verification & correction framework |
| **Omni-Woodpecker (OWP)** | Token/Hidden-State Rebalancing | [ZiiJianLiu/Omni-Woodpecker](https://github.com/ZiiJianLiu/Omni-Woodpecker) | Training-free evidence-prior rebalancing for cross-modal hallucinations in Omni LLMs |

<p align="right"><a href="#top">⬆ Back to Top</a></p>

---

## 🔭 Open Research Problems

Derived from the **attribution gap** recurring across the literature—a lower hallucination rate seldom reveals *at which pipeline level* the error was removed:

| Direction | Core Open Question | What Counts as Progress |
| :--- | :--- | :--- |
| **1. Data Curation** | Which training examples teach models to separate what they *see* from what they *expect*? | Fixed-budget comparisons of corrected captions, rare scenes, and counterfactual pairs reporting both masked TNR and rare-object recall. |
| **2. Knowledge Integration** | How should models resolve conflicts among the image, retrieved passages, and parametric knowledge? | Tests pairing the same image/question with up-to-date, outdated, and inconclusive passages—reporting accuracy, abstention, and agreement separately. |
| **3. Modality Expansion** | When does an added audio stream supply evidence versus competing with vision? | Matched clips with synchronized, delayed, and unrelated audio scoring visual, auditory, and temporal claims separately. |
| **4. Unified & Agentic Evaluation** | Do gains transfer across binary vs. free-form formats, and when do early visual errors persist across trajectories? | Shared claim sets scored in both formats; trajectory replays locating the first unsupported step and measuring recovery after reinspection. |
| **5. Explainability** | Can mechanistic explanations *predict* which intervention will fix a hallucination on a held-out example? | Predicted intervention sites outperforming matched control sites on held-out errors and already-correct responses. |

<p align="right"><a href="#top">⬆ Back to Top</a></p>

---

## 📚 Surveys & Reviews

### I. Foundations and Comprehensive Surveys of Hallucination in LLMs
1. [Survey of Hallucination in Natural Language Generation](https://arxiv.org/pdf/2202.03629.pdf) (2022.02.07)
2. [Siren's Song in the AI Ocean: A Survey on Hallucination in Large Language Models](https://arxiv.org/pdf/2309.01219.pdf) (2023.09.03)
3. [A Survey of Hallucination in Large Foundation Models](https://arxiv.org/pdf/2309.05922.pdf) (2023.09.11)
4. [Cognitive Mirage: A Review of Hallucinations in Large Language Models](https://arxiv.org/pdf/2309.06794.pdf) (2023.09.13)
5. [LightHouse: A Survey of AGI Hallucination](https://arxiv.org/pdf/2401.06792.pdf) (2024.01.08)
6. [Loki's Dance of Illusions: A Comprehensive Survey of Hallucination in Large Language Models](https://arxiv.org/pdf/2507.02870.pdf) (2025.07.06)
7. [A Comprehensive Taxonomy of Hallucinations in Large Language Models](https://arxiv.org/pdf/2508.01781) (2025.08.03)
8. [Large Language Models Hallucination: A Comprehensive Survey](https://arxiv.org/pdf/2510.06265.pdf) (2025.10.05)
9. [A Concise Review of Hallucinations in LLMs and their Mitigation](https://arxiv.org/pdf/2512.02527) (2025.12.02)
10. [Hallucination Is Not One Thing: A Two-Axis Taxonomy for Structured Diagnosis in Generative AI](https://doi.org/10.1109/access.2026.3718830) (**IEEE Access 2026**, 2026.01.01)

### II. Core Surveys on Hallucination in MLLMs/VLMs
11. **[A Survey on Hallucination in Large Vision-Language Models](https://arxiv.org/pdf/2402.00253.pdf) (2024.02.01)**
12. **[Hallucination of Multimodal Large Language Models: A Survey](https://arxiv.org/pdf/2404.18930.pdf) (2024.04.29)**
13. **[Unveiling Hallucination in Text, Image, Video, and Audio Foundation Models: A Comprehensive Survey](https://arxiv.org/pdf/2405.09589.pdf) (2024.05.20)**
14. **[Review of Hallucination Understanding in Large Language and Vision Models](https://arxiv.org/pdf/2510.00034.pdf) (2025.09.26)**
15. [From Perception to Cognition: A Survey of Vision-Language Interactive Reasoning in Multimodal Large Language Models](https://arxiv.org/pdf/2509.25373.pdf) (2025.09.29)
16. **[Distorted or Fabricated? A Survey on Hallucination in Video LLMs](https://arxiv.org/pdf/2604.12944) (2026.04.14)**
17. **[Hallucination in Multimodal Foundation Models: A Survey on Causes, Corrections, and Evaluations](https://arxiv.org/abs/2410.15359)** (2024.10.20)
18. **[Hallucination in Multimodal Large Language Models: A Comprehensive Review of Causes, Detection, and Mitigation](https://doi.org/10.1007/s10462-026-11759-4)** (**AI Review 2026**, 2026.11.23)

### III. Hallucination Evaluation, Detection, and Benchmarks
19. **[Benchmark Evaluations, Applications, and Challenges of Large Vision Language Models: A Survey](https://arxiv.org/pdf/2501.02189.pdf) (2025.01.04)**
20. **[A Survey of Multimodal Hallucination Evaluation and Detection](https://arxiv.org/pdf/2507.19024.pdf)** (**IJCV 2026**, arXiv 2025.07.25)
21. [Hallucination to Truth: A Review of Fact-Checking and Factuality Evaluation in Large Language Models](https://arxiv.org/pdf/2508.03860) (2025.08.05)

### IV. Hallucination Mitigation, RAG Augmentation, and Agents
22. [A Comprehensive Survey of Hallucination Mitigation Techniques in Large Language Models](https://arxiv.org/pdf/2401.01313.pdf) (2024.01.02)
23. [Towards Trustworthy Retrieval Augmented Generation for Large Language Models: A Survey](https://arxiv.org/pdf/2502.06872.pdf) (2025.02.08)
24. [Ask in Any Modality: A Comprehensive Survey on Multimodal Retrieval-Augmented Generation](https://arxiv.org/pdf/2502.08826.pdf) (2025.02.12)
25. [LLM-based Agents Suffer from Hallucinations: A Survey of Taxonomy, Methods, and Directions](https://arxiv.org/pdf/2509.18970.pdf) (2025.09.26)
26. [Mitigating Hallucination in Large Language Models (LLMs): An Application-Oriented Survey on RAG, Reasoning, and Agentic Systems](https://arxiv.org/pdf/2510.24476.pdf) (2025.10.28)
27. [Attribution Techniques for Mitigating Hallucinated Information in RAG Systems: A Survey](https://arxiv.org/pdf/2601.19927.pdf) (2026.01.10)
28. [Explainable Hallucination Mitigation in Large Language Models: A Survey](https://doi.org/10.1002/widm.70110) (2026.07.01)
29. [Retrieval-Augmented Generation and Prompt Engineering for Hallucination-Free Multimodal Large Language Models: A Systematic Review](https://doi.org/10.1007/s44443-026-01574-w) (**JKSU-CIS 2026**, 2026.12.14)

### V. Domain-Specific Applications and Novel Perspectives
30. [A Survey on Large Language Model Hallucination via a Creativity Perspective](https://arxiv.org/pdf/2402.06647.pdf) (2024.02.02)
31. [A Survey of LLM-based Agents in Medicine: How far are we from Baymax?](https://arxiv.org/pdf/2502.11211.pdf) (2025.02.16)
32. [Medical Hallucinations in Foundation Models and Their Impact on Healthcare](https://arxiv.org/pdf/2503.05777.pdf) (2025.02.26)
33. [A Systematic Literature Review of Code Hallucinations in LLMs](https://arxiv.org/pdf/2511.00776) (2025.11.02)
34. [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review of Robustness, Grounding, Hallucination, and Uncertainty](https://doi.org/10.2196/preprints.102330) (2026.05.25)
35. [Phantom References: Hallucinated Citations That Survive Peer Review at Top-Tier Conferences](https://arxiv.org/pdf/2607.00738) (2026.07.01)
36. [A Taxonomy of Machine Hallucination in Radiology](https://doi.org/10.1148/ryai.250203) (**Radiology: AI 2026**, 2026.03.01)
37. [Rethinking Medical LLM Hallucinations: A System-Level Survey](https://doi.org/10.1016/j.ibmed.2026.100537) (**Intelligence-Based Medicine 2026**, 2026.11.01)
<p align="right"><a href="#top">⬆ Back to Top</a></p>

---

## 📝 Citation

If you find this survey or repository useful in your research, please consider citing:

```bibtex
@article{liu2026survey_mllm_hallucination,
  title={A Survey of Hallucinations in MLLMs: From Pipeline Taxonomy to Mitigation and Evaluation},
  author={Liu, Zijian and Wu, Chu and Duan, Junxian and Shan, Caifeng and Yang, Ming-Hsuan and Fu, Chaoyou and He, Ran},
  journal={Under Review},
  year={2026}
}
```

---

## 🤝 Contributing

Contributions are warmly welcome! As MLLM hallucination research moves rapidly, feel free to open a **Pull Request** or **Issue** to add new papers, correct publication venues (e.g., arXiv → conference/journal upgrades), or suggest new benchmarks.

1. Format entries to match the existing collapsible tables (markdown links to arXiv or official proceedings).
2. Keep each methodology description concise (**1 sentence**).
3. Use the **initial arXiv submission date** (or conference acceptance date if no preprint exists) for sorting.
