---
id: S33950
aliases: [S33950]
kind: lemma
title: skip states are character-twisted lower layers - an X-weight-w stabilizer shared in a decomposition of D^n_k costs chi(D^(n-w)_k + c Z^z D^(n-w)_(k-w))
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33801]
assumes: []
concludes: []
related: [S33800, S33802, S33803, S33804]
proofs: [attacks/round52-first-rungs/44-referee-39.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, structure, projection]
lean:
statement_sha: 8b229c364353a31f
---

## Statement

Let $1\le k<n$, let $T$ be a finite set of stabilizer states with $\delta_{n,k}=\sum_{|x|=k}|x\rangle\in\operatorname{span}T$, let $Q=\omega X^SZ^z$ be a Hermitian Pauli operator with $w=|S|$ even and $2\le w<k$, and let $\lambda\in\{\pm1\}$. Put $T_{Q,\lambda}=\{s\in T:Qs=\lambda s\}$, $c=-\lambda\omega(-1)^{z\cdot\mathbf 1_S}$ and let $z'$ be the restriction of $z$ to $[n]\setminus S$. Then $|T_{Q,\lambda}|\le|T|-\chi\big(\delta_{n-w,k}+c\,Z^{z'}\delta_{n-w,k-w}\big)$. For $k=3$ and $N=n-2\ge1$ this gives $|T_{Q,\lambda}|\le|T|-\sigma^\ast(N)$ with $\sigma^\ast(N)=\min\{\chi(\delta_{N,3}+c\,Z^{e_1+\dots+e_j}\delta_{N,1}):c\in\{1,i\},\ 0\le j\le\lfloor N/2\rfloor\}$.

## Description

Sharpens case (iv) of [[S33801]], whose skip state was stated with an arbitrary unimodular weighting $\gamma$ of the lower layer. Proof: $\frac12(I-\lambda Q)$ kills $T_{Q,\lambda}$ and maps the other terms to stabilizer states or $0$; restricting $x_S=0$ maps $\frac12(I-\lambda Q)\delta_{n,k}$ to $\frac12\big(\delta_{n-w,k}+cZ^{z'}\delta_{n-w,k-w}\big)$, because $Q|\mathbf 1_S+y\rangle=\omega(-1)^{z\cdot\mathbf 1_S}(-1)^{z'\cdot y}|y\rangle$ on the points that survive. So $\gamma$ is a constant times a $Z$-character. At $k=3$ three Clifford equivalences preserve the rank: coordinate permutations (only $|z'|$ matters), $G=\prod_{a<b}CZ_{ab}$ (it fixes $\Lambda_1$ and negates $\Lambda_3$, so $c\mapsto-c$), and $Z^{z'+\mathbf 1}\delta_{N,1}=-Z^{z'}\delta_{N,1}$ ($|z'|\mapsto N-|z'|$ with $c\mapsto-c$). Hence the anchored twists of [[S33800]] ($X$-weight $2$) are controlled by $2(\lfloor N/2\rfloor+1)$ explicit states, and the open statement SK of line 39 (Section 1.5: $\sigma(N)\ge\chi(D^{N-c}_3)$, which would extend [[S33802]] and [[S33804]] to anchored twists) need only be proved for them. All bounds of line 39's Lemma 1.5 hold for $\sigma^\ast\ge\sigma$. $c$ is real iff $Q\in\pm\{X_aX_b,Y_aY_b\}\cdot Z^{z'}$.

## Evidence

`attacks/round52-first-rungs/44-referee-39.md`, Sections 2.1 (case (iv)) and 5 (refinement).

## History

- 2026-11-22 created in round 52 by referee line 44 (refinement of S33801(iv) and of line 39's Lemma 1.5).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
