# What was not verified

This repository was built in a sandbox with two CPUs, 3 GB of RAM and no GPU. Nothing below was measured. Every figure in `data/` is sourced and dated; none was produced here.

## Not executed

- **No GPU workload was run.** No fine-tuning, no inference, no retrieval index build, no embedding pass. The three modules are pure logic over the data files and were tested as such.
- **No throughput or latency figure was measured.** The benchmark table in `docs/tables.md` is republished from a vendor benchmark on the vendor's own hardware, and has not been independently reproduced.
- **No cost figure was computed.** The decision module deliberately hands off to an existing total-cost-of-ownership calculator rather than computing one.
- **No model was downloaded, quantised or served.** The model inventory ships empty; see below.

## Not verified at primary source

- **DORA** register-of-information obligations, **HIPAA** business-associate and zero-retention requirements, and the **PIPL** and **RBI** localisation rules appear in the book research but were found only in vendor summaries.
- The **Federal Reserve** nonemployer AI figures and the **FreshBooks** solopreneur numbers were reached through a secondary summary rather than the primary reports.
- The **Futurum Macro Views** sample size behind the 10% sustained-ROI figure is not stated in the published summary.

## Unresolved conflicts

- **B200 memory.** The NVIDIA datasheet gives 180 GB HBM3e; one price index lists 192 GB. The lower figure is used because it comes from the vendor. Recorded in `data/hardware.json` under `_meta.known_conflicts`.
- **Open-weight adoption denominators.** A 42% production figure and a 5% metered-consumption figure use different denominators and cannot be reconciled from published material. Both are carried in `data/priors.json` with the conflict noted on each.

## The model inventory is empty

`data/inventory.csv` ships with a header and no rows. That is deliberate. Every row requires a source URL, an as-of date and a licence verdict, and no candidate row met that bar during construction. Filling it with unverified parameter counts or licences would have reproduced exactly the failure mode this repository exists to measure: a claim that reads as fact and decays silently.

The gate will accept rows as soon as they are sourced.