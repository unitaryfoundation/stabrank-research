---
id: S48004
aliases: [S48004]
kind: lemma
title: "A Gram eigenvalue floor for triples separated in a code of dimension at least 128"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S48002]
assumes: []
concludes: []
related: [S41673, S42742, S46820]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, norm-based, sparsification]
statement_sha: 1b656784761c69b6
---

## Statement

Let $s_1,s_2,s_3$ be unit stabilizer states on $n$ qubits with pairwise overlap moduli at most $1/4$. Let $D=n-\operatorname{rank}(\bigcap_i G(s_i))$ for their signed stabilizer groups. If $D\ge7$, their Gram matrix satisfies $(1-1/(2\sqrt 2))I\preceq G\preceq (3/2)I$.

## Description

NORM-BASED. After one Clifford sends the first state to $|0^n\rangle$, the dimension of the sum of the other two supports is $D$ when both overlaps with the first state are nonzero. The hard determinant cases then involve an intersection of dimension at most two. Use the phase estimate in the proof of [[S48002]].

## Evidence

Section 3. The sign estimates for the principal minors are checked with rational enclosures.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
