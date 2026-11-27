---
id: S4252
aliases: [S4252]
kind: theorem
title: pinned-piece theorem with the corrected depth chain - local independence pins piece valuation
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S0420, S2100, S2120]
assumes: []
concludes: []
related: [S2124, S1904, S2121, S2122, S2123, S2125, S2130, S4190, S4253]
proofs: [attacks/round30-structure/23-cell-01-rank.md, attacks/round36-referee/referee-N64.md]
referees: [attacks/round36-referee/referee-N116.md]
superseded_by:
tags: [valuation-pinning, local-kernel, cell-closure, glue-rank, zero-one-target, round36]
lean:
statement_sha: 36d85206af67e24f
---

## Statement

Let $B=(s_1,\dots,s_M)$ be an $M$-tuple of stabilizer pieces, $t=\sum_{l=1}^Mb_ls_l\in V\cap R^{2^n}$ any integral vector, and for each realised cell $T\in\mathcal T$ let $N_T=(\tau_l(x))_{x\in C_T,l\in T}$,
$$K_T=\bigcup_{\kappa\in\ker_K(N_T)}\mathrm{supp}(\kappa)=\big\{l\in T:s_l|_{C_T}\in\mathrm{span}_K\{s_m|_{C_T}:m\in T\setminus\{l\}\}\big\},$$
and $\epsilon_T(V,t)=\min\{e\ge0:\varpi^et|_{C_T}\in\Lambda_T\}\le\min\big(s(\rho_T),e(B^{\mathrm{cell}})\big)$, where $s(\rho_T)\le s(\min(|T|,|C_T|))\le s(\mu)$. Define $e_{\mathrm{loc}}(t)=\max_{T\in\mathcal T}\epsilon_T(V,t)\le e(B^{\mathrm{cell}})\le s(\mu)$.

1. **(Pinning on locally independent coordinates):** If a piece $l\in[M]$ belongs to $T\setminus K_T$ on at least one realised cell $T\in\mathcal T$, then its coefficient $b_l$ is uniquely determined by $t|_{C_T}$ and satisfies
   $$-v_\varpi(b_l)\le\epsilon_T(V,t)\le\min\big(s(\rho_T),e(B^{\mathrm{cell}})\big)\le s(\mu).$$
   In particular:
   - if $C_{\{l\}}\ne\emptyset$ ($T=\{l\}$), then $-v_\varpi(b_l)\le0$, i.e. $b_l\in R$;
   - if $l\in T$ on a $2$-way cell $T=\{l,l'\}$ where $s_l|_{C_T},s_{l'}|_{C_T}$ are linearly independent ($\rho_T=2$), then $-v_\varpi(b_l)\le\epsilon_T(V,t)\le s(2)=2$ ($2b_l\in R$).
2. **(Every deep piece lies in the local kernel on every cell):** Every piece $l\in[M]$ with $-v_\varpi(b_l)>e_{\mathrm{loc}}(t)$ (and in particular every piece with $-v_\varpi(b_l)>e(B^{\mathrm{cell}})$) satisfies
   $$l\in K_T\qquad\text{for EVERY realised cell }T\in\mathcal T\text{ with }l\in T.$$
   Consequently, on every cell $C_T\subseteq A_l$, $\delta_T=|T|-\rho_T\ge1$ and $|K_T|\ge2$.
3. **(Necessary condition for super-cell depth):** If $e(B,t)>e_{\mathrm{loc}}(t)$, then $\sum_{T\in\mathcal T}\delta_T\ge|\mathcal T_{\mathrm{deep}}|\ge1$, where $\mathcal T_{\mathrm{deep}}=\{T\in\mathcal T:\exists l\in T\text{ with }-v_\varpi(b_l)>e_{\mathrm{loc}}(t)\}$.

## Description

Successor of [[S2124]], which round 36 refuted (referee N64). Clauses 2, 3 and the second bullet are verbatim; the preamble's chain is restated.

What was wrong, two links of clause 1.

- $s(\rho_T)\le e(B^{\mathrm{cell}})$ is false. $n=1$, $s_1=(1,1)$, $s_2=(1,i)$, $t=(1,0)$, $b_1=\frac{1-i}2$, $b_2=\frac{1+i}2$: here $T=\{1,2\}$, $K_T=\emptyset$, $\rho_T=2$, $s(2)=2$, and $B^{\mathrm{cell}}=B$, $L_V=R^2$, $\det=i-1$, so $e(B^{\mathrm{cell}})=1$.
- "$-v_\varpi(b_l)=0$" on a private cell is false: $B=(s_1)$, $s_1=(1,1)$, $t=2s_1$ gives $-v_\varpi(b_1)=-2$. The sealed "i.e. $b_l\in R$" shows that $\le0$ was meant.

What changed. The chain now reads $\epsilon_T(V,t)\le\min(s(\rho_T),e(B^{\mathrm{cell}}))$, and the first bullet reads $\le0$. No user needed the false links: users take $-v_\varpi(b_l)\le\epsilon_T(V,t)\le s(\rho_T)$ and $e_{\mathrm{loc}}(t)\le e(B^{\mathrm{cell}})$, both of which stand.

Proof. $\epsilon_T(V,t)\le s(\rho_T)$ and $\le e(B^{\mathrm{cell}})$ are [[S2100]](i), (ii). Clause 1: choose $c_T\in\varpi^{-\epsilon_T(V,t)}R^T$ with $N_Tc_T=t|_{C_T}$; then $b|_T-c_T\in\ker_K(N_T)$, and $l\notin K_T$ gives $b_l=c_{T,l}$. Clause 2 is the contrapositive; a non-zero kernel vector has support at least $2$ since columns are unit-valued. Clause 3 (not in the route): a piece deeper than $e_{\mathrm{loc}}(t)$ lies in a realised cell, since flats are non-empty; apply clause 2. Monotonicity $s(\rho)\le s(\rho+1)$: append the column $\mathbf 1$ and the row (first row of $N'$, $-1$); subtracting the first row gives the block with entry $-2$, and $\mathrm{coker}(N')$ injects into the new cokernel, so the last invariant factor does not drop.

## Evidence

- `attacks/round30-structure/23-cell-01-rank.md` Theorem 2.1. Its item 1 carries the same false link.
- `attacks/round36-referee/referee-N64.md`: both counterexamples, the checks of the other links, clause 3.

## History

- 2026-10-31 created in round 36 by agent Y9 as the successor of S2124.
- 2026-10-31 Created by Y9 as the successor of S2124. attacks/round36-referee/Y9-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N116.md`): Correct. $\epsilon_T(V,t)\le\epsilon_T(V)\le e(B^{\rm cell})$ and $\le\epsilon_T\le s(\rho_T)$ by S2100; monotonicity of $s$ by the $-2$ bordering; pinning, contrapositive and clause 3 all rechecked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
