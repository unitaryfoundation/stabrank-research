---
id: S33741
aliases: [S33741]
kind: theorem
title: batch form of the basis theorem, stated precisely - a map on R that keeps stabilizer states, kills the outside R-factors and leaves rank chi on W_b gives |T| >= s + ceil(a/2) chi; constructed peels qualify, arbitrary Pauli-projector-and-restriction maps do not
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33592, S33593]
related: [S33740, S33595, S0319, S32894]
proofs: [attacks/round52-first-rungs/37-referee-32.md, attacks/round52-first-rungs/32-two-sided-products.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, product-class, two-sided]
lean:
statement_sha: ead12ac5403e0e79
---

## Statement

Let $T$, $\Lambda$, $m$, $\Lambda'$ and $s=|T|-m(\Lambda')$ be as in [[S33593]], and let $\Phi$ be a linear map on the $b$-qubit space that sends every stabilizer state to $0$ or a multiple of a stabilizer state and satisfies $\Phi v_j=0$ for every term $j$ with $u_j\not\propto$ any element of $\Lambda'$. Then $m(\mu)\ge\chi(\Phi W_b)$ for every $\mu\in\Lambda'$ with nonzero coefficient in the expansion of $W_a$, and
$$|T|\ \ge\ s+\lceil a/2\rceil\,\chi(\Phi W_b).$$
If all $v_j$ satisfy $Z^{\otimes b}v_j=-v_j$ and $\Phi$ is a composition of $s^*$ maps each produced by [[S33592]] for the current image of some outside $v_j$ (so each lowers the width of the current image of $W_b$ by at most $2$), then $\chi(\Phi W_b)\ge\lceil b/2\rceil-s^*$ and $|T|\ge s+\lceil a/2\rceil(\lceil b/2\rceil-s^*)$.

## Description

Referee line 37 (round 52), fix F1 for [[S33593]] (last sentence of its Statement) and [[S33595]]. The proof is line 32's: the rows $r_\mu+\sum_\lambda G_{\lambda\mu}r_\lambda=\alpha_\mu W_b$, apply $\Phi$, the outside rows vanish, and $\Phi W_b$ is a combination of at most $m(\mu)$ stabilizer multiples. The precise hypothesis matters. Read as "a composition of $s^*$ maps of the shape in S33592" (a Pauli projector $\frac12(\mathbb 1-\sigma)$ with $[\sigma,Z^{\otimes b}]=0$, then one or two restrictions), the bound is false: $\frac12(\mathbb 1+Z^{\otimes b})$ kills every odd vector, and on the block decomposition of $\psi_{3,3l}$ ([[S0319]] at $k=1$, $l\ge4$ even, $|T|=\frac{5l}2$, outside terms the $\frac l2$ terms with $L$-factor $|111\rangle$) it would give $|T|\ge\frac{7l}2-2$. The width guarantee belongs to the constructed peels only.

This batch form is the only part of the basis theorem that uses the $R$-factors beyond their number ([[S33740]]); it improves on one-sided counting exactly when one peel kills several distinct outside $R$-factors.

## Evidence

`attacks/round52-first-rungs/37-referee-32.md`, Section 1 ("Batch form") and Section 2 (precision remark); `attacks/round52-first-rungs/32-two-sided-products.md`, Corollary 5 (d).

## History

- 2026-11-22 created in round 52 (wave 3) by referee line 37 as the precise form of the batch statement of S33593; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
