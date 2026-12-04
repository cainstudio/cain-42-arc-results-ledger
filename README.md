# CAIN-42 — ARC-AGI-1 results ledger

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Every real system result on the official ARC-AGI-1 public evaluation, with its scope and its limit.

| System | Scope | Solved | Accuracy | Cost | Status |
|---|---|---:|---:|---:|---|
| DSL baseline | full 400 | 2 | 0.5% | $0 | complete |
| Compositional DSL | full 400 | 3 | 0.75% | $0 | complete |
| E280 object-centric DSL | full 400 | **10** | **2.5%** | $0 | complete |
| Sonnet 5.5 | hash subset 150 | **29** | **19.3% lower bound** | $1.61 | credit-blocked/corrected |

**Sonnet's parseable subset is 29/34 = 85.3% exact**, but the run lost 82 tasks to credit exhaustion and 26 answers to truncation, so the full-set number is unmeasured. The 19.3% lower bound counts every non-answer as wrong; the 85.3% parseable rate is biased toward completed answers. Neither is a full benchmark score.

**Do not compare 19.3% or 85.3% to the 2.5% full-set result as if they were the same measurement.** The only complete full-set numbers are 2/400, 3/400 and 10/400.

`verify_ledger.py` recomputes every entry and refuses a full-set claim for the Sonnet subset.
