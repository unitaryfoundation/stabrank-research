---
id: S3622
aliases: [S3622]
kind: lemma
title: Local coefficient replacement on a full phase atom - depth e_sh+2 except on Hadamard 4-atoms, e_sh+4 there
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2240, S2940]
assumes: []
concludes: []
related: [S3261, S2941, S2464, S3000, S0420]
proofs: [attacks/round35-repair/succ-01-note.md#sec-3]
referees: [attacks/round36-referee/referee-N15.md]
superseded_by:
tags: [round35, smith-form, phase-atom, 4-cell, hadamard]
lean:
statement_sha: 8e4d7a41aadd404c
---

## Statement

In the setting of S2240 at cutoff $T\ge k$ and shallow cutoff $e_{\mathrm{sh}}\ge0$, with $R=\mathbb Z_{(2)}[i]$, let $m\ge3$, $Q\in\binom{H_{\mathrm{deep}}}m$, $a\in W_Q$, let $A_{Q,a}$ be the relative-phase subflat of S2940, and let $\Omega_{Q,a}^\circ=\{x\in A_{Q,a}\setminus U_{\le T}:T_{\mathrm{deep}}(x)=Q\}$, a subset of $\mathbb F_2^n$, be non-empty, where $T_{\mathrm{deep}}(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$. Fix $l_1\in Q$. There are constants $\eta_l\in\mu_4$ with $\tau_l/(\eta_l\tau_{l_1})\in\{\pm1\}$ on $A_{Q,a}$; let $N$ be the $\pm1$ matrix of these signs with rows $x\in\Omega_{Q,a}^\circ$, columns $l\in Q$, and let $\epsilon(Q,a)$ be the $\varpi$-valuation of its last non-zero invariant factor over $R$. Then there are $f_{l,Q,a}\in\varpi^{-(e_{\mathrm{sh}}+\epsilon(Q,a))}R$ with $\sum_{l\in Q}f_{l,Q,a}\tau_l(x)=t_{\mathrm{deep}}(x)$ for all $x\in\Omega_{Q,a}^\circ$. Moreover $\epsilon(Q,a)\le2$ if $m=3$. If $m=4$, then $\epsilon(Q,a)\le2$ unless $N$ has exactly four distinct rows up to sign and they form a Hadamard matrix (a Hadamard atom), in which case $\epsilon(Q,a)=4$.

## Description

Replaces the depth clause S3261(2), which cited S2944(1), a puncture law, and counted "92 of 93" subsets of a projective plane. The dichotomy is a property of the fibre, as in S2941(1) and S2464(2), and it is proved here directly for four columns. The system is solvable because the original $c_l$ solve it, and the right side lies in $\varpi^{-e_{\mathrm{sh}}}R$ by S2240(1); Smith form then bounds the denominators.

The set $\Omega_{Q,a}^\circ$ is the whole atom in $\mathbb F_2^n$. This is what makes the web of S3623 exact at off-layer points. With the in-layer set of S2801's card it would not be (R11).

The route's depth $e_{\mathrm{sh}}+3$ on $H_4$ cells is unproved and linear algebra on the atom cannot give it: on a Hadamard atom $f$ is unique, and $f=\frac14(1,1,1,1)$ solves an integral system at depth $4$.

Proof of the bounds: normalize so the first row and column are $+1$; subtracting the first row gives $N\sim1\oplus2B$ with $B$ a $0/1$ matrix whose rows are the other row patterns. Its $2\times2$ minors are $0,\pm1$. The only $3\times3$ $0/1$ matrix of determinant $\pm2$ has rows $011,101,110$, and a further non-zero row gives a minor $\pm1$.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 3, Lemma 3.1.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of the depth clause S3261(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N15.md`): Correct. $N\sim1\oplus2B$ and Smith over $R$ give the depth; the $3\times3$ determinant $\pm2$ case is unique by Hadamard uniqueness, and any extra row gives a minor $\pm1$. $\epsilon\in\{0,2,4\}$ exactly as sealed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
