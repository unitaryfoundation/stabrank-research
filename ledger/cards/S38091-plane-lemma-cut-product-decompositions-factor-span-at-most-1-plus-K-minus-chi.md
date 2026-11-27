---
id: S38091
aliases: [S38091]
kind: lemma
title: plane lemma - in a decomposition of Phi (x) xi into K products w_k (x) z_k with stabilizer w_k, the z_k and xi span at most 1 + K - chi(Phi) dimensions
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001]
assumes: []
concludes: []
related: [S0376, S0317, S38092]
proofs: [attacks/round57-layer-three/13-beating-products.md]
referees: [attacks/round57-layer-three/17-referee-13.md]
superseded_by:
tags: [tensor, product, flattening, lower-bound, exact]
lean:
statement_sha: 324615fc0e6d1fe3
---

## Statement

Let $\Phi\ne0$ be a vector on a register $S$ and $\xi\ne0$ a vector on a register $C$, and suppose $\Phi\otimes\xi=\sum_{k=1}^Kc_k\,w_k\otimes z_k$ with $c_k\ne0$, $w_k$ stabilizer states on $S$ and $z_k$ arbitrary vectors on $C$. Then
$$\dim\operatorname{span}\{\xi,z_1,\dots,z_K\}\le1+K-\chi(\Phi).$$
If moreover every $z_k$ is a stabilizer state, then $K\ge\chi(\Phi)+\chi(\xi)-1$.

## Description

A flattening lemma for decompositions whose terms are products across a fixed cut ("cut-product" decompositions). The slack $K-\chi(\Phi)$ bounds the dimension of the space of $C$-factors, and that space contains $\xi$; at small slack the $C$-factors are confined to a low-dimensional subspace through $\xi$ in which the stabilizer rays can be listed. It generalises the plane part of [[S0376]] (three product pieces force a plane) and its second claim is the additive bound of [[S0317]] for arbitrary $\Phi$, $\xi$ but only for cut-product terms. Used in [[S38092]] to show that $W_3^{\otimes3}$ needs $5$ cut-product terms: at $K=4$ the factors on one $W_3$ block lie in a plane through $W_3$, and the only such planes are spanned by the triangle $\{u,v,e\}$ or by $\{\pi_{ij},e_k\}$.

Proof. Let $R=\{\lambda\in\mathbb C^K:\sum_k\lambda_kw_k=0\}$. A functional $f$ on $C$ with $f(\xi)=1$ gives $\Phi=\sum_kc_kf(z_k)w_k$, so $\Phi\in\operatorname{span}\{w_k\}$, which has a basis of stabilizer states taken from the $w_k$; hence $\dim\operatorname{span}\{w_k\}\ge\chi(\Phi)$ and $\dim R\le K-\chi(\Phi)$. For $f\in\xi^\perp$, $\sum_kc_kf(z_k)w_k=0$, so $L(f)=(c_kf(z_k))_k\in R$. The kernel of $L:\xi^\perp\to R$ is the set of $f\in\xi^\perp$ vanishing at all $z_k$, of dimension $\ge\dim\mathcal H_C-1-\dim R$; its annihilator has dimension $\le1+\dim R$ and contains $\xi$ and all $z_k$. For the second claim, a functional $g$ on $S$ with $g(\Phi)=1$ gives $\xi=\sum_kc_kg(w_k)z_k$, so $\chi(\xi)\le\dim\operatorname{span}\{z_k\}$.

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Section 1.4 (Lemma 3).

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/17-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
