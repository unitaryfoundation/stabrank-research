---
id: S35343
aliases: [S35343]
kind: theorem
title: polynomial group lemma at the boundary exponent - N(K) <= 16K(K+1)(2K+1) <= 96 K^3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S35341, S35342]
assumes: []
concludes: []
related: [S34730, S34739, S35211, S34740, S34731]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, third-layer, junk, support-rank, group-lemma]
lean:
statement_sha: 69ffad57a53bf78a
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$ and let $N(K)$ be the supremum, over all $n$, all sets of at most $K$ stabilizer states on $n$ qubits and all linear combinations $f$ of them vanishing on $E_n$, of the number of weight-$3$ points where $f\ne0$ (as in [[S34739]]). Then $N(K)\le16K(K+1)(2K+1)\le96K^3$ for all $K\ge1$.

## Description

$N(K)\le S_3(2K)\le T_3(2K)$ by the support form [[S35341]], and $T_3(K)\le4K(K+1)(K+2)$ by the projection-separation rung [[S35342]]. This replaces the super-polynomial $N(K)\le72\cdot2^KK^{3K}$ of [[S34730]] for every $K\ge2$ ($N(2)\le480$ against $2502$); S34730 stays better at $K=1$ ($26$ against $96$). It is PG$(\beta)$ at exactly the boundary $\beta=3$ of [[S34739]], so it does not answer S34739, and through [[S34740]] it gives only $\chi(D^n_3)\ge(\binom n3/96)^{1/3}$, weaker than [[S33280]]. Its content is for classes: cancelling groups of up to $n^{1/2-\epsilon}$ terms ([[S35344]]). The proof is not a degree (Reed-Muller) argument: it uses linearity once per term, through Pauli projectors.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.3 (Corollary 1.4).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
