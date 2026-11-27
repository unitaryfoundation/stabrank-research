---
id: S4563
aliases: [S4563]
kind: theorem
title: Iterated robust gluing - on a gluing tree with N leaves the defect threshold 1/(4 N^2 L0) does not depend on depth and L <= (2N-1) L0
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4562]
assumes: []
concludes: []
related: [S4451, S4452, S4457, S4465, S4394]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U05.md]
superseded_by:
tags: [gluing, iteration, conditioning, round40]
lean:
statement_sha: 0f697b9b4139378d
---

## Statement

Let $(\phi_j)_{j\in I}$ be unit vectors with Gram matrix $G$. A gluing tree is a rooted binary tree with a subset $I_\nu\subseteq I$ at each node, $I_{\mathrm{root}}=I$, $I_\nu=I_{\nu_1}\cup I_{\nu_2}$ at each internal node with children $\nu_1,\nu_2$. Let $E_\nu$ be the conditional correlation of S4562 for the pair $(I_{\nu_1},I_{\nu_2})$, and $\epsilon=\max_\nu\|E_\nu\|_{\mathrm{op}}$. If the tree has $N$ leaves, $\lambda_{\min}(G|_{I_\nu})^{-1}\le L_0$ at each leaf, and $\epsilon\le(4N^2L_0)^{-1}$, then $\lambda_{\min}(G)^{-1}\le(2N-1)L_0$. If $\epsilon=0$ and the $\phi_j$ are functions, then $K_{\mathrm{span}(\phi_j)}=\sum_{\nu\text{ leaf}}K_{V_\nu}-\sum_{\nu\text{ internal}}K_{V_{I_{\nu_1}\cap I_{\nu_2}}}$ pointwise, $V_\nu=\mathrm{span}(\phi_j)_{j\in I_\nu}$.

## Description

This is the form that iterates. In S4394, S4465, S4452 each step multiplies a bound, and a restriction is not controlled by the family. Here $L$ is carried up the tree and steps add, so one rank tail of order $\log_2(N^2L_0)$ pays for all levels at once. On trees, with edges as leaves, the exact case recovers $3s-2$ of S4451(3). Proof: induct on leaves below $\nu$, claiming $(2n_\nu-1)L_0$; at a node $\theta\le(2n-2)/(4N^2)$ gives $(2n-1)\theta\le1$, hence $(2n-2)/(1-\theta)\le2n-1$. The limit is the hypothesis: the tower has nonzero conditional correlation for every pair of parts.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 3, Theorem 3.4.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U05.md`): Correct. Induction rechecked: $(2n-1)\theta\le(2N-1)(2N-2)/(4N^2)<1$ gives $(2n-2)/(1-\theta)\le2n-1$. Telescoping the exact case uses $N-1$ internal nodes. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
