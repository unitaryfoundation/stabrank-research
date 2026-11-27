---
id: S0377
aliases: [S0377]
kind: theorem
title: rigid 2-dim spans are generically multiplicative - chi(psi tensor psi) = 4 for all but finitely many rays psi of V
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0120, S0123]
related: [S0374, S0376, S0134, S0380]
proofs: [attacks/round26-towers/01-tower-rank.md]
referees: [attacks/round29-depth/25-referee-wave.md]
superseded_by:
tags: [exact, tensor, multiplicativity, rigid, genericity]
statement_sha: dce165979913f005
---

## Statement

Let $V$ be a $2$-dimensional stabilizer-spanned space with exactly two stabilizer rays $g_1,g_2$ (rigid, [[S0120]]). Then $\{[\psi]\in\mathbb P(V):\chi(\psi\otimes\psi)\le3\}$ is finite; more precisely every stabilizer-spanned $U$ with $\dim U\le3$ contains $\psi\otimes\psi$ for at most two rays $[\psi]$ of $V$.

## Description

Proof: $\mathrm{Sym}^2V$ is $3$-dimensional and, since $V\otimes V$ is rigid with rays $g_i\otimes g_j$ ([[S0123]]), contains only the two stabilizer rays $g_1\otimes g_1,g_2\otimes g_2$; so $U\cap\mathrm{Sym}^2V$ is at most a projective line, which meets the Veronese conic $\{[\psi\otimes\psi]\}$ in at most two points; finitely many $U$. Counterpart of [[S0374]]: a vector in a non-rigid span always drops at $m=2$, a vector whose optimal spans are all rigid drops only at finitely many exceptional points of each span. The sieve vector $t_2$ of [[S0134]] is the fixed point of the Clifford symmetry $(-1)^{e_2}$ swapping the two rays of $V_2$, so the theorem does not decide it. Analogue for tensor powers in the spirit of route 02's genericity [[S0380]], but for the special (product) locus. Rests on [[S0123]] (refereed 2026-10-07 by round 28 route 04). The two rays $g_1,g_2$ themselves are exceptional points ($\chi(g\otimes g)=1$); a non-stabilizer example is $t_1\in V_1$ ([[S0375]]: $V_1$ is rigid, but $t_1$ also lies in a $3$-ray span).

## Evidence

`attacks/round26-towers/01-tower-rank.md` Theorem 3.2.

## History

- 2026-10-05 created and proved in round 26 by agent 01.
- 2026-10-06 renumbered from S0363 to S0377 at the merge with origin/main, whose Dicke reduction cards already occupy S0350 to S0373.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 2): $\Sigma(\mathrm{Sym}^2V)=\{g_1\otimes g_1,g_2\otimes g_2\}$ from S0123, the line-meets-conic count and finiteness re-derived; Description updated (S0123 is now refereed; exceptional points named). Numerics: $|\Sigma(V\otimes V)|=4$ for 25 random rigid 3-qubit spans (`scripts/r29_25_rigid.py 400 7`); for random $\psi$ in the rigid $V_1$ on 2 qubits, $\psi\otimes\psi$ has no decomposition into $\le3$ rays (`scripts/r29_25_gen.py 11`, log `attacks/round29-depth/logs/r29_25_gen.log`). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
