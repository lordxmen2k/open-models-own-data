# Licensing: open weight is not open source

This is a gap in the existing shelf, and it is the one most likely to cause an expensive mistake. The evidence file records what has been verified and what has not.

## The definitional finding

The Open Source Initiative's **Open Source AI Definition 1.0** requires that code be available under OSI-approved licences, that parameters (weights) be available under OSI-approved terms, and that data information be sufficient to exercise the freedoms — either the full dataset with rights to use, study, share and modify, or enough information to obtain it.

OSI's **ATO 2026** analysis found that **zero of the 60 most prominent open-weight models would meet that definition**, even where the code component uses an OSI-approved licence. The pattern is that an approved licence is applied to the code while the weights are governed by acceptable-use policies or custom terms.

OSI's own position is that the Open Source Definition is a point on a spectrum and anything before it is not open source. Its analysis is explicit that an OSI-approved licence is necessary but insufficient.

**Consequence for the book:** every adoption survey in this space says "open-weight", and a book that says "open source" throughout would be wrong about its own subject.

## The enforceability problem

**Reuters Practical Law, "Open-Weight AI Model Licensing" (1 September 2026)** is the most authoritative legal treatment found. Its findings:

- "While called 'open,' most open-weight AI models are closed in crucial ways."
- **AI models are unlikely to be copyrightable.** Unlike the software components of an AI system, models probably do not satisfy copyright eligibility requirements such as creative expression and human authorship.
- If models are neither copyrightable nor patentable, model licences "may be treated as contracts, though with legal and practical enforceability issues" — the article cites *ProCD, Inc. v. Zeidenberg*, 86 F.3d 1447 (7th Cir. 1996) on treating licences as ordinary contracts.
- Attribution requirements "may be unenforceable if an open-weight AI model is determined to not be copyrightable."
- Ethical restrictions face a further hurdle: plaintiffs must overcome a presumption that contract terms are covenants rather than conditions (Restatement (Second) of Contracts § 227).
- **"None of the licenses described in this article meet the OSAID."**
- Most foundation models are trained on copyrighted material, and the data volume required "makes it difficult to avoid using copyrighted content". Providers risk infringement suits by disclosing training-data details.

**Acceptable Use Policies for Foundation Models** (arXiv:2409.09041) adds the practical enforcement picture. Open developers distribute weights for download and local execution, so they "have few ways of monitoring downstream use", and open developers "often cannot enforce their acceptable use policies against individual users, so prohibiting a larger number of uses may come at less cost." Use restrictions may also fail to propagate to software that receives inputs from the model.

But the paper reaches the conclusion that matters commercially: **"private sector licensees will likely comply with acceptable use policies of open-weight foundation models due to the legal risk associated with noncompliance."** An unenforceable restriction is still a restriction an enterprise legal team will honour.

## The licence map

**Status: the table below is compiled from a secondary comparison published 7 November 2026 and has NOT been verified against the licence texts. Before the book uses any row, check the licence file in the model repository.** The structural finding is robust even where individual rows need checking.

Unconditional commercial use with no conditions beyond keeping the notice, under MIT, Apache-2.0 or OpenMDW-1.1: DeepSeek-V4.1-Flash, GLM-5.3-Flash, MiMo-V2.6, Qwen3.8-27B, gpt-oss, Gemma 4, Nemotron 3.5.

Conditional licences with real triggers:

| Family | Licence | Trigger to watch |
| --- | --- | --- |
| Qwen3.8-Flash-Next | Qwen Community License 1.0 | No MaaS or AI coding/office assistants; display required at 100M MAU or US$20M monthly revenue |
| Meta Muse Spark Open | Muse Model License, 15 Oct 2026, gated | MaaS above US$20M revenue in 12 months needs a separate agreement; "Built with Muse Spark Open" on every product; models trained on outputs are Derivatives |
| Meta Llama 4 | Llama 4 Community License, 5 Apr 2025 | 700M MAU gate; "Built with Llama" attribution; **multimodal models carry no rights for EU-based licensees** |
| Mistral Large 4 | Mistral Ecosystem Open-Weight License | Any MaaS business needs a separate commercial licence |
| Mistral Medium 3.5, Devstral 2 | Modified MIT | No rights if company revenue exceeded US$20M in the previous month |
| Kimi K3.1 Pro | Kimi K3.1-Pro License | MaaS above US$20M in 12 months needs a separate agreement |
| GLM-5.3 | GLM-5.3 License | MaaS above US$10B in 12 months triggers security review |
| MiniMax M3.1-Flash | MiniMax Community License | Base grant reads non-commercial; above US$20M yearly revenue needs prior written authorisation |
| StepFun Step-5-Preview | StepFun Model License 1.0 | Hardware makers shipping it as a device feature; MaaS above US$20M |
| Baidu ERNIE-5.5-Flash-Base | ERNIE 5.5 Flash Base License v1.0, 5 Nov 2026 | **Territory only; excludes EU, UK and South Korea**; above US$50M annual revenue needs authorisation; outputs may not improve any other model |
| Liquid AI LFM3 | LFM Open License v1.0 | Commercial use only under US$10M annual revenue including affiliates |
| Thinking Machines Inkling | Apache-2.0 plus Model AUP, 15 Jul 2026 | The AUP claims to bind anyone who downloads the weights |
| NVIDIA older Nemotron | NVIDIA Open Model License, 24 Oct 2025 | Rights end if a safety guardrail is disabled |

Two rows are the ones most likely to surprise an enterprise reader: the Llama 4 multimodal exclusion for EU-based licensees, and the Baidu territory exclusion covering the EU, UK and South Korea. A model that is perfectly usable in one jurisdiction may carry no rights at all in another.

## What the book should say

1. Say "open weight" and define it. Reserve "open source" for models that meet the OSI definition, and note that as of late 2026 the count is zero among the 60 most prominent.
2. Treat the licence as a deployment input, not a footnote. Territory exclusions, MaaS triggers, revenue caps and output-derivative clauses are the terms that decide whether a build is permitted.
3. Distinguish enforceability from compliance. A restriction that may be unenforceable is still one a legal team will honour, because the risk of non-compliance is asymmetric.
4. Keep the map dated and generated. Licences change — Gemma 4 moved to Apache-2.0 with a page update on 1 April 2026 — so the map belongs in `data/inventory.csv` with an as-of date, not in prose.