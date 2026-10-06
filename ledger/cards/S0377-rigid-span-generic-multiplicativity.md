---
id: S0377
aliases: [S0377]
kind: theorem
title: rigid 2-dim spans are generically multiplicative - chi(psi tensor psi) = 4 for all but finitely many rays psi of V
status: proved
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0120, S0123]
related: [S0374, S0376, S0134, S0380]
proofs: [attacks/round26-towers/01-tower-rank.md]
referees: []
superseded_by:
tags: [exact, tensor, multiplicativity, rigid, genericity]
statement_sha: dce165979913f005
---

## Statement

Let $V$ be a $2$-dimensional stabilizer-spanned space with exactly two stabilizer rays $g_1,g_2$ (rigid, [[S0120]]). Then $\{[\psi]\in\mathbb P(V):\chi(\psi\otimes\psi)\le3\}$ is finite; more precisely every stabilizer-spanned $U$ with $\dim U\le3$ contains $\psi\otimes\psi$ for at most two rays $[\psi]$ of $V$.

## Description

Proof: $\mathrm{Sym}^2V$ is $3$-dimensional and, since $V\otimes V$ is rigid with rays $g_i\otimes g_j$ ([[S0123]]), contains only the two stabilizer rays $g_1\otimes g_1,g_2\otimes g_2$; so $U\cap\mathrm{Sym}^2V$ is at most a projective line, which meets the Veronese conic $\{[\psi\otimes\psi]\}$ in at most two points; finitely many $U$. Counterpart of [[S0374]]: a vector in a non-rigid span always drops at $m=2$, a vector whose optimal spans are all rigid drops only at finitely many exceptional points of each span. The sieve vector $t_2$ of [[S0134]] is the fixed point of the Clifford symmetry $(-1)^{e_2}$ swapping the two rays of $V_2$, so the theorem does not decide it. Analogue for tensor powers in the spirit of route 02's genericity [[S0380]], but for the special (product) locus. Rests on [[S0123]] (proved, not refereed).

## Evidence

`attacks/round26-towers/01-tower-rank.md` Theorem 3.2.

## History

- 2026-10-05 created and proved in round 26 by agent 01.
- 2026-10-06 renumbered from S0363 to S0377 at the merge with origin/main, whose Dicke reduction cards already occupy S0350 to S0373.
