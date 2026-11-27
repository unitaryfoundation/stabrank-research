---
id: S33230
aliases: [S33230]
kind: conjecture
title: Conj weak W-stability, existential form - for some fixed w, decompositions of W_m with all support dimensions > w have excess tending to infinity
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33060]
assumes: []
concludes: []
related: [S33062, S33063, S33064, S32865, S32869, S32866]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: 7acc23d4e36ccc62
---

## Statement

There is $w\in\mathbb N$ such that $\mathrm{ex}_w(m)\to\infty$ as $m\to\infty$, with $\mathrm{ex}_w$ as in [[S33060]]: for every $K$ there is $m_K$ such that for $m\ge m_K$ no set of at most $\lceil m/2\rceil+K$ stabilizer states on $m$ qubits, all with support of dimension $>w$, has $W_m$ in its span.

## Description

This is the hypothesis that the reduction [[S33062]] actually uses: its proof works for every fixed $w$ with $n-1\ge w+2$, so this statement implies $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]). Since $\mathrm{ex}_w(m)$ is nondecreasing in $w$, $\mathrm{ex}_4\to\infty$ implies $\mathrm{ex}_w\to\infty$ for every $w\ge4$: the card [[S33063]] (the case $w=4$) is the *strongest* member of this family, and this existential form is the weakest. By [[S33064]] ($\mathrm{ex}_3(5^H)\le3$) any valid $w$ is $\ge4$, so the statement is equivalent to "$\mathrm{ex}_w\to\infty$ for all sufficiently large $w$". It is implied by [[S32869]] (via [[S33061]]) and by [[S32865]] with bounded thresholds $w_K$. Note that $\to\infty$ (not merely unbounded) is what [[S33062]] needs.

Proposed use: set `assumes: [S33230]` on [[S33062]] (S33063 implies S33230, so the present `assumes: [S33063]` is valid but weaker than what is proved), and replace "the weakest $W$-side statement found" in the Description of [[S33063]] by "the strongest instance ($w=4$, the least threshold not excluded by [[S33064]]) of [[S33230]]".

## Evidence

`attacks/round52-first-rungs/23-referee-11.md` Section 1.3 and Section 2; `attacks/round52-first-rungs/11-w-stability-adversary.md` Section 1.3.

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 23, as a fix for the hypothesis of S33062.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
