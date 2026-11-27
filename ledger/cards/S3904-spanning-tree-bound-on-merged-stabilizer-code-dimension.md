---
id: S3904
aliases: [S3904]
kind: proposition
title: Spanning-tree bound on the dimension of the merged stabilizer code of a cluster
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4261]
assumes: []
concludes: []
related: [S3064, S2860]
proofs: [attacks/round35-repair/W2-G-note.md#sec-3]
referees: [attacks/round36-referee/referee-N24.md]
superseded_by:
tags: [code-merging, symplectic, stabilizer-code, successor]
lean:
statement_sha: 0332aec3eb44c69e
---

## Statement

Let $C=\{l_1,\dots,l_m\}$, $m\ge2$, be stabilizer pieces $\tau_l\mathbf 1_{A_l}$ with $A_l=x_l+W_l$, and let $G_l$, $H_l$, $\widetilde B_{\tau_l}$ be as in S2340. Put $W_C=\bigcap_lW_l$, $d_C=\dim W_C$, $G_C=\bigcap_lG_l$ and $\mathcal C(C)=\mathcal C(\bigcap_lH_l)$. Let $\mathcal T$ be a spanning tree on $C$ rooted at $l_1$, and for a non-root $v$ with parent $p(v)$ let $c(v)=\mathrm{codim}_{W_v}(W_v\cap W_{p(v)})$ and $\tilde r_v=\mathrm{rank}\big((\widetilde B_{\tau_v}-\widetilde B_{\tau_{p(v)}})|_{W_v\cap W_{p(v)}}\big)$. Then
$$n-\log_2|G_C|\le(\dim W_{l_1}-d_C)+\sum_{v\ne l_1}\big(c(v)+\tilde r_v\big),\qquad\log_2\dim\mathcal C(C)\le(m-1)+n-\log_2|G_C|.$$

## Description

Successor of S3064, stating the final display of route 39 Theorem 4.1(1). With S2860(1), $\tilde r_v\le2r_{v,p(v)}+2$, this gives the route's $\log_2\dim\mathcal C(C)\le(\dim A_{l_1}-d_C)+\sum_e(c(v,u)+2r_{uv}+3)$.

What was wrong with S3064. Its clauses 1, 2 ($\Delta q_{ab}\equiv0$, a universal form, merging) are not in the route and fail on X2, X3 of `attacks/round35-repair/referee-R14.md`. Clause 3's capacity inequality is not in the route.

What was wrong in the route. Its middle display $\log_2\dim\mathcal C(C)\le(m-1)+\dim\sum_lW_l-\dim K_C$ is false for $m\ge3$. It defines $K_C$ by agreement of the forms on $W_C$, while a common extension needs agreement on $W_1\cap W_2$, which can be larger. Example E3 of the note, $m=3$, has $\log_2\dim\mathcal C(C)=2d$ against the route's $d+2$.

What changed. The proof goes by adding one piece at a time. The loss on $(W_{\ell}\cap V_j)/(W_\ell\cap W_p)$ is paid by the drop in $\dim(V_j+W_\ell)$, so the extra term cancels and the tree sum survives. No common point of the flats is needed.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 3, including E3. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3064, clause on code dimension.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N24.md`): Correct. Induction step redone: $K^{(j+1)}=\ker\theta$, $\mathrm{rank}\,\theta\le\tilde r_\ell+\sigma$, $\sigma$ cancels. Equality with S2340(2) at $m=2$. Sign kernel has index $\le2^{m-1}$. |
- 2026-10-31 Uses $G_l$, $H_l$, $\widetilde B_{\tau_l}$ and the sign homomorphism, all in S4261; the false link is never read; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
