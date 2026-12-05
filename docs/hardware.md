# Hardware tier

The primary reference target is rented datacentre GPUs. This document states what that tier costs, what was not measured, and where the arithmetic actually favours owning hardware instead.

## The price spread is the dominant variable

For the same GPU model, the cheapest and most expensive on-demand rates across providers differ by more than 4x for several models in this tier. The spread ratios in `docs/tables.md` are not noise; they are the largest single cost variable before any engineering decision is made.

Reserved terms reduce this. The lowest published 36-month rates for current-generation GPUs sit roughly 30% below the cheapest on-demand rate, at the cost of committing to a fixed GPU count for years.

## Where the arithmetic favours owning instead

The break-even condition is the GPU's hourly rent divided by the API cost of the tokens that GPU could serve in the same hour. Below that load the API is cheaper; above it, self-hosting is.

Published analysis at October 2026 prices puts a 27B model on one rented consumer GPU at a break-even load of roughly 8% to 12%, and the same model on an **owned** card at power-only cost at roughly 1%. A large mixture-of-experts model on rented datacentre GPUs does not break even against the cheapest zero-data-retention endpoint at any utilisation, because the rent exceeds the API cost even at full load.

The implication is uncomfortable for the enterprise framing: the economic case for self-hosting is stronger on owned consumer hardware than on rented datacentre GPUs. Anyone using this repository to justify a datacentre rental should confront that number.

## Sizing is not attempted here

Memory footprints, KV-cache headroom, tensor-parallelism splits and replica counts from peak concurrency are all inputs to a cost model. They are not computed in this repository. Configure an existing calculator with the fields the decision module emits.

## What was not measured

See `docs/not-verified.md`. No GPU was available. Every number above is sourced and dated.