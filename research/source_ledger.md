# Source ledger

Every claim in the book must trace to an entry here. Each entry carries an evidence class, a URL, the date the source was checked, and what it does and does not support.

Classes:

- **PRIMARY** — the originating document, dataset or regulation.
- **SECONDARY** — a faithful report of a primary source, usually journalism.
- **VENDOR** — published by a party with a commercial interest in the conclusion.
- **DERIVED** — computed here from shown inputs.
- **ESTIMATE** — a modelled figure, not an observation.
- **UNVERIFIED** — found only in a summary; not confirmed at source.

## Adoption

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| VENDOR | 55% of enterprises use open-weight models; 70% of tech companies; 64% of firms with 100,000+ employees. n=125 of 129 chief-level officers at an invitation-only summit. | Wing VC, State of the Union in Enterprise AI 2026 — https://www.wing.vc/state-of-enterprise-ai | 2026-12-05 |
| VENDOR | 42% run open weights in production, up from 31% in July; 3% have never evaluated one. N=200, 83 production users. | Futurum, 26 Oct 2026 — https://futurumgroup.com/insights/enterprises-embrace-open-weights-but-infrastructure-sellers-profit-most/ | 2026-12-05 |
| VENDOR | Open weights are 5% of metered AI consumption, against 36% for Microsoft 365 Copilot and 29% for Claude. N=100. | Same | 2026-12-05 |
| VENDOR | 15% tried and dropped Llama against 9% who plan to keep it; Llama fell from 55% to 35% of production accounts. N=511. | Same | 2026-12-05 |
| ESTIMATE | Open-source at 19% of tokens and 4% of spend; token share up from 11%, spend share down from 6%; average token price down 3.3x. Modelled from roughly 400 decision-makers. | Menlo Ventures, 2026: The State of Enterprise AI — https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf | 2026-12-05 |
| VENDOR | 9 million installs a month; over 1 billion model downloads; 188.9k GitHub stars. Self-reported. | Ollama figures via https://statlyst.com/best/best-open-source-llm-tools-for-local-use | 2026-12-05 |

## Outcomes

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| VENDOR | In-house open-weight builds report sustained ROI at scale in 10% of cases; 25% no traction; 17% at scale for external solutions; 52% of non-users lack the skills. Sample size not published. | Futurum, 26 Oct 2026 — https://futurumgroup.com/insights/enterprises-embrace-open-weights-but-infrastructure-sellers-profit-most/ | 2026-12-05 |
| PRIMARY | 95% of organisations getting zero return; 5% of integrated pilots extracting millions. 300+ public initiatives, 52 interviews, 153 leader surveys, January-June 2025. Self-described preliminary. | MIT NANDA, The GenAI Divide — https://storage.ghost.io/c/44/95/449506ca-034e-480f-9725-fcde08ef1cc1/content/files/2025/09/The-GenAI-Divide-STATE-OF-AI-IN-BUSINESS-2025.pdf | 2026-12-05 |
| SECONDARY | Purchased tools and partnerships succeeded about 67% of the time; internal builds roughly one-third as often. The report itself states the correlation does not prove causation. | Fortune, 18 and 21 Aug 2025 — https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/ | 2026-12-05 |
| VENDOR | Analysts consider the NANDA findings biased toward the authors' own commercial solutions. | Wing VC, The State of AI in the Enterprise, 11 Jan 2026 — https://docs.wing.vc/content/the-state-of-ai-in-the-enterprise | 2026-12-05 |

## Organisational factors and data readiness

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| PRIMARY | 77% of the hardest challenges were change management, data quality and process redesign. 51 deployments, 41 organisations, 9 industries, 7 countries. | Stanford Digital Economy Lab, The Enterprise AI Playbook, April 2026 — https://digitaleconomy.stanford.edu/app/uploads/2026/03/EnterpriseAIPlaybook_PereiraGraylinBrynjolfsson.pdf | 2026-12-05 |
| PRIMARY | Only 6% of implementations had data fully ready for AI. | Same | 2026-12-05 |
| PRIMARY | Models unlocked previously inaccessible data in 88% of cases where data challenges existed. Authors caution that a success-selected sample underrepresents cases where data quality proved fatal. | Same | 2026-12-05 |
| PRIMARY | 61% of successful projects included at least one prior failure whose cost never appears in the final ROI. | Same | 2026-12-05 |
| PRIMARY | Escalation-based models delivered 71% median productivity gains against 30% for approval models. Median, not mean. | Same | 2026-12-05 |

## Cost and break-even

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| VENDOR | Break-even load is GPU rent divided by the API cost of the tokens that GPU could serve in the same hour. A 27B model on a rented consumer GPU breaks even at roughly 8-12%; on an owned card at power-only cost, roughly 1%. A large mixture-of-experts model on rented datacentre GPUs never breaks even against the cheapest zero-retention endpoint. Prices as of 8 Oct 2026. | OpenRouter — https://www.openrouter.ai/blog/insights/self-hosted-llm-vs-api/ | 2026-12-05 |
| VENDOR | On-demand rates for the same GPU differ by more than 4x across providers for several models; 72 rates across 12 providers. | Economize — https://www.economize.cloud/resources/gpu/pricing/ | 2026-12-05 |
| VENDOR | Lowest published 36-month reserved rates sit roughly 30% below the cheapest on-demand rate. | GPU Rentals — https://gpurentals.ai/reserved-gpu-pricing/ | 2026-12-05 |
| VENDOR | vLLM 1,850 tok/s, TensorRT-LLM 2,100, SGLang 1,920 at 50 concurrent requests on one H100 SXM5 with Llama 3.3 70B at FP8. Vendor benchmark on vendor hardware; not independently reproduced. | Spheron — https://www.spheron.network/blog/llm-inference-optimization-2026/ | 2026-12-05 |

## Licensing

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| PRIMARY | An Open Source AI system requires code under OSI-approved licences, parameters under OSI-approved terms, and data information sufficient to exercise the freedoms. | OSI, The Open Source AI Definition 1.0 — https://opensource.org/ai/open-source-ai-definition | 2026-12-05 |
| PRIMARY | Zero of the 60 most prominent open-weight models would meet that definition, even where the code component uses an OSI-approved licence, because weights are commonly governed by acceptable-use policies or custom terms. | OSI, ATO 2026: The State of Open Source AI — https://opensource.org/blog/ato-2026-the-state-of-open-source-ai | 2026-12-05 |

## Regulatory

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| PRIMARY | Chapter III Sections 1-3 apply from 2 December 2027 for Annex III high-risk systems and 2 August 2028 for Annex I systems. | Regulation (EU) 2026/1744 of 8 July 2026, OJ L 2026/1744 — https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng | 2026-12-05 |
| UNVERIFIED | DORA register-of-information obligations; HIPAA business-associate and zero-retention requirements; PIPL and RBI localisation rules. Found only in vendor summaries. | various | 2026-12-05 |

## Unresolved conflicts

- **B200 memory.** 180 GB per the NVIDIA datasheet; 192 GB in one price index. Lower figure used. Recorded in `data/hardware.json`.
- **Open-weight adoption denominators.** A 42% production figure and a 5% metered-consumption figure cannot be reconciled from published material. Both are carried with the conflict noted on each.

## Not measured

No GPU was available where this repository was built. No throughput, latency, cost or training figure in the book or the repository was measured by the authors. See `docs/not-verified.md`.