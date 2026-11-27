---
id: S33062
aliases: [S33062]
kind: theorem
title: weak W-stability (ex_w(m) unbounded for one fixed w) implies chi(D^n_2) - n/2 unbounded
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33060]
assumes: [S33230]
concludes: [S32866]
related: [S32865, S32868, S32869]
proofs: [attacks/round52-first-rungs/11-w-stability-adversary.md]
referees: [attacks/round52-first-rungs/23-referee-11.md]
superseded_by:
tags: [W-state, Dicke, second-layer, reduction]
lean:
statement_sha: 64a1aa68f876d6b1
---

## Statement

If there is $w$ with $\mathrm{ex}_w(m)\to\infty$ ([[S33063]], $\mathrm{ex}_w$ as in [[S33060]]), then $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]). Quantitatively, for $n\ge8$ and $w+2\le n-1$: if $\chi(D^n_2)\le\frac n2+K$ then $\mathrm{ex}_w(n-1)\le K+1+(2^{w+1}-1)\,2^{w+2}(K+2)$.

## Description

Slice an optimal decomposition of $\delta_{n,2}$ at $x_1=1$: a decomposition of $W_{n-1}$ with excess $\le K+1$. By [[S33060]] it has $\ge(\mathrm{ex}_w(n-1)-K-1)/(2^{w+1}-1)$ terms of dimension $\le w$, each the slice of a term $s$ with $\dim U_s\le w+2$, and (D2) of `03-d2-slope.md` Theorem D allows at most $2^{w+2}(K+2)$ such $s$. This is Theorem H of line 03 ([[S32868]]) with the density hypothesis $\beta m$ replaced by mere unboundedness of the number of low terms, which the lifting lemma supplies. It is implied by [[S32869]] and by [[S32865]] with bounded $w_K$.

## Evidence

`attacks/round52-first-rungs/11-w-stability-adversary.md` Section 1.3; `attacks/round52-first-rungs/03-d2-slope.md` Sections 1.4, 1.5.

## History

- 2026-11-21 created in round 52 (wave 2) by line 11.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/23-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
