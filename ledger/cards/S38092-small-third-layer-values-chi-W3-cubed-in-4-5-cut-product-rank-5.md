---
id: S38092
aliases: [S38092]
kind: theorem
title: small third-layer values - 4 <= chi(W_3^(x)3) <= 5, equal to 5 for decompositions into products across a block cut; chi(W_a x W_b x W_c) >= gamma(a,b) + 1 for c >= 3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0317, S0321, S0372, S0323, S37700, S38090, S38091]
assumes: []
concludes: []
related: [S0376, S0318, S38094, S37942]
proofs: [attacks/round57-layer-three/13-beating-products.md]
referees: [attacks/round57-layer-three/17-referee-13.md]
superseded_by:
tags: [W-state, third-layer, exact-values, lower-bound, product]
lean:
statement_sha: 512c3863578ee9af
---

## Statement

Write $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $\Gamma(a,b,c)=\chi(W_a\otimes W_b\otimes W_c)$ on three disjoint blocks $A,B,C$.
(a) $4\le\Gamma(3,3,3)\le5$.
(b) If $W_3\otimes W_3\otimes W_3=\sum_{k=1}^Kc_kt_k$ with stabilizer states $t_k$ that are all of the form $w_k\otimes z_k$ across one cut $X|(\text{other two blocks})$, $X\in\{A,B,C\}$, then $K\ge5$, and $K=5$ is attained by full products.
(c) $\Gamma(a,b,c)\ge\gamma(a,b)+1$ for all $a,b\ge1$ and $c\ge3$. In particular $5\le\Gamma(3,3,4)\le6$, $5\le\Gamma(3,4,4)\le8$, $5\le\Gamma(4,4,4)\le8$, $6\le\Gamma(3,3,5)\le8$, $6\le\Gamma(3,3,6)\le9$.

## Description

The smallest third-layer cells by hand. The product count of $W_3^{\otimes3}$ is $8$ and the split count $\gamma(3,3)+\gamma(3,3)$ is $6$; both are beaten by the parity identity of [[S38090]] ($5$ terms). Part (b) says nothing with fewer terms exists unless some term is entangled across every single-block cut; whether such a $4$-term decomposition exists is [[S38094]].

Proof. (a) Upper: [[S38090]](a). Lower: [[S0317]], or (c) with $\gamma(3,3)=3$ ([[S0321]]).
(c) The bra $\langle e_j|_C$ ($\langle1|$ on qubit $j$ of $C$, $\langle0|$ on the others) maps the target to $W_a\otimes W_b$ and stabilizer states to stabilizer states or $0$, so $\Gamma(a,b,c)\ge\gamma(a,b)$. At equality every term of an optimal decomposition survives every such bra, so its support projects onto a flat of $\mathbb F_2^C$ containing $e_1$ and $e_2$; some Hermitian Pauli with $X$-part $v$, $v_C=e_1+e_2$, fixes it, and the move of [[S37780]](a) gives $\Gamma(a,b,c)\ge1+\Gamma(a,b,c-2)\ge1+\gamma(a,b)$. Values: [[S0372]] ($\gamma(3,4)=\gamma(4,4)=4$), [[S0323]] ($\gamma(3,5)=\gamma(3,6)=5$), products, $W_5=W_3\otimes|00\rangle+|000\rangle\otimes W_2$ and [[S38090]].
(b) Take the cut $C|AB$; the projector $\frac12(I-Z^{\otimes3}_C)$ fixes the target and keeps products, so all $z_k$ lie in the span of $e_1,e_2,e_3,|111\rangle$. If $K\le4$, [[S38091]] with $\chi(W_3\otimes W_3)=3$ puts all $z_k$ in a plane $Z\ni W_3$ spanned by two non-proportional stabilizer states. Classifying two-term decompositions of $W_3$ by supports (points, lines, $O_3$; a full stabilizer state constant on $e_1,e_2,e_3$ is $u$ or $v$; two fourth roots of unity never sum to $1$) gives $Z=\operatorname{span}(u,v)$ with stabilizer rays exactly $u,v,e$, or $Z=\operatorname{span}(\pi_{\{i,j\}},e_k)$ with rays exactly $\pi_{\{i,j\}},e_k$. Grouping the terms by the ray of $z_k$ into $Y_\zeta$ with $\chi(Y_\zeta)\le n_\zeta$ and $\Phi=W_3\otimes W_3$: in the second case $Y_\pi=Y_e=\Phi$, $K\ge6$; in the first $Y_u=\frac12(\Phi-Y_e)$, $Y_v=\frac12(\Phi+Y_e)$, and subadditivity gives $K\ge\chi(Y_e)+\max(3,6-2\chi(Y_e))\ge5$ (or $6$ if $Y_e=0$). Full case analysis in the file.

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Section 1.5 (Theorem 4).

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/17-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
