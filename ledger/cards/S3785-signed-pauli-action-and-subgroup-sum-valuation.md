---
id: S3785
aliases: [S3785]
kind: lemma
title: Signed Pauli stabilizers of a full-support phase, action on another phase, subgroup-sum valuation
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100]
assumes: []
concludes: []
related: [S2460, S3786, S2107]
proofs: [attacks/round35-repair/W2-A-note.md#sec-5, attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, code-merging, gauss-sum]
lean:
statement_sha: 32effc95c4955a0e
---

## Statement

Let $\tau_l=i^{\ell_l}(-1)^{q_l}$, $\tau_j=i^{\ell_j}(-1)^{q_j}$ be Clifford phases on $A\cong\mathbb F_2^d$ with $\ell$ linear, $q$ quadratic, $q(0)=0$, and $B_m=B_{q_m}\oplus\ell_m\otimes\ell_m$. For $y\in\mathbb F_2^d$ let $(P_{l,y}f)(x)=\tau_l(y)^{-1}(-1)^{B_l(x,y)}f(x+y)$. Then $y\mapsto P_{l,y}$ is an injective homomorphism into Hermitian Paulis on $A$, $P_{l,y}\tau_l=\tau_l$, and with $\rho=\tau_j/\tau_l$, $\beta=B_j-B_l$,
$$(P_{l,y}\tau_j)(x)=\rho(y)(-1)^{\beta(x,y)}\tau_j(x).$$
For a subspace $U$ of dimension $k$, let $r=\mathrm{rank}(\beta|_{U\times U})$, $R_U=\mathrm{rad}(\beta|_{U\times U})$, $F=\{x:(-1)^{\beta(x,y)}=\rho(y)\ \forall y\in R_U\}$, and $S_{l,U}=\sum_{y\in U}P_{l,y}$. Then $F$ is empty or an affine flat of codimension $\mathrm{rank}(\beta|_{\mathbb F_2^d\times R_U})$, and $S_{l,U}\tau_j=\varpi^{2k-r}\phi$ with $\phi=0$ if $F=\emptyset$ and otherwise $\phi$ a unit-entry stabilizer state with support $F$.

## Description

Successor of S2460 clauses 1 and 2. What was wrong with the root: $P_{l,y}$ does not preserve $V$ (R02: $\tau_1=1$, $\tau_2=(-1)^{x_1x_2}$), so "preserves $S(V)$ and $L_S(V)$", "acts diagonally" and "$\phi_{j,l}\in S(V)$" are false. The support is not a translate of a subspace of $U$; $\delta_{j,l}$ was undefined; the true valuation is exactly $2k-r$.

The formula is route 09 Lemma 1.1, read as "$\tau_j$ times a character of $x$". The stabilizer state $\phi$ lies outside $V$ in general.

Clause 4 of the root is vacuous and gets no successor: on $\ker(B_2-B_1)$ the ratio is $\pm1$. The last sentence of the root's clause 1 is true with $\epsilon_{j,l}\in\{0,1\}$.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 5.
- `attacks/round31-argon/09-single-flat-l1-code-merging.md`, Lemma 1.1, Proposition 1.2.
- `attacks/round35-repair/referee-R02.md`, S2460.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2460(1), (2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. Shift law, homomorphism, $P\tau_l=\tau_l$, action formula recomputed. $\psi_x$ splits on $R_U\oplus U'$, giving valuation exactly $2k-r$; $\phi$ is a Pauli-group projection of a stabilizer state. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
