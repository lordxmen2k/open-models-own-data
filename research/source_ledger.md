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

## Failure mechanisms

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| PRIMARY | Five root causes of AI project failure; 84% of interviewees cited one or more as primary; business leadership decisions and expectations were the most frequent. Interviews August-December 2023, research completed April 2024. | RAND RR-A2680-1 — https://www.rand.org/pubs/research_reports/RRA2680-1.html | 2026-12-05 |
| PRIMARY | AI high performers are 6% of respondents, unchanged from 2025; nearly three-quarters of high performers fundamentally redesign workflows, up from 55%; 40% of large organisations scale agents, up from 27%. | McKinsey, The state of AI in 2026, 25 Aug 2026 — https://www.mckinsey.com/no/our-insights/the-state-of-ai | 2026-12-05 |
| PRIMARY | 32% decided against buying one or more software products because they could be built internally with agentic coding tools. | Same | 2026-12-05 |
| UNVERIFIED | 57 of 72 configurations cleared a demonstration bar, 32 cleared a production bar, survival 56.1%. Review burden falls from 100% to 49% when a tool cites sources and states confidence. Self-verification costs 2.3x latency and is the only configuration failing error tolerance. | The Checking Problem, arXiv:2607.28666v1, Prerit Ahuja, independent researcher, 25 Jul 2026 — https://arxiv.org/html/2607.28666 | 2026-12-05 |
| UNVERIFIED | Seven production agentic failure modes; standard metrics fail to detect four entirely and three only after a lag. | Evaluating Agentic AI in the Wild, arXiv:2605.01604 — https://arxiv.org/html/2605.01604v1 | 2026-12-05 |
| PRIMARY | Regulated record-processing case study; hosted API concurrency was the dominant throughput bottleneck and tuning it improved throughput nearly 5x. | Everything That Breaks When You Put an LLM Agent in Production, SciPy Proceedings 2026 — https://proceedings.scipy.org/articles/yxan2279 | 2026-12-05 |
| UNVERIFIED | The dominant explanation for the stall, insufficient model capability, is mistaken; advantage derives from removing organisational and architectural friction. | The Deployment Wall, arXiv:2607.29089 — https://arxiv.org/html/2607.29089v1 | 2026-12-05 |

## Evaluation

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| PRIMARY | ARES evaluates context relevance, answer faithfulness and answer relevance with a few hundred human annotations; beats RAGAS by 59.3 and 14.4 points on context and answer relevance accuracy. RAGAS is "based on a handful of heuristic hand-written prompts." | ARES, arXiv:2311.09476 — https://arxiv.org/html/2311.09476 | 2026-12-05 |
| PRIMARY | G-Eval achieved Spearman rho of about 0.51 against human scores, below the 0.8 associated with strong inter-rater reliability. Self-preference, length and position bias documented. | LLM-as-judge survey, Artificial Intelligence Review, 10.1007/s10462-026-11652-0 — https://link.springer.com/article/10.1007/s10462-026-11652-0 | 2026-12-05 |
| PRIMARY | Uncalibrated judge agreement with humans was Kendall tau 0.38 to 0.52; weekly Bradley-Terry position-bias correction raised it to 0.59 to 0.68 with reduced volatility. | Human-anchored longitudinal comparison — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12863567/ | 2026-12-05 |
| VENDOR | Golden set sizing: about 10 items to explore an issue, 100 to 1000 for CI on larger changes, tens to low hundreds for per-PR gates. Build from real traces first. | Langfuse — https://langfuse.com/resources/engineering/golden-dataset-evaluation | 2026-12-05 |

## Licensing

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| PRIMARY | AI models are unlikely to be copyrightable; if not, model licences may be treated as contracts with enforceability issues. Attribution may be unenforceable. "None of the licenses described in this article meet the OSAID." | Reuters Practical Law, Open-Weight AI Model Licensing, 1 Sep 2026 — https://www.reuters.com/practical-law-the-journal/transactional/open-weight-ai-model-licensing-2026-09-01/ | 2026-12-05 |
| PRIMARY | Open developers have few ways to monitor downstream use; use restrictions may be unenforceable; but private sector licensees will likely comply anyway because non-compliance risk is asymmetric. | Acceptable Use Policies for Foundation Models, arXiv:2409.09041 — https://arxiv.org/html/2409.09041 | 2026-12-05 |
| SECONDARY | Licence map across 20 model families with commercial-use triggers, revenue caps, attribution duties, territory exclusions and output-derivative clauses. NOT verified against licence texts. | gpuwerk, 7 Nov 2026 — https://gpuwerk.com/blog/open-weight-model-licenses/ | 2026-12-05 |

## Technique selection

| Class | Claim | Source | Checked |
| --- | --- | --- | --- |
| PRIMARY | Continual pretraining gives only limited gains over base models; RAG more than doubles accuracy and is strongest beyond the pre-training cutoff; SFT is highest when labelled task data exists. | Fine-Tuning vs. RAG for Multi-Hop QA, arXiv:2601.07054 — https://arxiv.org/html/2601.07054v1 | 2026-12-05 |
| SECONDARY | Models struggle to acquire new factual knowledge through fine-tuning, and once learned it linearly increases hallucination tendency. | Gekhman et al., 2024, via https://ertas.ai/blog/continued-pretraining-vs-fine-tuning | 2026-12-05 |
| PRIMARY | A distilled 8B is over 2,000 times more compute-efficient than training its vanilla counterpart and can match a vanilla 70B; fine-tuning cannot impart generalisable reasoning. | Benchmarking Distilled Language Models, arXiv:2602.20164 — https://arxiv.org/pdf/2602.20164 | 2026-12-05 |
| VENDOR | RLVR with GRPO: text-to-SQL 46.9% versus 21.9% baseline; legal reasoning 83.6% versus 79.6%; hallucination on unanswerable questions 21% versus 49%. 17 to 29 points absolute gain over Qwen3 variants; roughly 10 points over SFT. | Scale Labs — https://labs.scale.com/blog/scaling-enterprise-agent-performance-with-reinforcement-learning-via-verifiable-feedback-loops | 2026-12-05 |

## Unresolved conflicts

- **B200 memory.** 180 GB per the NVIDIA datasheet; 192 GB in one price index. Lower figure used. Recorded in `data/hardware.json`.
- **Open-weight adoption denominators.** A 42% production figure and a 5% metered-consumption figure cannot be reconciled from published material. Both are carried with the conflict noted on each.

## Not measured

No GPU was available where this repository was built. No throughput, latency, cost or training figure in the book or the repository was measured by the authors. See `docs/not-verified.md`.