---
id: S32834
aliases: [S32834]
kind: theorem
title: reduction - S0368 (at most (1/2 - eps) b entangled terms at a = 3) implies the a = 3 case of S32831 with the same eps
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0367, S32830]
assumes: [S0368]
concludes: [S32831]
related: [S32833]
proofs: [attacks/round52-first-rungs/02-fixed-a-slope.md]
referees: [attacks/round52-first-rungs/05-referee-02.md]
superseded_by:
tags: [W-state, reduction]
lean:
statement_sha: 7c6adf0799bd4853
---

## Statement

At $a=3$, every term of Schmidt rank $4$ across $L\mid R$ of a decomposition $T\subseteq\mathcal D(3,b)$ lies in the set $T_E$ of [[S0367]]. Hence if $\varepsilon>0$, $b_0$ are such that every optimal decomposition of $\psi_{3,b}$, $b\ge b_0$, has $|T_E|\le(\frac12-\varepsilon)b$ ([[S0368]]), then the same $\varepsilon$, $b_0$ give $|T_{\max}|\le(\frac12-\varepsilon)b$, the case $a=3$ of [[S32831]].

## Description

By Lemma 2 (e) of `02-fixed-a-slope.md`, a term of $\mathcal D(3,b)$ of Schmidt rank $4$ has $L$-support $O_3$ (four points) and no $L$-local symmetry with nonzero $X$-part, which is the definition of $T_E$ restricted to full $L$-support. The converse fails: $T_E$ also contains entangled terms on two-point $L$-supports, of Schmidt rank $2$. So the missing lemma of [[S0367]] can be weakened to the maximally entangled terms, with constant $\frac{\varepsilon}{26}$ in place of $\frac{2\varepsilon}{49}$ ([[S32833]]).

## Evidence

`attacks/round52-first-rungs/02-fixed-a-slope.md` (Lemma 2, Corollary 4).

## History

- 2026-11-21 created in round 52 by line 02; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/05-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
