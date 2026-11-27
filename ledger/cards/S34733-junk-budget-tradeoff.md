---
id: S34733
aliases: [S34733]
kind: theorem
title: junk budget - a decomposition of D^n_3 with total essential junk B = sum_s |supp s cap E| satisfies binom(n,3) <= (|T|/6)(log2(1 + B/|T|) + 6)^3; E-free covering terms have odd dimension at most 5
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34131]
assumes: []
concludes: []
related: [S34672, S34135, S34132, S34731, S34732, S34734]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, junk, restricted-class, counting]
lean:
statement_sha: 0eafa83c6c00996c
---

## Statement

Let $E_n=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$. (a) If $s$ is a stabilizer state whose support $A$ contains a weight-3 point, $A'=A\cap\{x:|x|\text{ odd}\}$ and $J=|A\cap E_n|$, then $\dim A'\le\log_2(1+J)+5$ and $|A\cap\{x:|x|=3\}|\le\frac16(\log_2(1+J)+6)^3$; for $J=0$, $\dim A'\le5$ and at most $26$ weight-3 points. (b) If $T$ is a finite set of stabilizer states with $\delta_{n,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ and $B=\sum_{s\in T}|\operatorname{supp}s\cap E_n|$, then
$$\binom n3\le\frac{|T|}6\Big(\log_2\big(1+\tfrac B{|T|}\big)+6\Big)^3 .$$

## Description

Class (b) of line 68, a junk budget. Proof of (a): the sharp form of [[S34131]] (referee 56) gives $\ge2^{\dim V_\tau-2}-1$ points of $E_n$ above a covered triple, with $\dim V_\tau\ge\dim A'-3$; and a flat of dimension $D$ holds at most $\beta(D)\le(D+1)^3/6$ weight-3 points. Proof of (b): sum (a) over the terms of the odd-projected decomposition and apply Jensen to the concave function $(\log_2(1+J)+6)^3$. The right side is increasing in $|T|$ and $B$, so the odd projection costs nothing.

Consequences.
- $B=0$ (E-free): $|T|\ge\binom n3/26$ by (a), improving the constant $130$ of [[S34672]].
- Polynomial budget $B\le n^a|T|$: $|T|=\Omega(n^3/(a\log n)^3)$.
- Average junk $B/|T|\le2^{(\lambda n)^{1/3}}$: $|T|\ge(\frac1\lambda-o(1))n^2$.
- Contrapositive: $|T|\le n^{3-\gamma}/7$ forces $B/|T|\ge2^{cn^{\gamma/3}}$.

Pure counting, the junk-weighted form of SC [[S34135]]: it uses no cancellation. It is void for general decompositions, which can have $B/|T|=2^{n-O(\log n)}$ ([[S34734]]).

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.1 (Lemma 1.1, Theorem 1.2).

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
