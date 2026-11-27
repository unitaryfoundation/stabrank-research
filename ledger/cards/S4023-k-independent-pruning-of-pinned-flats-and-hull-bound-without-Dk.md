---
id: S4023
aliases: [S4023]
kind: theorem
title: k-independent dimension pruning of singleton-pinned hull flats and hull bound without D_k
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010, S4011, S4012, S4018, S4021, S4022]
assumes: []
concludes: []
related: [S3204, S3205, S2761, S2821]
proofs: [attacks/round35-repair/W2-L-note.md#s4023]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, singleton-pinned, downward-induction, layer-cell-hull, deep-cell]
lean:
statement_sha: 9c4f73c4d5513161
---

## Statement

In the setting of [[S4022]], let $T\subseteq H_{\mathrm{deep}}$ with $m=|T|\le\mu_0$, let $x_0\in\Omega_T^\circ$, and let $E\subseteq F_*(T)$ be an affine flat singleton-pinned at $x_0$ such that $\dim(E\cap A_l)\le d_{\mathrm{cut}}(m+1)$ for every $l\in H\setminus T$ with $E\cap A_l\not\subseteq U_{\le T_*}$. Then $\dim E\le d_{\mathrm{cut}}(m)$. In particular, for $E=F_*(T)^\uparrow(x_0)$,
$$d_*(T)\le d_{\mathrm{cut}}(m)+k-r_1(T).$$

## Description

Route 46 Theorem 5.1(2)(b) on the hull side, with the bound on $d_*$ replacing the route's parenthetical "$d_*(T)\le d^*_{\mathrm{cut}}(|T|)+(k-r_1+1)$ via S2824", one better and with no condition on the degree of $P_T^{\ne0}$. Then $d^*_{\mathrm{pair}}(T)\le d_*(T)$ and $s^*_{\max}(T)\le d^*_{\mathrm{pair}}(T)+1$ (S2821(1)) give the route's swap bounds.

The route's $E_{\ker}^{(0)}(x_0)$ bounds with deep exponents are not stated: the deep exponents hold only on flats inside $F_*(T)$. On $A_T^\uparrow(x_0)$ the same proof works with $\lceil b^*(m)\rceil$ in the recursion.

## Evidence

`attacks/round35-repair/W2-L-note.md`, section S4023.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3204.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. S4012 with $F=E$ gives $2^{D-b}-1>2^{D-b-1}$ since $D-b-1\ge1$; same union bound. Upward flat has codimension at most $k-r_1(T)$ and is singleton-pinned. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
