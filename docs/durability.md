# Durability conventions

Code decays faster than prose. A chapter ages; a pinned dependency breaks. The conventions below are the minimum needed to keep the claims in this repository honest.

## Three layers

| Layer | Content | Mechanism |
| --- | --- | --- |
| Durable | Module logic, gate logic, the reasoning in the docstrings | Ordinary revision |
| Dated | Every prior, price, spec and benchmark in `data/` | `as_of` plus a class time-to-live |
| Generated | `docs/tables.md` | Rebuilt from `data/`; never hand-edited |

## Dated claims

Every dated entry in `data/` carries four fields: the value, an `as_of` date, a `ttl_class`, and a `source_url` with a `source_title`. The class maps to a maximum age in days, defined once in `data/priors.json` under `_meta.ttl_classes_days`.

| Class | Maximum age | Rationale |
| --- | --- | --- |
| `price` | 30 days | Cloud GPU rates move weekly and spread by more than 4x across providers |
| `survey_adoption` | 90 days | Adoption panels are re-run quarterly and denominators shift |
| `model_inventory` | 90 days | Release cadence in this field is roughly monthly |
| `benchmark` | 90 days | Engine versions move fast enough to invalidate a comparison |
| `outcome_point_in_time` | 180 days | Vendor panel figures re-surveyed on a quarterly or twice-yearly cadence |
| `hardware_spec` | 365 days | Vendor datasheets change rarely |
| `outcome_structural` | 730 days | Findings about how organisations behave, from a one-off or annual study |

The class table lives in `data/ttl_classes.json` and nowhere else, so a class cannot be defined in two files and drift.

The long limit on `outcome_structural` is deliberate and is not a licence to ignore those entries. A finding such as "most successful deployments were preceded by a failure" is displaced only by a successor study, so a two-year limit is honest about its decay rate. The gate still warns at 75% of the limit and fails at the limit. Setting a short limit on a slow-moving quantity would produce false alarms, and the response to false alarms is always the same: people stop reading the gate.

## The gate

`tools/check_asof.py` fails the build when any dated claim passes its class limit, and warns at 75% of the limit. This converts "someone should check the numbers" into "the build will not ship".

## Retirement

If this repository stops being maintained, say so in `CHANGELOG.md` and in the README, with the reason. The evidence from comparable living artefacts is that they do not die loudly: in one survey of 76 living systematic reviews, none carried a retirement notice in its latest published version, and readers could not tell when a living document had been quietly abandoned.