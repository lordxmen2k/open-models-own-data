# Manuscript

This directory will hold the book. It is empty because the book has not been written.

The repository deliberately holds both artefacts in one place:

- the manuscript, which the DOI covers;
- the evidence layer in `src/`, `data/`, `tools/` and `tests/`, which the manuscript cites.

Separate repositories for a book and its evidence would mean the claims and the code that tests them drift apart, and neither could be cited as a single object.

## What the build will need

The manuscript build should follow the same durability conventions as the evidence layer, documented in `docs/durability.md`:

- a durable layer, revised ordinarily;
- a dated layer, where every volatile claim carries an `as_of` date and a `ttl_class`;
- a generated layer, where tables and the model inventory are rendered from `data/` rather than typed.

The generated layer matters most here. The model inventory in `data/inventory.csv` and the priors in `data/priors.json` are already the source of truth for anything the book says about models, prices or outcome rates. The manuscript should cite them, not restate them.

## Open question for when the book starts

The manuscript format and build pipeline have not been chosen. The previous book in this catalogue used LaTeX with a gate script. Nothing here assumes that choice.