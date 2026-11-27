---
id: S4231
aliases: [S4231]
kind: theorem
title: single-cell layer closure, flat-cell dimension cap and linear-cut slicing, with the 2-adic cap at k >= 2 only and the polynomial cap at k = 1
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round36-referee
uses: [S0047, S2142, S3783, S4171]
assumes: []
concludes: []
related: [S2143, S1923, S1925, S2140, S2141, S2144]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-22, attacks/round36-referee/referee-N49.md]
referees: [attacks/round36-referee/referee-N114.md]
superseded_by:
tags: [Dicke, venn-cell, cell-closure, dimension-cap, slicing-barrier, reed-muller, successor, round36]
lean:
statement_sha: e3f87c2dc99213e2
---

## Statement

In the setting of [[S2142]] let $n\ge k\ge1$, all $c_l\ne0$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $\varpi=1+i$, and $v=v_\varpi$ with $v(2)=2$, extended to $\mathbb Q(\zeta_8)$. For non-empty $T\subseteq[M]$ with $A_T=\bigcap_{l\in T}A_l\ne\emptyset$ put $U_T=\bigcup_{l\notin T}(A_l\cap A_T)$, $C_T=A_T\setminus U_T$, $a_T=\lceil\log_2\max(1,|C_T\cap\Lambda_k|)\rceil$ and $e_T=-\min_{l\in T}v(c_l)$, with $\rho_T$, $r_\lambda(T)$ as in S2142 and $D_k(\dim\emptyset)=0$. Define
$$d_{\mathrm{cap}}(T)=a_T+\min\Big(2\rho_T+r_\lambda(T)+k,\ \Big\lceil\frac k2(e_T+3)\Big\rceil-1\Big)\quad(k\ge2),\qquad d_{\mathrm{cap}}(T)=a_T+2\rho_T+r_\lambda(T)+1\quad(k=1),$$
so that $d_{\mathrm{cap}}(T)\le a_T+3\rho_T+k\le a_T+3|T|+k$. Then:

1. If $\dim A_T\ge d_{\mathrm{cap}}(T)+1$, then $C_T\cap\Lambda_k\subseteq\mathrm{cl}_k(U_T)$ and $|A_T\cap\Lambda_k|\le\sum_{l\notin T}D_k(\dim(A_l\cap A_T))$.
2. If $C_T=A_T$ and $A_T\cap\Lambda_k\ne\emptyset$, then $\dim A_T\le d_{\mathrm{cap}}(T)\le3\rho_T+k+\lceil\log_2D_k(\dim A_T)\rceil$. This bounds $\dim A_T$ in terms of $(\rho_T,k)$, and at $k\ge2$ also in terms of $(e_T,k)$, independently of $n$.
3. Let $J_T=\{l\notin T:\emptyset\subsetneq A_l\cap A_T\subsetneq A_T\}$ and $m_T=|J_T|\le M-|T|$. For $x^*\in C_T\cap\Lambda_k$ choose for each $l\in J_T$ an affine hyperplane $H_l$ of $A_T$ containing $A_l\cap A_T$ and avoiding $x^*$. Then $F_{x^*}=\bigcap_{l\in J_T}(A_T\setminus H_l)$ is an affine subflat with $x^*\in F_{x^*}\subseteq C_T$. Let $r_{\mathrm{cut}}(T)\le m_T$ be its codimension in $A_T$. Then
$$\dim A_T\le d_{\mathrm{cap}}(T)+r_{\mathrm{cut}}(T)\le3\rho_T+m_T+k+a_T\le2|T|+M+k+a_N.$$

## Description

Successor of [[S2143]], which is Wrong in `attacks/round36-referee/referee-N49.md`.

What was wrong. S2143 has no range on $k$, and its 2-adic branch fails at $k=1$. Take $n=7$, $\alpha=(1-i)/2$, $\beta=(1+i)/2$, $A=e_1+\langle e_2+e_3,e_4+e_5,e_6+e_7\rangle$, $u_j=x_{2j}$. Expanding $\prod_{j\le3}(\alpha+\beta i^{u_j})$ gives eight stabilizer terms on $A$ summing to $\mathbf 1_{\{e_1\}}$, and $|e_2\rangle,\dots,|e_7\rangle$ complete $\mathbf 1_{\Lambda_1}$. For the eight terms $\dim A_T=3$, $a_T=0$, $e_T=3$, and the sealed $d_{\mathrm{cap}}=2$. Each clause then fails. The cause is the $k=1$ failure of S0052: a twisted Gauss sum on a $d'$-flat has valuation $d'$, not $2d'$, so S3783 needs $k\ge2$.

What changed. At $k\ge2$ all three clauses are unchanged. At $k=1$ the cap is the polynomial branch alone. $e_T$ is written as the $\varpi$-depth on $T$: when $C_T$ meets $\Lambda_k$ this equals the sealed $\max_l\max(0,-v_2(c_l))-v_2(\gcd_lc_l)$, because then $\min_lv(c_l)\le0$. When $C_T$ misses $\Lambda_k$ the closure claim is empty and the bound in clause 1 is S4171(1) on the sets $A_l\cap A_T$. $a_N$, $r_{\mathrm{cut}}$ and the convention at $\emptyset$ are now defined. The `uses` drop S2102 and S2141, never invoked.

Proof. Clause 1, polynomial branch, any $k\ge1$: $\deg B_T\le2\rho_T+r_\lambda(T)$ on $A_T$ (S2142) makes $\mathbf 1_{O_T}$ orthogonal to $\mathrm{RM}(k+a_T,n)$ when $\dim A_T\ge2\rho_T+r_\lambda(T)+k+1+a_T$, and $O_T\setminus U_T=C_T\cap\Lambda_k$, so S0047 applies. 2-adic branch, $k\ge2$: if $C_T$ meets the layer, S3783 with $F=A_T$, $S=C_T\cap\Lambda_k$, $E=U_T$, $a=a_T$ applies to $\sum_{l\in T}c_l\tau_l$, since $\dim A_T-a_T\ge\frac k2(e_T+3)$. Over $\mathbb Q(\zeta_8)$ the same pairing works with the extended valuation (N49). Clause 2 is the contrapositive with $U_T=\emptyset$, and $a_T\le\lceil\log_2D_k(\dim A_T)\rceil$ by S4171(1). Clause 3: $F_{x^*}$ is no intersection flat, so route step (3) is rerun directly. Both branches apply on $F_{x^*}\subseteq C_T$ with $E=\emptyset$ and $|F_{x^*}\cap\Lambda_k|\le|C_T\cap\Lambda_k|$, which gives $\dim F_{x^*}\le d_{\mathrm{cap}}(T)$.

## Evidence

- `attacks/round30-structure/24-layer-cell-pruning.md`, Theorem 2.2. Its proof cites S0052 for the 2-adic branch; read S3783, with $k\ge2$.
- `attacks/round36-referee/referee-N49.md`, the note on S2143: counterexample, the $k\ge2$ reading, clause 3 repair.

## History

- 2026-10-31 created in round 36 by agent Y7 as the successor of [[S2143]] (`attacks/round36-referee/Y7-report.md`).
- 2026-10-31 Successor of S2143: all clauses at $k\ge2$, polynomial cap only at $k=1$; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N114.md`): Correct. Both branches rechecked; $k=1$ now polynomial only. $e_T\ge0$ whenever $C_T$ meets the layer, and the case $C_T\cap\Lambda_k=\emptyset$ is S4171(1). Clause 3 rerun on $F_{x^*}$ with $E=\emptyset$. |
