---
id: S4222
aliases: [S4222]
kind: proposition
title: the deep chain is Z^(c_0)-invariant with vanishing minus-projection, and neither it nor a decoration with its coefficients is a sub-web of a rank-attaining decomposition
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0055, S0141, S0200, S0201]
assumes: []
concludes: []
related: [S0208, S4221, S0204, S0143, S0057, S0056]
proofs: [attacks/round25-exchange/06-projections.md, attacks/round36-referee/referee-N58.md]
referees: [attacks/round36-referee/referee-N113.md]
superseded_by:
tags: [exact, 2-adic, exchange, barrier]
lean:
statement_sha: eef813d7d0fa8f00
---

## Statement

For the deep chain of [[S0055]], $L\ge1$, with pieces $P_0,P_t,Q_t$ ($1\le t\le L$) and coefficients as in $w=\mathbf 1_{H_0}=\omega_{P_0}\mathbf 1_{P_0}+\sum_{t\le L}2^{-t}(\omega_{P_t}\mathbf 1_{P_t}+\omega_{Q_t}\mathbf 1_{Q_t})$, depth $2L$: all pieces except $P_0$ lie in $\{c_0=1\}$; $\Pi_{+Z^{c_0}}$ kills the $2L$ decorating pieces and halves $P_0$ to $\mathbf 1_{H_0}$; the chain span $V_W$ is $Z^{c_0}$-invariant with $\dim\Pi_+V_W=1$ and $\dim\Pi_-V_W=2L$ while $\Pi_-w=0$. Consequently no rank-attaining decomposition contains as a sub-web the chain with these coefficients up to a common scalar, or any decoration in the sense of Prop 10.7 consequence 3 with its coefficients.

## Description

Corrected form of [[S0208]]. The projection method detects the deep chain structurally, through the invariance of its span under the hyperplane $Z$-Pauli of its base: one restriction collapses it to a single piece, and the other side exhibits $2L$ independent restricted pieces summing to zero.

What was wrong. S0208 said $Z^{c_0}$ is the unique $Z$-type Pauli killing all $2L$ decorating pieces. But $c_L$ vanishes on every piece of the chain, so $Z^{c_0}Z^{c_L}$ acts as $-1$ on all of them and $\Pi_{+Z^{c_0}Z^{c_L}}$ kills them too, as does $\Pi_{-Z^{c_L}}$. The referee's true form is uniqueness up to the factor $Z^{c_L}$, which is trivial on the chain; nothing uses it, so the clause is dropped. What changed: the uniqueness clause is gone, and "contains the chain" now carries its coefficients. With the pieces alone the exclusion is false, since $\mathbb Q(i)$-points of $V_W$ outside finitely many proper subspaces have rank $2L+1$.

Proof. The coordinates of Prop 10.7 give the cover sets and the sum on $H_0,X_s,Y_s$. Restriction is [[S0201]]. $Z^{c_0}\mathbf 1_{P_0}=2\cdot\mathbf 1_{H_0}-\mathbf 1_{P_0}\in V_W$ and $Z^{c_0}=-1$ on the decorating pieces, so $V_W$ is invariant, and $\dim\Pi_-V_W=2L$ follows from the direct sum. Exclusion needs only minimality in sub-sum form ([[S0141]]): $\chi(w_W)=1<2L+1=|W|$, and a decoration has a stabilizer multiple as its sub-sum. [[S4221]] gives a second proof ($\chi(\Pi_-w)=0\ne2L$) but is not needed.

Decorations are also charged by the coordinate-forcing bound [[S0206]], about $L^2$ per chain.

## Evidence

- `attacks/round25-exchange/06-projections.md` Props 5.1, 5.2. Prop 5.1(4) and hand-back item 9 repeat the uniqueness claim.
- `attacks/round36-referee/referee-N58.md`: section 2 and the S0208 note, which repeats the check at $T=L=1$.
- `attacks/round24-k5/10-exact.md` Prop 10.7: the chain. Consequence 3 there uses $2L$ spare directions, not $2L+1$ ($c_L$ is unused), harmlessly.

## History

- 2026-10-31 created in round 36 by agent Y6 as the corrected form of S0208 (`attacks/round36-referee/Y6-report.md`).
- 2026-10-31 Created as the corrected form of S0208: uniqueness of $Z^{c_0}$ dropped, and the exclusion carries the coefficients; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N113.md`): Correct. Cover sets, invariance, dimensions from the direct sum; exclusion is $\chi(w_W)=1<2L+1$ by S0141. Checked at $T=L=1$. Coefficients and the dropped uniqueness clause are right. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
