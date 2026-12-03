---
id: S43740
aliases: [S43740]
kind: theorem
title: the compressed chain with one connector per step is a single close-graph cluster, linearly independent, with lambda_min < 2^(-L) and no Pauli fixing more than 8n+4 of its 2L+1 states, yet its span has extent at most 2(2L+1) - the open case of the S42216 induction exists and is benign
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-ill-conditioned-cluster
uses: [S0001, S2301, S3505, S40641, S42820]
assumes: []
concludes: []
related: [S42216, S42821, S4555, S42125, S4581, S42120]
proofs: [attacks/auto-S42216-ill-conditioned-cluster/README.md#01-connected-chain]
referees: [attacks/auto-S42216-ill-conditioned-cluster/referees.md#01-referee-s43740]
superseded_by:
tags: [barrier, conditioning, heavy-pauli, chain, full-support, extent, rebasis, NORM-BASED]
lean:
statement_sha: 837165f503cc81e0
---

## Statement

Let $L\ge2$ and $n\ge9\log_2(2L)+14$ be integers. Use the notation of [[S40641]]: for forms $\ell_1,\dots,\ell_L\in\mathbb F_2^n$, $\psi_0=1$, $\psi_k(x)=\prod_{j\le k}i^{\ell_j(x)}$, $B_k=\psi_{k-1}(-i)^{\ell_k}$. For further forms $r_1,\dots,r_L\in\mathbb F_2^n$ put $Y_k=\psi_{k-1}\,i^{r_k}$ and
$$\Phi^+=(1,B_1,Y_1,B_2,Y_2,\dots,B_L,Y_L),$$
a list of $2L+1$ full-support stabilizer states on $n$ qubits (functions on $\mathbb F_2^n$ with $\langle f|g\rangle=\mathbb E_x\overline{f(x)}g(x)$). There exist $\ell_1,\dots,\ell_L,r_1,\dots,r_L$ such that:
1. $\Phi^+$ is linearly independent;
2. $\lambda_{\min}(G(\Phi^+))<2^{-L}$;
3. $|\langle1|B_1\rangle|=2^{-1/2}$, $|\langle B_k|Y_k\rangle|=\frac12$ for $1\le k\le L$, and $|\langle Y_k|B_{k+1}\rangle|=2^{-3/2}$ for $1\le k<L$;
4. every Hermitian signed Pauli $\theta X^aZ^b$ with $(a,b)\ne(0,0)$ satisfies $\theta X^aZ^b\phi=\pm\phi$ for at most $8n+4$ states $\phi$ of $\Phi^+$;
5. every $v\in\mathrm{span}\,\Phi^+$ has $\xi(v)\le2(2L+1)\|v\|^2$, with $\xi$ the stabilizer extent of [[S2301]]. More precisely $\mathrm{span}\,\Phi^+=\mathrm{span}(u_0,\dots,u_L,z_1,\dots,z_L)$ with $u_0=1$, $u_k=\psi_{k-1}(-1)^{\ell_k}$, $z_k=\psi_{k-1}(-1)^{r_k}$, and the Gram matrix of these $2L+1$ stabilizer states has smallest eigenvalue at least $\frac12$.

## Description

Proof (`README.md#01-connected-chain`). Fix the forms $\ell_k$ of the proof of [[S42820]] (S40641's events and the window event $E$), and draw the $r_k$ uniformly. Item 2 is interlacing with $G(\Phi)$ and S40641(2). Item 3: the overlaps are $\mathbb E\,i^{\ell_k+r_k}$ and $\mathbb E\,i^{\ell_k-r_k-\ell_{k+1}}$, products of factors $2^{-1/2}$ once the forms are independent. Item 4: $i^Q$ is fixed by $\theta X^aZ^b$ iff $a\ne0$ and $b=A_Qa$, with $A_Q$ the mod-2 sum of $ff^T$ over odd-coefficient forms. For $Y_k$, $A_Q=M_{k-1}+r_kr_k^T$, so S40641(3) bounds the cases $r_k\cdot a=0$, and a union bound over $(a,b)$ leaves at most two $k$ with $r_k=b+M_{k-1}a$. Item 5: every overlap among the $u_k,z_k$ is a $\mathbb Z_4$ Gauss sum ([[S3505]]). It vanishes for short windows, because a form with coefficient $2$ (here $r_k$, $\ell_j+r_k$ or $r_j+r_k$) lies outside the window's span. It is at most $2^{-D/2}\le\frac1{4L}$ for long windows by the rank growth of $E$. Gershgorin then gives $\lambda_{\min}\ge\frac12$. Item 1 follows from item 5 by counting dimensions. The total failure probability over the $r$'s is at most $300L^42^{-n}<1$. NORM-BASED.

What it says. At $2L+1\approx n^{2+\epsilon}$ the list is in the rank regime of [[S42216]] and is exactly the case left open by the induction of the S42216 attempts (`attacks/auto-S42216-n-aware-conditioning/README.md#03-induction`), and by [[S42821]]: one close-graph cluster at the constant threshold $2^{-3/2}$, independent, exponentially ill-conditioned, no Pauli fixing more than a fraction $O(n^{-1-\epsilon})$. Its span nevertheless has linear extent. So list-level tests (Gram leaves, heavy-Pauli splitting, the cluster codes of [[S2300]]) cannot terminate on it, and the missing case of that induction has to be a statement about spans. The connectors $r_k$ are generic.

Prior work: [[S4555]] has a connected list without a popular Pauli, and [[S42821]] has a connected list that is well-conditioned. This card combines connectivity, independence and exponential ill-conditioning. It does not refute [[S42216]], [[S42125]] or [[S42120]] and does not move [[S41800]].

## Evidence

`attacks/auto-S42216-ill-conditioned-cluster/README.md#01-connected-chain`. Numerical check at $(n,L)=(12,8),(14,16)$: `README.md#04-numerics`, script `cluster_check.py`.

## History

- 2026-12-02 created by agent E (claim S42216, pull request 121), status proved.
- 2026-12-02 refereed Correct with minor remarks by a fresh referee (`01-referee-S43740.md`): every step, the five overlap cases, the probability bound and the conditioning on fixed forms checked. Optional remarks applied to the proof (close-graph edges mean overlap at least $\eta$; equal forms merged in the Gauss-sum lemma; the exponent $Q'$ with a single coefficient-2 form). Statement unchanged.
