---
id: S3605
aliases: [S3605]
kind: computation
title: product-stabilizer rank of T^k for 6 <= k <= 10 - W_6 in [10,12], W_7 in [12,16], W_8 in [15,22], W_9 in [18,30], W_10 in [22,36]
status: proved
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3600, S3603, S3604]
assumes: []
concludes: []
related: [S3608, S3609]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#4-the-product-stabilizer-rank-of-totimes-k-for-kle5-s3604-and-the-data-for-6le-kle10-s3605, attacks/round33-xenon/data/hword/README.md, attacks/round33-xenon/logs/verify_words.log]
referees: []
superseded_by:
tags: [computation, T-state, product-rank, exhaustive-search, round33, xenon]
statement_sha: 259e6d0147012d83
---

## Statement

$10\le W_6\le12$, $12\le W_7\le16$, $15\le W_8\le22$, $18\le W_9\le30$ and $22\le W_{10}\le36$. In particular no product decomposition of $T^{\otimes6}$ into $9$ or fewer product stabilizer states exists, and $W_k^{1/k}$ along the best known chain is $1.513,1.486,1.471,1.459,1.431$ for $k=6,\dots,10$, never below $6^{1/5}$.

## Description

Lower bounds. $W_6\ge10$ is an exhaustive structured search of the sibling repository (branch `hword-product-rank`): an 8-word solution must contain a doubled letter whose removal leaves the unique minimal 5-qubit solution, and none of the $3\times8100$ forced remainders has word rank $\le2$ (`extend_search.py`); a 9-word solution splits into a tripled-letter case (`rank3.py`), a seven-distinct-tails case (60 candidate tail sets, `results/t7_sets.json`) and a coincident-tails pencil case (`pencil.py`), each decided exactly, none feasible. The rest of the chain is the floor S3603 applied to $W_6\ge10$. The hyperplane floor alone would only give $W_6\ge8$. Upper bounds. $W_6\le W_1W_5=12$, $W_9\le W_4W_5=30$, $W_{10}\le W_5^2=36$ by submultiplicativity and S3604; the 16-word solution for $k=7$ (words $d^{\otimes3}\otimes e^{\otimes4}$ pool) and the 22-word solution for $k=8$ ($d^{\otimes4}\otimes e^{\otimes4}$ pool) were found by pool integer programs on branch `hword-gluing` and are re-verified in this repository by `scripts/verify_words.py` (word-matrix rank equals the word count, residuals of $T^{\otimes k}$, $E_k$ and $O_k$ below $10^{-13}$). Status of the lower bounds: the exhaustive searches were not re-run here; their code, logs and the README that states the case analysis are copied under `data/hword/`. The README marks a brute-force re-check of the 8-word case as pending. Whether $W_6=10$, $11$ or $12$ is open; the sibling repository excluded two of four sub-cases of a 10-word solution. Gluing of smaller solutions, lifting and symmetric MILPs never beat the products at $k\ge9$, and 12 is optimal among cyclic- or dihedral-invariant solutions at $k=6$.

## Evidence

attacks/round33-xenon/data/hword/README.md (sections "W_6" and "Lower-bound chain and the W_k table"); attacks/round33-xenon/data/hword_glue/README.md ("Headline table"); witnesses attacks/round33-xenon/data/hword/results/decompositions/W_k6.json, W_k7.json, W_k8.json, attacks/round33-xenon/data/hword_glue/results/ilp_blocks_k7_3_4_16w.json, ilp_k8_file_p2.json, ilp_k10_file_p2.json; verification log attacks/round33-xenon/logs/verify_words.log (2026-10-27, all OK).

## History

- 2026-10-27 created in round 33 (xenon) from the sibling repository's results of 2026-10-15/16; upper-bound witnesses re-verified here, lower bounds transcribed.
