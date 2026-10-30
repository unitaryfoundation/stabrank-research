# D(7,2) rank-4 exclusion: summary of the 429 batch records

Written 2026-10-27 when the batch records were removed from the repository (ledger rule 8). Cited by card S0328 (previously as a directory pointer), with `attacks/dicke-program/pipelines/NOTES.md` Section 8.11 and `H2_SOUNDNESS.md`. Every removed file is in git history at commit 337c0eb (the tip of `main` before the pruning PR). Restore with `git archive 337c0eb attacks/dicke-program/pipelines/results/D72 | tar x` and verify with `shasum -a 256 -c attacks/dicke-program/pipelines/results/D72/MANIFEST.sha256`. If history is ever rewritten, archive the directory elsewhere first.

## Result

Every batch record has `target` D(7,2), `rank` 4, dictionary size `N` 36720, matcher `hybrid`, pipeline commit `91ab076b18d21674550e4848635cf3a5dee183ec`, host `b429c21234f4` (Python 3.12.14, numpy 2.3.5), partition sha256 `6854a665bf4841ee3234ec6f596964301ec7fc50fa715b6eab8a7e243ba9115f`, degenerate-table sha256 `356b835ac3f3b9ce2a09dd1c3ca04b0b7c9c65fb79b7b52b35e7ed0238e15b97`. Recomputed from the records on 2026-10-27:

| stage | batches | items | CPU-h |
|---|---|---|---|
| A | 105 | 626,041 | 7.3 |
| B | 189 | 14,109 | 131.8 |
| C | 59 | 11,653 | 45.5 |
| H3 | 58 | 3,330 | 30.7 |
| H2 | 18 | 6 | 2.0 |
| total | 429 | 655,139 | 217.3 |

In every batch `covers = matched = n_items`, `refused = 0`, `hit_count = 0`, `undecided = []`: 655,139 items, 0 four-term decompositions, matching the table of NOTES.md Section 8.11 exactly. First batch started 2026-09-24T21:48:20+00:00, last batch ended 2026-09-26T01:08:54+00:00.

## Files

- `BATCHES.tsv`: one row per batch (index, stage, item counts, refused, hits, undecided, wall and CPU seconds, start and end, the record's embedded `sha256`, file size, file SHA-256).
- `MANIFEST.sha256`: SHA-256 of all 429 removed `batch_N.json` files (7.5 MB).
