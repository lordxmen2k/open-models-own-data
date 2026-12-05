# open-models-own-data

Evidence layer for a book on when adapting open-weight models to a business's own data works, and when it does not.

This repository is not a curriculum. The technique catalogue for fine-tuning, retrieval-augmented generation, distillation and evaluation is already covered by roughly 25 books published during 2026, by free certified courses, and by more than 160 open-source LLMOps tools. None of that is rebuilt here.

What is here instead is three modules, each of which exists to make one claim from the book executable or falsifiable:

| Module | Claim it makes testable | What it deliberately does not do |
| --- | --- | --- |
| `src/decision` | Whether to build at all, given the measured outcome distribution for in-house open-weight builds | Does not recompute total cost of ownership; hands off to an existing calculator |
| `src/readiness` | Whether a corpus is AI-ready, or whether the model will unlock it | Does not clean data; measures and routes |
| `src/operating_model` | Whether an escalation or an approval operating model fits the available review capacity | Does not choose a model |

## Hardware target

The primary reference target is rented datacentre GPUs. This repository was built in a sandbox with no GPU, so no throughput or latency figure here was measured. Every hardware number in `data/` is sourced, dated, and marked with its origin. See `docs/not-verified.md` for the full list of what was not executed.

## Layout

```
data/          priors, hardware and inventory, each entry carrying a source URL and an as_of date
src/           the three modules
tools/         durability gates: as-of expiry, table generation, editorial contract
tests/         unit tests for the modules and the gates
docs/          generated tables, hardware tier, durability conventions, unverified claims
```

## Running the gates

```sh
python3 tools/check_asof.py        # fails when any as_of date passes its class time-to-live
python3 tools/build_tables.py      # regenerates docs/tables.md from data/
python3 tools/verify.py            # editorial contract: every claim sourced, every source dated
python3 -m unittest discover -s tests -v
```

## Licence

Apache-2.0. See `LICENSE` and `NOTICE`.