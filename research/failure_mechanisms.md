# Failure mechanisms

Why in-house and enterprise AI builds do not reach sustained return. The headline rates are survey findings; this file records what has actually been measured about the mechanism.

## The measured mechanism: the demonstration bar and the production bar are different instruments

The most useful finding in this area is a controlled measurement rather than a survey.

**The Checking Problem** (arXiv:2607.28666) ran six document-heavy workflows of the kind performed daily in regulated financial services across four model families and three tool configurations, three times each, producing 5,093 scored output elements across 72 configurations. Each configuration was assessed twice:

- against a **demonstration bar**, being a single correct run on a single case;
- against a **production bar**, requiring sustained accuracy, reproducibility across repeats, verifiable attribution, and a confidence signal that carries information.

**57 of 72 configurations cleared the demonstration bar. 32 cleared the production bar. The survival rate is 56.1%, so 43.9% of configurations that pass a demonstration cannot be placed in production.**

The paper's central claim is that the demonstration bar tests one property, accuracy on a friendly input, once. Reproducibility, attribution and calibrated confidence are *structurally invisible at pilot stage*, which is why programmes pass the steering committee and then fail to ship.

Two further results matter for the operating-model chapter:

- A tool that states no confidence requires review of 100% of its output, because it gives a reviewer no basis for triage. Requiring the tool to cite sources and state a confidence reduces that to 49% while holding the residual error tolerance in 17 of 20 configurations.
- A self-verification pass costs 2.3x the latency, reaches 44%, and is the only configuration that fails to hold the error tolerance.

Accuracy was implicated in 22 of 25 failures, so it would be wrong to claim accuracy is not the dominant constraint. The defensible claim is narrower: **accuracy alone does not predict production readiness.** Three configurations failed with no accuracy problem at all, and reproducibility was the sole cause of failure more often than accuracy was.

The paper's conclusion is the organising idea for this part of the book: *the value of an AI workflow is set less by how often it is right than by how much of it a human must still check, and the second property is measurable and rarely measured.*

Caveats: this is a preprint, not peer-reviewed. The author notes that real deployed tools differ in retrieval quality, chunking, orchestration, guardrails and human-in-the-loop design, none of which is controlled. The stall rates quoted in industry commentary are survey findings and the paper does not rely on them.

## The organisational root causes

**RAND RR-A2680-1** (Ryseff, De Bruhl and Newberry, 2024) interviewed practitioners and identified five leading root causes:

1. Stakeholders misunderstand or miscommunicate what problem needs solving. Models get deployed that were optimised for the wrong metrics or do not fit the business workflow.
2. The organisation lacks the data needed to train an effective model.
3. The project focuses on the latest technology rather than on a real user problem.
4. Inadequate infrastructure to manage data and deploy models. Several interviewees reported models that could not move from test to production because the production environment was incompatible with the model's requirements.
5. The technology is applied to a problem too difficult for AI.

**84% of interviewees cited one or more of these as the primary reason for failure**, and failures driven by business leadership's decisions and expectations were far and away the most frequent. The report's summary judgement: when AI projects fail, they do so because of a misalignment in incentives rather than a technical barrier, and "overcoming an AI failure is more about humans than the machines."

RAND's own framing of the 80% figure is careful: "by some estimates, more than 80 percent of AI projects fail—twice the rate of failure for information technology projects that do not involve AI." It is an estimate, not a measurement.

**McKinsey's State of AI 2025** (fielded 25 June to 29 July 2025, 1,993 respondents across 105 nations) supplies the positive side. Thirty-nine per cent attribute some EBIT impact to AI, and most of those say less than 5% of EBIT is attributable. AI high performers, defined as respondents attributing at least 5% EBIT impact *and* reporting significant value, are about 6% of the sample.

Across 31 variables tested by relative weights analysis, **workflow redesign has one of the strongest contributions to meaningful business impact**, and high performers are nearly three times as likely as others to say they have fundamentally redesigned individual workflows. The March 2025 McKinsey survey put it more strongly: of 25 attributes tested, workflow redesign had the biggest effect on an organisation's ability to see EBIT impact from generative AI.

## The deployment-era framing

**The Deployment Wall** (arXiv:2607.29089) argues that the dominant explanation for the stall, that models are not capable enough, is mistaken, and that advantage now derives from removing organisational and architectural friction rather than from model intelligence. Its framing is useful even where its argument is not independently verified: it names the shift from a capability problem to a deployment problem.

## Production failure modes that benchmarks do not catch

**Evaluating Agentic AI in the Wild** (arXiv:2605.01604, 2 May 2026) documents seven failure modes from systems operating at roughly a billion events per day: cascading decision errors, silent tool degradation, distribution collapse, cross-surface inconsistency, explanation decoupling, latency-driven correctness erosion, and proxy goal convergence.

The measured claim: **standard metrics — ROUGE, BERTScore, accuracy and AUC, and the agentic benchmarks — fail to detect four of the seven failure modes entirely, and detect the other three only after a lag of multiple evaluation cycles.** The paper proposes a five-dimension framework evaluated continuously on production traffic rather than episodically on benchmarks.

**Everything That Breaks When You Put an LLM Agent in Production** (SciPy Proceedings, 2026) is a peer-reviewed case study from a regulated record-processing environment. Reliability depended less on prompt design than on production controls: separating local worker parallelism from hosted API concurrency, enforcing per-record wall-clock budgets, distinguishing transient from non-transient failures, preserving progress through checkpoints, and recording structured operational metadata.

Two concrete results: in the single-agent workflow, hosted API concurrency was the dominant throughput bottleneck, and tuning it improved throughput nearly 5x over the initial baseline while preserving completion yield. In the multi-agent workflow, a verifier stage and multi-source evidence gathering produced richer metadata but introduced orchestration cost and partial-completion behaviour. The authors' conclusion is that production agent deployment should be formulated as a constrained multi-objective systems problem rather than as model-quality maximisation.