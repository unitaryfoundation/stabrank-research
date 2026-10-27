# Pod run of the gamma(3,b) chain, 2026-10-01 to 2026-10-03: summary of the removed raw data

Written 2026-10-27 when the raw item records were removed from the repository (ledger rule 8). Cited by cards S0323, S0324, S0325 (previously as a directory pointer). Every removed file is in git history at commit 337c0eb (the tip of `main` before the pruning PR). Restore with `git archive 337c0eb attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02 | tar x` and verify with `shasum -a 256 -c attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/MANIFEST.sha256`. If history is ever rewritten, archive the directory elsewhere first.

## What this run certifies (verbatim from the logs kept here)

- `results/aggregate_gg_2_3.log`: gg_2_3: 1984 items in 376 orbits under 12 block permutations; representative classes {'3': 353, '2': 23}; 0 refused []; 277702 four-term records, 11208 distinct optimal decompositions of gg_2_3 after the group; 178.36 CPU-h
- content digest over 376 item records: 29930ae532d7b8160dd10e935c97a8b9a93f416938fb2fbd64e18eb40242ca59
- Seeded re-checks: recheck item 406 (seed 20260930): content hash ab83beb90410c712 matches; recheck item 447 (seed 20260930): content hash c2d4c5c7f7662759 matches; recheck item 774 (seed 20260930): content hash 66807b49f8372f2c matches.
- `results/lift_gg_2_4.log`: CERTIFIED chi(gg_2_4) >= 5 (base digest 29930ae532d7b816, lift sha256 243d515e01784570) (lift patterns checked: 3103751650248; gg_2_4: 3103751650248 lift patterns, 0 four-term decompositions, 1246.9s).
- `results/lift_gg_2_5.log`: CERTIFIED chi(gg_2_5) >= 5 (base list empty, lift sha256 2ef28b2d175472f0).

So the item-method enumeration at rank 4 on $g_2\otimes g_3$ has 1984 items in 376 orbit representatives, no refused items, and yields 11,208 distinct optimal decompositions (483 orbits), identical as a set to the one-up list `attacks/dicke-program/proofs/structured_rank/results/oneup_gg_2_3.json`; the lifts certify $\chi(g_2\otimes g_4)\ge5$ and $\chi(g_2\otimes g_5)\ge5$, i.e. $\gamma(3,5)=\gamma(3,6)=5$. The quoted 16-hex digests are prefixes of the full digests above and of the `digest` fields of the lift records `results/lift_gg_2_4.json`, `results/lift_gg_2_5.json` (kept).

## Metadata of the complete list `results/decompositions_gg_2_3.json` (removed, 10.9 MB)

{"target": "gg_2_3", "items": 1984, "representatives": 376, "digest": "29930ae532d7b8160dd10e935c97a8b9a93f416938fb2fbd64e18eb40242ca59", "complete": true}

## Kept in this directory (26 files)

`README.md` (the pod record), `g3b_chain.log`, `g3b_rest.log`, `g3b_finish.log`, every `results/*.log`, `results/reps_gg_2_3.txt`, `results/exact_rank3_gg_2_3.json`, `results/lift_gg_2_4.json`, `results/lift_gg_2_5.json`, and `results/controls/` (planted and degenerate-path controls).

## Removed (781 files, 270.6 MB)

- `results/gg_2_3/item_K.json` for the 376 representatives, with their logs (`item_K.log`, `*.killed*.log` for attempts killed by the memory limit and re-run): per-item class, status, decomposition count, seconds and embedded `content_sha256` are tabulated in `ITEMS.tsv`; the aggregate's content digest is computed over these 376 records.
- `results/decompositions_gg_2_3.json` (the complete list; regenerable by `aggregate gg_2_3` from the item records) and the four `results/precheck_gg_2_3_*.json` shards (the per-item class precheck; its log is kept).
- SHA-256 of every removed file: `MANIFEST.sha256` (shasum format, paths relative to this directory).
