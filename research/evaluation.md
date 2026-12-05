# Evaluation on your own data

The existing shelf treats this as a chapter. The evidence says it is the discipline that decides whether anything else works. This file records what has been measured.

## The three RAG dimensions and what automated judges are worth

**ARES** (arXiv:2311.09476) evaluates retrieval-augmented generation along three dimensions:

- **context relevance** — is the retrieved information pertinent to the question?
- **answer faithfulness** — is the response properly grounded in the retrieved context?
- **answer relevance** — is the response relevant to the question?

ARES needs only a few hundred human annotations. Measured against sampled human annotations across six knowledge-intensive datasets, its Kendall's tau was 1.0, 0.96, 0.91, 1.0, 0.82 and 1.0, against 0.82, 0.82, 0.73, 0.82, 0.73 and 0.87 for RAGAS and 0.82, 0.87, 0.82, 0.82, 0.64 and 0.87 for a few-shot GPT-3.5 judge. On raw accuracy ARES scored 85.6%, 93.3%, 84.5%, 88.2%, 70.4% and 84.0%, against RAGAS at 35.9%, 68.2%, 44.4%, 80.1%, 21.4% and 75.9%.

The paper's characterisation of RAGAS is worth quoting because it applies to most prompt-based judging: it is "based on a handful of heuristic hand-written prompts."

## LLM-as-judge: the biases and what calibration buys

A 2026 survey in *Artificial Intelligence Review* (Springer, 10.1007/s10462-026-11652-0) consolidates the measured biases:

- **self-preference bias** — a GPT-4 judge may prefer GPT-4-like answers;
- **length (verbosity) bias** — evaluators favour longer responses;
- **position bias** — in pairwise prompts, models favour the first or second position; GPT-4's win rate for the first answer was significantly higher unless calibration was applied.

The calibration techniques with evidence behind them are balanced position calibration, presenting each comparison in both orders and combining the results, and anchoring scores to a reference set.

The headline agreement number is sobering. **G-Eval, using GPT-4 with chain-of-thought, achieved Spearman rho of about 0.51 against average human scores on a summarisation benchmark**, against roughly 0.3 to 0.4 for the previous best automatic metrics. The survey's judgement: that is a meaningful improvement, but 0.51 "still indicates only moderate rank agreement with human consensus, well below the rho of 0.8 or above often associated with strong inter-rater reliability in psychometrics."

A separate peer-reviewed study (PMC12863567) measured the effect of calibration directly. An uncalibrated judge's weekly agreement with blinded human raters was moderate and volatile, with Kendall's tau between about 0.38 and 0.52. After weekly Bradley-Terry position-bias correction, agreement rose to about 0.59 to 0.68 with markedly reduced volatility.

**The practical implication: an uncalibrated judge is a noisy instrument, and the fix is a recurring human-anchored calibration pass, not a better prompt.**

## Golden sets: sizing, sourcing, maintenance

The vendor documentation is consistent and specific enough to be useful, though it should be classed as vendor guidance rather than research.

- **Scope tightly.** A golden set should target one component or behaviour, tightly enough that a failure points at a cause.
- **Size to the job.** Roughly 10 items to explore a single issue; 10 complex unsolved examples to probe a capability boundary; 100 to 1,000 items covering the production distribution for CI checks on larger changes; tens to low hundreds for a per-pull-request gate so it stays fast; large and growing for guardrail penetration testing.
- **Source real traces first.** CSV imports and synthetic generation second.
- **Maintain it.** Schema validation, deduplication, item versioning.
- **Compare against a pinned baseline.** One experiment per version against the same pinned dataset version, reading deltas against a designated baseline.

The rule that matters most for the book: **grow the set from production failures rather than freezing it.** A golden set that stops growing stops representing production.

## What benchmarks cannot tell you

The gap between leaderboard performance and production performance has two distinct causes, and they need different treatments.

**Contamination** is a validity threat to the published number itself: a model trained on broad web corpora has a non-trivial probability of having memorised specific test examples, because Common Crawl and similar corpora contain repositories, forum posts and educational sites quoting benchmark questions. Detection approach: compare performance on exact benchmark phrasing against semantically equivalent paraphrases. A large gap suggests memorisation.

**Distribution mismatch** is a property of the task, not a defect: a model optimised on academic multiple-choice distributions need not generalise to noisy, domain-specific, conversational enterprise distributions. The illustration that captures it is a model scoring 72.4 on MMLU that cannot reliably extract a vendor name from a purchase order.

Neither is a failure of the leaderboard. Both mean the leaderboard answers a question the enterprise is not asking.