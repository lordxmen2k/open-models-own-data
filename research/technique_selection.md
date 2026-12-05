# Adaptation technique selection

The field's consensus is a ladder: prompt, then retrieve, then fine-tune. The evidence below says where the ladder is right and where it is not.

## Knowledge injection: what the measurements show

**Fine-Tuning vs. RAG for Multi-Hop Question Answering with Novel Knowledge** (arXiv:2601.07054) systematically compared parametric and non-parametric knowledge injection across three 7B-parameter open-source models, evaluating unsupervised fine-tuning (continual pretraining), supervised fine-tuning, and retrieval-augmented generation.

Results:

- **Unsupervised fine-tuning (continual pretraining) provides only limited gains over base models**, suggesting continual pretraining alone is insufficient for improving multi-hop reasoning accuracy.
- **RAG yields substantial and consistent improvements, more than doubling accuracy across all models**, and is particularly strong where the required knowledge lies beyond the model's pre-training cutoff.
- **Supervised fine-tuning achieves the highest overall accuracy when task-specific labelled data is available.**

The complementary finding is from Gekhman et al., "Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?" (2024): large language models "struggle to acquire new factual knowledge through fine-tuning", and once new facts are learned they "linearly increase the model's tendency to hallucinate." The authors' conclusion is that models mostly acquire factual knowledge through pre-training, whereas fine-tuning teaches them to use it more efficiently.

**The rule that follows: use retrieval for facts, use fine-tuning for behaviour, and do not expect either to substitute for the other.** A model that needs to know your prices needs a corpus. A model that needs to emit your schema needs examples.

## Distillation: when a smaller model is the right answer

**Benchmarking Distilled Language Models** (arXiv:2602.20164) compares distilled models against vanilla and proprietary counterparts on performance and compute.

Findings:

- Creating a distilled 8B model is **over 2,000 times more compute-efficient than training its vanilla counterpart**, while achieving reasoning capabilities on par with or exceeding standard models ten times its size.
- A distilled 8B can match or exceed a vanilla 70B at orders-of-magnitude lower cost.
- The distinction from fine-tuning is the point: fine-tuning "adapts an existing model to a narrow domain, but it cannot impart the broad, generalizable reasoning capabilities that distillation can transfer from a much larger and more powerful teacher." Its performance is "fundamentally capped by the capabilities of its base model."

**The rule that follows: if the goal is general capability at low inference cost, distill. If the goal is narrow task adaptation, fine-tune. They are not alternatives for the same problem.**

## Verifiable-reward training: the strongest results in the field, and the highest bar

**Scale Labs** reported enterprise results from reinforcement learning with verifiable rewards, using GRPO against task-specified rewards. These are vendor results and should be classed as such, but the magnitudes are large enough to be worth checking:

| Task | RL-tuned open model | Best out-of-the-box baseline |
| --- | --- | --- |
| Text-to-SQL execution accuracy | 46.9% | 21.9% |
| Legal reasoning accuracy | 83.6% | 79.6% |
| Hallucination rate on unanswerable questions | 21% | 49% (GPT-5) |

Across Qwen3 variants, RLVR training yielded 17 to 29 percentage points of absolute accuracy gain, outperforming GPT-5 baselines, and outperformed supervised fine-tuning baselines by roughly 10 points absolute.

The requirements are the cost: environment design, reward formulation, high-quality training data, and task-specific rubrics, evals and rewards. Two reward designs were used: SQL execution-result match for text-to-SQL, and LLM-judge equivalence for document-grounded legal reasoning.

**The rule that follows: verifiable-reward training is the strongest available lever when a task has a checkable answer, and it is unavailable when it does not.** The prerequisite is a verifier, which is the same golden-set discipline the evaluation chapter describes. That is not a coincidence: the techniques that work are the ones that make correctness checkable.

## The synthesis the book should argue

The techniques are not a menu. They form a dependency chain:

1. **Retrieval** supplies facts the model does not have and cannot be given reliably by weight updates.
2. **Fine-tuning** shapes behaviour, format and tool reliability. It is a poor fact-injection mechanism and can increase hallucination when used as one.
3. **Distillation** moves general capability into a smaller, cheaper student. It is capped by nothing except the teacher.
4. **Verifiable-reward training** optimises against a checkable outcome, and requires the verifier to exist first.

Every step up the chain requires a stronger measurement discipline than the one before it. That is the book's actual thesis, and it is why the evaluation material is not a chapter but the spine.