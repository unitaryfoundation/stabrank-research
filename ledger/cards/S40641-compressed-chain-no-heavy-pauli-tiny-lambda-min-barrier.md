---
id: S40641
aliases: [S40641]
kind: theorem
title: Compressed chain on F2^n - linearly independent phase list with no heavy Pauli (bucket <= 4n + 1) yet lambda_min < 2^(-(s-1))
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S3505, S4461]
assumes: []
concludes: []
related: [S4541, S4544, S4567, S4580, S40640]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [barrier, gram, conditioning, heavy-pauli, leaf-test, chain, full-support, round62]
lean:
statement_sha: 72cc2af3bc1ebc2d
---

## Statement

Let $L\ge2$ and $n\ge9\log_2(2L)+14$ be integers, and put $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2$. There exist linear forms $\ell_1,\dots,\ell_L\in\mathbb F_2^n$ such that the list $\Phi=(1,B_1,\dots,B_L)$ of $s=L+1$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ defined by $\psi_0=1$, $\psi_k(x)=\prod_{j=1}^ki^{\ell_j(x)}$, $B_k(x)=\psi_{k-1}(x)(-i)^{\ell_k(x)}$ ($1\le k\le L$) satisfies:

1. $\Phi$ is linearly independent;
2. $\lambda_{\min}(G(\Phi))\le\frac{2^{-L}}{2-2^{-L}}<2^{-(s-1)}$;
3. for every non-identity Hermitian signed Pauli $g=\theta X^aZ^b$ on $n$ qubits, at most $4n+1$ phases $\phi\in\Phi$ satisfy $g\phi=\pm\phi$.

In particular, for every $\alpha\in(0,\frac12)$ and all sufficiently large $s$, setting $n=\lceil s^\alpha\rceil$ yields a linearly independent list $\Phi$ of $s$ phases on $n$ qubits with $2^n=2^{\Theta(s^\alpha)}$ (super-polynomial) and max Pauli-stabilized fraction $h\le(4n+1)/s=O(s^{\alpha-1})\ll s^{-1/2}$, yet $\lambda_{\min}(G(\Phi))<2^{-(s-1)}$.

## Description

Closes list-level heavy-Pauli + $\lambda_{\min}$ leaf tests (`M01-report.md` Next step, [[S4544]] Limit): even after splitting off every Pauli stabilizing more than $O(s^\alpha)$ phases (fraction $h=O(s^{\alpha-1})\ll s^{-1/2}$, while $2^n=2^{\Theta(s^\alpha)}$ remains super-polynomial), a linearly independent phase list can still have exponentially small $\lambda_{\min}(G)<2^{-(s-1)}$.

Proof idea: the chain identity $1-\beta\sum_{k=1}^L\alpha^{k-1}B_k=\alpha^L\psi_L$ of [[S4461]](1) holds pointwise for any linear forms $\ell_1,\dots,\ell_L$ on $\mathbb F_2^n$, giving (2) deterministically. For i.i.d. uniform $\ell_j\in\mathbb F_2^n$, $B_k$ is an eigenfunction of $\theta X^aZ^b$ ($a\ne0$) iff $v_k(a)=\sum_{j=1}^k(\ell_j\cdot a)\ell_j=b$, which is a lazy random walk on $\mathbb F_2^n$ jumping uniformly into the affine hyperplane $H_a=\{v:v\cdot a=1\}$ at times $\ell_j\cdot a=1$. Union bounds show w.h.p. that no plateau exceeds $n+\lceil\log_2(4L)\rceil\le\frac43n$, no $(a,b)$ is visited by $\ge3$ post-jump plateaus, and every pair $(B_j,B_k)$ or $(B_k,\psi_L)$ has overlap $\le\frac1{4L}$ (using sequential rank growth of $\sum\ell_r\ell_r^T$ and [[S3505]]), which forces linear independence via Gershgorin.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.2 (Theorem 2).

## History

- 2026-11-25 created in round 62 by line 07.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
