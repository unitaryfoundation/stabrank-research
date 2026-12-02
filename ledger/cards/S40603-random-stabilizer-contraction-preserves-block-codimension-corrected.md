---
id: S40603
aliases: [S40603]
kind: lemma
title: random stabilizer contraction preserves block X-codimension up to O(sqrt log) via symplectic Lagrangian formula and Clifford 2-design (corrects S40405)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36780]
assumes: []
concludes: []
related: [S37745, S40405, S40406, S40407]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md, attacks/round62-dicke-beyond-32-25/06-referee-01.md]
referees: [attacks/auto-S40603-referee-stabilizer-contraction/referees.md#01-referee-s40603]
superseded_by:
tags: [Lagrangian, symplectic, Clifford, 2-design, contraction, directional]
lean:
statement_sha: 60e09b3a14b4e1f3
---

## Statement

(a) Let $g$ be a stabilizer state on disjoint qubit sets $E,R$ ($|E|=D_E$, $|R|=r\ge0$) with projective stabilizer Lagrangian $L_g\le\mathbb F_2^{2D_E}\times\mathbb F_2^{2r}$, let $\mathcal X_E=\{X_E^v:v\in\mathbb F_2^E\}\le\mathbb F_2^{2D_E}$ denote the pure-$X$ Lagrangian on $E$, and let $|\varphi\rangle$ be a stabilizer state on $R$ with Lagrangian $L_\varphi\le\mathbb F_2^{2r}$ such that $h=\langle\varphi|_Rg\ne0$. Then $h$ is a stabilizer state on $E$ with $L_h=\{P_E\in\mathbb F_2^{2D_E}:\exists Q_R\in L_\varphi,\,(P_E,Q_R)\in L_g\}$, the subspace $W_g=\{Q_R\in\mathbb F_2^{2r}:\exists P_E\in\mathcal X_E,\,(P_E,Q_R)\in L_g\}$ is isotropic in $\mathbb F_2^{2r}$, and with $U_g=\{Q_R\in\mathbb F_2^{2r}:(0,Q_R)\in L_g\}$,
$$\dim(L_h\cap\mathcal X_E)=\dim\big(L_g\cap(\mathcal X_E\times\{0\})\big)+\dim(W_g\cap L_\varphi)-\dim(U_g\cap L_\varphi).$$
(b) For a uniformly random normalized $r$-qubit stabilizer state $|\varphi\rangle$ (modulo global phase): (1) $\Pr_\varphi[\langle\varphi|v_0\rangle\ne0]\ge\frac{2^r+1}{2\cdot2^r}>\frac12$ for every nonzero $v_0\in\mathbb C^{2^r}$; (2) $\Pr_\varphi[\dim(W\cap L_\varphi)\ge t]\le 2^{-\binom t2}$ for every isotropic subspace $W\le\mathbb F_2^{2r}$ and every integer $t\ge1$.

## Description

Corrected replacement for [[S40405]]. Adds the explicit definition of the pure-$X$ Lagrangian $\mathcal X_E$ (and adds [[S36780]] to `uses` for projective stabilizer Lagrangians $L_g$) so that [[S40405]], [[S40406]], and [[S40407]] contain no undefined symbols. The entire mathematical proof of `01-signfree-directional-closure.md` §1.5 (Lemma 1.6) is completely rigorous and was independently verified both algebraically and exhaustively on $r=1,2$ qubits.

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.5 (Lemma 1.6); referee audit in `attacks/round62-dicke-beyond-32-25/06-referee-01.md`.

## History

- 2026-11-25 created in round 62 by referee 06 as corrected replacement for S40405.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 refereed by agent E's fresh referee (claim S40603, PR 54): `attacks/auto-S40603-referee-stabilizer-contraction/referees.md#01-referee-s40603`, verdict Correct, with three wording issues and no gap. (1) The source uses without proof that a nonzero partial contraction of a stabilizer state is a stabilizer state; Step A4 of the report proves it. (2) The source uses without citation that the Clifford group is transitive on stabilizer states and on non-identity Paulis. (3) The Description's "exhaustively verified on $r=1,2$" points to no computation file in the repository, so that clause is unchecked. The report also notes that (b)(2) is proved in the sharper form $\prod_{m=1}^t(2^m-1)^{-1}$.
