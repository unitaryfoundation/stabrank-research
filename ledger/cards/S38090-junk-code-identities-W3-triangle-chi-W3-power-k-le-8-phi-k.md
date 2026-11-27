---
id: S38090
aliases: [S38090]
kind: theorem
title: junk-code identities - triangles psi = (U+V)/2 combine over a linear code; chi(W_3^k) <= min(2^(k-1)+1, 8 phi^k); chi(W_3^3) <= 5; chi(W_3 x Phi) <= chi(P)+chi(N)+chi((P-N)/2)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0318, S0319]
assumes: []
concludes: []
related: [S0321, S0350, S0339, S38092, S38093]
proofs: [attacks/round57-layer-three/13-beating-products.md]
referees: [attacks/round57-layer-three/17-referee-13.md]
superseded_by:
tags: [W-state, third-layer, upper-bound, product, junk, code]
lean:
statement_sha: d59ee6676eae02db
---

## Statement

Let $\psi_1,\dots,\psi_k$ be vectors on disjoint registers and $U_b,V_b$ vectors with $\psi_b=\frac12(U_b+V_b)$; put $\eta_b=\frac12(U_b-V_b)$, $X_b^{(0)}=U_b$, $X_b^{(1)}=V_b$. For every linear code $\mathcal C\le\mathbb F_2^k$,
$$\frac1{|\mathcal C|}\sum_{s\in\mathcal C}\bigotimes_{b}X_b^{(s_b)}=\sum_{w\in\mathcal C^\perp}\ \bigotimes_{b:\,w_b=0}\psi_b\otimes\bigotimes_{b:\,w_b=1}\eta_b .$$
Consequently, with $u=\mathbf 1_{O_3}$, $v=(-1)^{x_1x_2}\mathbf 1_{O_3}$, $e=|111\rangle$ on three qubits ($W_3=\frac12(u+v)$, $e=\frac12(u-v)$):
(a) $\chi(W_3^{\otimes k})\le2^{k-1}+1$ and $\chi(W_3^{\otimes k})\le8\varphi^k$ for all $k\ge0$, $\varphi=\frac{1+\sqrt5}2$; in particular $\chi(W_3\otimes W_3\otimes W_3)\le5$, by $W_3^{\otimes3}=\frac14(u\otimes u\otimes u+u\otimes v\otimes v+v\otimes u\otimes v+v\otimes v\otimes u)-e\otimes e\otimes e$;
(b) for every vector $\Phi$ and vectors $P,N$ with $\Phi=\frac12(P+N)$: $\chi(W_3\otimes\Phi)\le\chi(P)+\chi(N)+\chi(\frac12(P-N))$, and $\chi(\Phi\otimes W_{3l})\le l\,(\chi(P)+\chi(N))+\chi(\frac12(P-N)\otimes W_l)$ for $l\ge1$.

## Description

The mechanism behind every known decomposition of a W product below the product count. The three stabilizer rays $u,v,e$ of $W_3$ (the "triangle") satisfy one linear relation, and $\chi(W_3)=2$ while each ray has rank $1$; averaging the products of $u$/$v$ over a code leaves junk only at the dual codewords, where the factor is the basis state $e$. Parity code: $2^{k-1}$ products plus one junk tensor. Random codes of size $2^\kappa\approx2\varphi^k$ give $\chi_k\le|\mathcal C|+\sum_{w\in\mathcal C^\perp\setminus0}\chi_{k-|w|}\le8\varphi^k$ by induction (a random dual code of dimension $k-\kappa$ has $\mathbb E\sum_{w\ne0}\varphi^{-|w|}<2^{-\kappa}(1+\varphi^{-1})^k=2^{-\kappa}\varphi^k\le\frac12$). So across many blocks the product $2^k$ is beaten exponentially. At three blocks the gain is a constant factor at most ([[S38093]]). Part (b) with the repetition encoder $|b\rangle\mapsto|bbb\rangle$ per block shares the junk $\frac12(P-N)\otimes e_j$ of the cells $j\le l$; with $\Phi=W_3$ it is [[S0319]] at $k=1$. Layer-3 consequences (file Section 1.2(d)): $\Gamma(3,3,c)\le3\lceil c/2\rceil$, $\Gamma(3,3,3l)\le4l+\lceil l/2\rceil$, $\Gamma(3,b,c)\le\gamma(3,b)\lceil c/2\rceil$; none below $abc/8$ by a constant factor.

Proof. $X_b^{(s)}=\psi_b+(-1)^s\eta_b$; expand and use $\frac1{|\mathcal C|}\sum_{s\in\mathcal C}(-1)^{s\cdot\mathbf 1_S}=[\mathbf 1_S\in\mathcal C^\perp]$. Details in the file, Section 1.2.

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Section 1.2 (Proposition 1).

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/17-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
