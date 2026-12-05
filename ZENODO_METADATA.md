# Zenodo deposit metadata

**Status: provisional. The DOI is reserved but the record does not exist, and the manuscript has not been written. Do not deposit until the book exists.**

Reserved DOI: `10.5281/zenodo.24864701`

Verified 2026-12-05: `https://zenodo.org/api/records/24864701` returns `404 The persistent identifier is not registered.`

## Deposit scope

One record, one repository. The record covers the book, and the book cites the evidence layer that lives in the same repository. Upload both the manuscript and the repository source archive to the same record rather than splitting them across records.

## Title

The Demonstration Trap: What Must Be True Before an Open-Weight Model Runs on Your Own Data

## Description

**Most enterprises that build their own AI on open-weight models do not get a return, and the published evidence says so. This book is about deciding whether to build at all, and how to tell the difference between a corpus that is ready and one that a model will unlock.**

Enterprise adoption of open-weight models is real and growing, and so is the shelf of books explaining how to fine-tune them, retrieve over them and serve them. What is missing is the prior question: whether the work should be done at all, and what the measured outcome distribution says about the answer.

The book covers four things the existing literature does not. First, the outcome evidence, treated as the subject rather than as a caveat. Second, the finding that in most studied cases of messy enterprise data the models were part of the solution rather than the consumer of clean data, which inverts the standard instruction to clean your data first. Third, the operating-model choice between escalation and approval, and the review capacity each requires. Fourth, the distinction between open source and open weight, which the field's own surveys observe and most writing gets wrong.

The accompanying repository contains an executable evidence layer: a decision instrument built on published outcome priors, a corpus-readiness triage, and an operating-model calculator, each with dated and sourced inputs and automated checks that fail when a claim goes stale. No hardware figure in the repository was measured by the authors; every one is sourced and dated, and the limits are stated.

## Keywords

Generic: artificial intelligence; machine learning; enterprise AI; open source; data privacy; AI governance; decision making; risk management; natural language processing; technology strategy.

Specific: open-weight models; retrieval-augmented generation; fine-tuning; model distillation; data readiness; AI evaluation; total cost of ownership; AI sovereignty; model licensing; small language models.

## Subject headings

Computer science; Artificial intelligence; Management of computing and information systems; Business and management; Data protection.

## Licence

Apache-2.0 for both the manuscript and the code.

## Related identifiers

Repository: `https://github.com/lordxmen2k/open-models-own-data`

## Before depositing

1. Confirm the manuscript exists and the build passes its gates.
2. Confirm `tools/check_asof.py` passes on the deposit date, so no dated claim has expired.
3. Regenerate `docs/tables.md` so the generated tables match the data files.
4. Upload the manuscript and a source archive of the repository to one record.