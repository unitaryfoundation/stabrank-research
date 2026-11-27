---
id: S3900
aliases: [S3900]
kind: lemma
title: Coherent leader pair - third piece coefficient and exact phase identity at gap 1 and 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S3750, S3923]
assumes: []
concludes: []
related: [S3061, S3926, S2682, S3692]
proofs: [attacks/round35-repair/W2-G-note.md#sec-1, attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
referees: [attacks/round36-referee/referee-N24.md]
superseded_by:
tags: [2-adic, 3-cell, coefficient-locking, phase-locking, successor]
lean:
statement_sha: 45bb811db8bbcb0e
---

## Statement

In the setting of S3750, let $T=\{l_1,l_2,l_3\}$ with $\delta:=e_1-e_3\in\{1,2\}$, $e_3\ge e_{\mathrm{sh}}+3$, all three pieces normalized as there, and suppose $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$. If $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, then
$$\tau_{l_1}(x)+\tau_{l_2}(x)+\varpi^\delta\tau_{l_3}(x)=0,\qquad c_{l_3}-\varpi^\delta c_{l_1}\in\varpi^{-e_{\mathrm{sh}}}R.$$

## Description

Successor of S3061, stating route 39 Theorem 2.1(2). The hypothesis holds on any component of the 2-cell graph (S2342(3)), with $c_{\mathcal K}$ the root coefficient.

What was wrong with S3061. The sealed card is about amplitudes on $\Sigma^n_k$ of an optimal decomposition, exact equalities $\tilde c_3=\tilde c_4$, and contains "Wait:". The route proves congruences modulo $\varpi^{-e_{\mathrm{sh}}}R$ (R13). Route Theorem 2.1(1), the sibling law, is S3926 of W2-H, with S3923 for the values; this card does not repeat it.

What changed. The hypotheses are explicit. In the route, $\delta=2$ needs $e_1\ge e_{\mathrm{sh}}+5$, which is $e_3\ge e_{\mathrm{sh}}+3$. The route's "$r_{l_1}\equiv r_{l_2}$ mod $\varpi^2$" is off by one at $e_1=e_{\mathrm{sh}}+4$, where only mod $\varpi$ holds, and that is all $\delta=1$ needs.

Proof. $r_1-r_2\in\varpi^{e_1-3-e_{\mathrm{sh}}}R$, so S3923 gives $(\zeta,\eta)=(i,-1),(-i,i)$ at $\delta=1$ and $(1,i)$ at $\delta=2$. Substitute in S3750.

The same identity is the 3-cell step of S3692 in `attacks/round35-repair/succ-05b-note.md`, section 5(b).

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 1. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3061.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N24.md`): Correct. $r_1\equiv r_2$ mod $\varpi^\delta$ fixes $(\zeta,\eta)$ by S3923; the three phase identities and three coefficient rewrites were redone and hold. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
