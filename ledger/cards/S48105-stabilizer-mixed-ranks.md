---
id: S48105
aliases: [S48105]
kind: proposition
title: "One placement of stabilizer pairs lower bounds every mixed rank"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48104, S41567]
assumes: []
concludes: []
related: [S48102, S48092]
proofs: [attacks/auto-S46744-shared-label/MIXED.md, attacks/auto-S46744-shared-label/verify_mixed.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank]
statement_sha: 61f1d5339fcac87d
---

## Statement

Suppose a tripartite stabilizer state on $n$ qubits at $A$ and arbitrary registers at $B,C$ has $k,l,h$ pairs on $AB,AC,BC$ and $g$ GHZ factors. There exist disjoint sets $I,J$ of sizes $k,l$ such that $r_S\ge2^{h+g+|I\setminus S|+|J\cap S|}$ for all $S$, in the original qubit coordinates.

## Description

Discard local factors on the last two legs. Project the stabilizers trivial at $C$ to $A$. Bound the number of independent stabilizers supported on $BA_S$ using the projection of S48104.

## Evidence

Section 2.2 of MIXED.md. The verifier tests 6,675,184 cuts at four sites.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
