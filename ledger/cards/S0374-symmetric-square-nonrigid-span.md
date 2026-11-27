---
id: S0374
aliases: [S0374]
kind: lemma
title: symmetric square - a vector in a non-rigid 2-dim stabilizer span has chi(psi tensor psi) at most 3
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0122]
related: [S0006, S0105, S0120, S0154, S0375, S0377]
proofs: [attacks/round26-towers/01-tower-rank.md]
referees: [attacks/round29-depth/25-referee-wave.md, attacks/round36-referee/referee-N57.md]
superseded_by:
tags: [exact, tensor, multiplicativity, rigid]
statement_sha: 6a96990a7d65168c
---

## Statement

Let $W$ be a $2$-dimensional space containing three pairwise non-proportional stabilizer states $g_1,g_2,g_3$, normalised so that $g_1=g_2+g_3$, and let $\psi=v_1g_2+v_2g_3\in W$. Then
$$\psi\otimes\psi=v_1v_2\,g_1\otimes g_1+(v_1^2-v_1v_2)\,g_2\otimes g_2+(v_2^2-v_1v_2)\,g_3\otimes g_3,$$
so $\chi(\psi^{\otimes2})\le3$ and $\chi(\psi^{\otimes m})\le3^{\lfloor m/2\rfloor}2^{m-2\lfloor m/2\rfloor}$ for every $m\ge1$. By [[S0122]] this applies to every $\psi$ lying in some non-rigid span of two stabilizer states (one with $3$ or $6$ rays).

## Description

The $M=2$ shadow of the QPG mechanism for $T$ ([[S0006]]: $T$ lies in a $6$-ray span), needing only three rays: $\mathrm{Sym}^2W$ is $3$-dimensional and spanned by $g\otimes g$ for any three non-proportional $g\in W$. Proof: compare the $2\times2$ coefficient matrices in the basis $g_2,g_3$. Applied to the rigid-tower generator $t_1$ of [[S0105]] (which lies in the rigid span $V_1$ but also in a $3$-ray span) it refutes [[S0154]] ([[S0375]]). Its converse for product pieces is [[S0376]]; for vectors whose optimal spans are all rigid the drop is non-generic ([[S0377]]).

## Evidence

`attacks/round26-towers/01-tower-rank.md` Lemma 2.1, Theorem 2.2, Corollary 2.3.

## History

- 2026-10-05 created and proved in round 26 by agent 01.
- 2026-10-06 renumbered from S0360 to S0374 at the merge with origin/main, whose Dicke reduction cards already occupy S0350 to S0373.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 2): normalisation $g_1=g_2+g_3$ by rescaling, coefficient-matrix identity and the $m$-fold bound re-derived; numerically the identity holds in all 91 non-rigid spans among 400 random pairs of 3-qubit rays (`scripts/r29_25_rigid.py 400 7`, ray counts `{2: 309, 3: 80, 6: 11}`). Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N57.md`): Correct. Identity checked as $2\times2$ coefficient matrices; the $m$-fold bound is pairing plus $\chi(\psi)\le2$; S0122 supplies the third ray of a non-rigid span. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
