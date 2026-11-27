---
id: S3623
aliases: [S3623]
kind: theorem
title: Ambient phase web at levels 3 to mu_0 equals the layer on all of F_2^n off the residual, for every atom selection
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2240, S2342, S2343, S2940, S3622]
assumes: []
concludes: []
related: [S3262, S3263, S3000, S2941, S2942, S3260]
proofs: [attacks/round35-repair/succ-01-note.md#sec-3]
referees: [attacks/round36-referee/referee-N15.md]
superseded_by:
tags: [round35, ambient-subflat, zero-crosstalk, telescoping, exactness]
lean:
statement_sha: 9fb985d222579072
---

## Statement

In the setting of S3622, with phases normalized by S2342(1) and $\tilde c_l$ ($l\in H_{\mathrm{deep}}$) the coefficients of S2343, fix $\mu_0\ge3$ and for each active atom (non-empty $\Omega_{Q,a}^\circ$) a solution $f$ of S3622. Choose sets $\mathcal H_m$ of active $m$-atoms, $3\le m\le\mu_0$, successively in $m$, and define for every active $m$-atom $(Q,a)$ and $l\in Q$
$$g_{l,Q,a}:=f_{l,Q,a}-\tilde c_l-\sum g_{l,S,a|_S},$$
the sum over $S\subsetneq Q$ with $|S|\ge3$, $l\in S$, $(S,a|_S)\in\mathcal H_{|S|}$. Let
$$\widetilde G=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{l\in H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}+\sum_{m=3}^{\mu_0}\sum_{(Q,a)\in\mathcal H_m}\sum_{l\in Q}g_{l,Q,a}\tau_l\mathbf 1_{A_{Q,a}},$$
let $\mathrm{Res}_m$ be the union of the atoms $\Omega_{Q,a}^\circ$ of active $m$-atoms not in $\mathcal H_m$, and let $E=U_{\le T}\cup\bigcup_{m=3}^{\mu_0}\mathrm{Res}_m\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$. Then $\widetilde G(x)=\mathbf 1_{\Lambda_k}(x)$ for every $x\in\mathbb F_2^n\setminus E$. Moreover, every $g_{l,Q,a}$ lies in $\varpi^{-(e_{\mathrm{sh}}+\bar\epsilon)}R$, where $\bar\epsilon$ is the maximum of $2$ and of $\epsilon(S,a|_S)$ over $S\subseteq Q$, $|S|\ge3$, with $(S,a|_S)$ active.

## Description

Corrected successor of S3262 and S3263, and the sound half of both (the review kept "S3262(2), S3263(2)-(3)"). The telescoping is now of coefficients of the phases $\tau_l$, as in S3000(3) and S2942(2), not of a constant $D\,\mathbf 1_{A_{T,a}}$.

Why the sealed webs cannot be used. On an atom the value of the pair web is $\sum\tilde c_l\tau_l(x)+t^H_{\mathrm{sh}}(x)$, which is not constant, since an atom fixes relative parities and not quadratic signs. And a flat of dimension $>k$ through a layer point $y$ has points above $y$ of weight $>k$, where the target is $0$. A constant correction fails the hypothesis of S3621 at every such point not in $E$.

Proof. Off $U$ the deep sum at $x$ runs over $J=T_{\mathrm{deep}}(x)$, and a correction flat contains $x$ only for $Q\subseteq J$ and $a=a_0|_Q$ (S2940(3)). For $|J|\le2$ nothing changes and S2343(1) applies. For $|J|\ge3$ the atom of $x$ is selected, as $x\notin E$, and the definition of $g$ makes the total coefficient of $\tau_l(x)$ equal to $f_{l,J,a_0}$, so $\widetilde G(x)=t^H_{\mathrm{sh}}(x)+t_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)$.

The number of pieces is irrelevant to the closure: S3621 charges no high piece. No hull $F_*$ appears: selection is free.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 3, Theorem 3.2.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of S3262 and S3263.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N15.md`): Correct. At $x\notin E$ the total coefficient of $\tau_l(x)$ telescopes to $f_{l,J,a_0}$; cases $\lvert J\rvert\le2$ and $\ge3$ both checked at off-layer points; depth clause is ultrametric induction with S2343(2). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
