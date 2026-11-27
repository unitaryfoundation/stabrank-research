---
id: S3801
aliases: [S3801]
kind: lemma
title: a realised cell on its affine hull - same punctures, all of codimension at least 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2100, S3800]
assumes: []
concludes: []
related: [S2484, S2485]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round36-referee/referee-N17.md]
superseded_by:
tags: [cells, affine-hull, codimension-2, round35]
lean:
statement_sha: 1202ed98ecf00ae0
---

## Statement

Let $B=\{s_l=\tau_l\mathbf 1_{A_l}\}_{l\le M}$ be a finite family of unit-entry stabilizer states, let $\emptyset\ne T\subseteq[M]$ be realised ($\Omega_T\ne\emptyset$, in the notation of [[S2100]]), put $B_l:=A_T\cap A_l$ for $l\notin T$, and let $F_*:=\mathrm{aff}_{\mathbb F_2}(\Omega_T)$. Then $\Omega_T\subseteq F_*\subseteq A_T$, $\Omega_T=F_*\setminus\bigcup_{l\notin T}(B_l\cap F_*)$, and every $l\notin T$ with $B_l\cap F_*\ne\emptyset$ has $c^*_l:=\mathrm{codim}_{F_*}(B_l\cap F_*)\ge2$.

## Description

[[S2484]](1) with its rank clause removed. The sealed card also asserted $\mathrm{rank}_K(N_T|_{F_*})=\rho_T$, which is false when $\rho_T<|T|$ (the counterexample is in `attacks/round35-repair/referee-R03.md`); the route never proves it and no card uses it, so that clause has no successor.

Proof. $\Omega_T\subseteq A_T$ and $A_T$ is a flat, so $F_*\subseteq A_T$. A point of $F_*\subseteq A_T$ lies in $\Omega_T$ iff it lies in no $A_l$ with $l\notin T$, which is the set identity. The codimension bound is [[S3800]] with $E=\Omega_T$, $G=A_l$.

The sealed consequence for a single codimension-1 puncture of $A_T$ (then $\Omega_T$ is itself the flat $F_*$) is immediate and unused.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 4.1(1) and its proof.

## History

- 2026-10-30 created in round 35 by agent W2-B as the primary successor of S2484.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N17.md`): Correct. Three clauses follow from $T(x)=T$ on $\Omega_T$, and S3800 applies with $E=\Omega_T$, $G=A_l$, since $A_l\cap F_*=B_l\cap F_*$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
