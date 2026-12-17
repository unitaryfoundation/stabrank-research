---
id: S48167
aliases: [S48167]
kind: proposition
title: "One restriction removes all short relations across the smaller cuts"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48166, S48109]
assumes: []
concludes: []
related: [S48162]
proofs: [attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/five_inputs.cpp, attacks/auto-S46744-shared-label/verify_five_inputs.py, attacks/auto-S46744-shared-label/audit_five_inputs.py, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 1562a1dcce2c58e3
---

## Statement

In the setting of [[S48110]], fix a site $i$. For the evaluation from the full support let $P$ be the degree list from [[S48166]], and let $L_S$ be the list for the evaluation on $Si$ to $S$. For every nonnegative integer $h$ there is a single subspace of the dual second output of codimension $\sum_{\ell\in P,\ell\le h}\ell$ such that restricting the transposed isomorphism to that subspace gives mixed rank at most $r_S-\sum_{\ell\in L_S,\ell\le h}(\ell+1)$ for every $S$ omitting $i$.

## Description

Contraction on other sites commutes with evaluation. A relation after contraction therefore lifts to a relation of at most the same degree on the full support.

## Evidence

Section 2 of FIVE-INPUTS.md proves the simultaneous bound and Section 3 applies it to four neighbors of a site.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
