---
id: S3609
aliases: [S3609]
kind: computation
title: every order-5 substitution on the six-ray line has cost >= 4; the minimal costs at orders 2 and 3 are 2 and 3
status: proved
priority: archived
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3600, S3604, S3606, S3607]
assumes: []
concludes: []
related: [S3608]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#5-substitutions-s3606s3609, attacks/round33-xenon/data/hword/README.md]
referees: []
superseded_by:
tags: [computation, word-dictionary, substitution, exhaustive-search, archived-route, round33, xenon]
statement_sha: 2715f47b27692f67
---

## Statement

Every substitution of order $5$ for the six-ray line has cost at least $4$ (no cost-$3$ substitution of order $5$ exists). The minimal cost of a substitution of order $2$ is $2$ and of order $3$ is $3$; at order $4$ the minimal cost lies in $\{3,4,5\}$.

## Description

Order 5: cost 3 would force $\mathrm{wordrank}(x)+\mathrm{wordrank}(y)\ge W_5=6$ with equality, so $x=\Phi(|0\rangle)$ and $y=\Phi(|1\rangle)$ are 3-word vectors with disjoint supports whose union is a 6-word solution for $u^{\otimes5}$, which by the (external) classification of minimal solutions is the Vandermonde set $\{d^{\otimes5}\}$ up to symmetry; of the 20 ordered 3+3 splits, every one has an image $x\pm y$ or $x\pm iy$ of word rank $>3$, decided exactly (`substitution.py latin_split 5`, `results/latin_split_j5.json` empty). Orders 2 and 3: the Galois plane $x=E_j$, $y=O_j$ attains cost $j$, and cost $j-1$ is excluded by an exhaustive split argument at $j=3$ and by the MILP at $j=2$ (`results/subst_ilp_j2.json`, `results/subst_ilp_j3.json`, witness `results/decompositions/substitution_j3.json`). Order 4: the trivial map $y=0$ has cost $W_4=5$; cost 3 is excluded for the $(3,2)$-split shape, cost 3 or 4 remains open (MILP stopped with incumbent 5, dual bound 3). None of these computations was re-run in this repository; code and results are copied under `data/hword/`.

## Evidence

attacks/round33-xenon/data/hword/README.md ("Substitutions", "Order 5 is settled"); attacks/round33-xenon/data/hword/results/latin_split_j5.json, latin_split_j4.json, latin_solutions.json, subst_ilp_j2.json, subst_ilp_j3.json, decompositions/substitution_j3.json; attacks/round33-xenon/data/wiki-page-2026-10-16.md, Section 8.4.

## History

- 2026-10-27 created in round 33 (xenon) from the sibling repository's results of 2026-10-16 (not re-run here).
