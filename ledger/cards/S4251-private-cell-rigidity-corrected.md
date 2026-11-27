---
id: S4251
aliases: [S4251]
kind: theorem
title: private-cell rigidity for 0/1 targets in the normal form kappa i^lambda (-1)^q
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0100]
assumes: []
concludes: []
related: [S2121, S2120, S2122, S2124, S0663, S1040, S1901, S4190]
proofs: [attacks/round30-structure/23-cell-01-rank.md, attacks/round36-referee/referee-N64.md]
referees: [attacks/round36-referee/referee-N116.md]
superseded_by:
tags: [zero-one-target, private-cell, clifford-phase, reed-muller, valuation-pinning, round36]
lean:
statement_sha: a5f373135653ebd9
---

## Statement

Let $t=\sum_{l=1}^Mb_ls_l\in V\cap\{0,1\}^{2^n}$ be a $0/1$-valued target with $b_l\in K^\times$ and $s_l=\tau_l\mathbf 1_{A_l}$, where $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}:A_l\to\mu_4$ with $\kappa_l\in\mu_4$, $\lambda_l:A_l\to\{0,1\}$ $\mathbb F_2$-affine and $q_l:A_l\to\mathbb F_2$ quadratic. Suppose piece $l$ has a non-empty private cell $C_{\{l\}}=A_l\setminus\bigcup_{m\ne l}A_m\ne\emptyset$. Then:

1. **(Constant target and unit coefficient):** $t|_{C_{\{l\}}}\equiv1$ on all of $C_{\{l\}}$, $b_l\in\mu_4=\{\pm1,\pm i\}$ (hence $v_\varpi(b_l)=0$), and $\tau_l|_{C_{\{l\}}}\equiv b_l^{-1}$. After absorbing $b_l\in\mu_4$ into $\kappa_l$, $b_l=1$ and $s_l|_{C_{\{l\}}}\equiv1$.
2. **(Phase rigidity on the private affine span):** After that absorption, $\lambda_l$ is constant on the affine hull $\mathrm{aff}_{\mathbb F_2}(C_{\{l\}})\subseteq A_l$, so $s_l|_{\mathrm{aff}(C_{\{l\}})}$ is $\{\pm1\}$-valued, and $q_l$ is constant on $C_{\{l\}}$. Replacing $(\kappa_l,q_l)$ by $((-1)^{q_l(x_0)}\kappa_l,\ q_l+q_l(x_0))$ for a point $x_0\in C_{\{l\}}$ gives $q_l|_{C_{\{l\}}}\equiv0$ and $s_l=(-1)^{q_l}$ on $\mathrm{aff}(C_{\{l\}})$.
3. **(Density threshold for full constancy on $A_l$):** If $|C_{\{l\}}|>\frac12|A_l|$, then $\mathrm{aff}(C_{\{l\}})=A_l$, so $b_ls_l$ is real-valued on all of $A_l$. If $|C_{\{l\}}|>\frac34|A_l|$, then with $q_l$ normalised as in item 2, $q_l\equiv0$ on $A_l$, so $b_ls_l=\mathbf 1_{A_l}$ is a flat indicator on all of $A_l$.

## Description

Successor of [[S2121]], which round 36 refuted (referee N64). Items 1 and 3 carry over; item 2 now uses the normal form of route 23 Section 0.

What was wrong. Sealed item 2 wrote $s_l=i^{\eta_l+2\lambda_l+2q_l}\mathbf 1_{A_l}$. With the coefficient $2$, $\lambda_l$ is only a sign, and its conclusions fail. Counterexample: $n=2$, $s_1=(-1)^{x_1+x_1x_2}\mathbf 1_{\mathbb F_2^2}=(1,1,-1,1)$, $s_2=\mathbf 1_{\{10\}}$, $t=s_1+s_2=(1,1,0,1)$, $b_1=b_2=1$. The private cell is $C=\{00,01,11\}$, with hull $\mathbb F_2^2$. With $\eta=0$, $\lambda=x_1$, $q=x_1x_2$ the sealed form holds, yet $\lambda$ is not constant on the hull and $(-1)^q=-1$ at $11\in C$. Taking $\lambda=0$ rescues this $s_1$, but the sealed form also misses complex pieces: $s_1=(1,i)$ on $\mathbb F_2$ has exponents of both parities.

What changed. $\lambda_l$ has coefficient $1$ in the exponent, $\kappa_l$ is explicit, and the conclusion $q_l|_{C_{\{l\}}}\equiv0$ is stated after normalising at a point. The form $\kappa i^\lambda(-1)^q$ is general, since $i^{\ell_1}i^{\ell_2}=i^{\ell_1\oplus\ell_2}(-1)^{\ell_1\ell_2}$. [[S2100]] leaves `uses`; [[S0001]] stays for that normal form.

Proof. For $x\in C_{\{l\}}$ only $s_l$ is non-zero, so $t(x)=b_l\tau_l(x)\ne0$; thus $t(x)=1$, which is item 1. Squaring $\tau_l=1$ on the cell gives $\kappa_l^2(-1)^{\lambda_l}=1$, so the affine form $\lambda_l$ is constant on the cell and on its hull. There $\kappa_li^{\lambda_l}$ is one constant, and evaluation at $x_0$ shows it is $\pm1$; so $q_l$ is constant on the cell, and the replacement makes the constant $1$. Item 3: a proper subflat has at most half the points of $A_l$. A non-zero element of $\mathrm{RM}(2,d)$ has weight at least $2^{d-2}$ for $d\ge2$, and for $d\le1$ the density forces $C_{\{l\}}=A_l$.

## Evidence

- `attacks/round30-structure/23-cell-01-rank.md` Theorem 1.2, in the normal form of its Section 0.
- `attacks/round36-referee/referee-N64.md`: counterexample, clauses that stand, the case $d\le1$.

## History

- 2026-10-31 created in round 36 by agent Y9 as the successor of S2121.
- 2026-10-31 Created by Y9 as the successor of S2121. attacks/round36-referee/Y9-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N116.md`): Correct. Squaring $\tau_l=1$ on the cell gives $\lambda_l$ constant on the hull, $\kappa_li^{\lambda_l}=\pm1$ there, and the normalisation is the same function. Item 3 checked for $d\le1$ too. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
