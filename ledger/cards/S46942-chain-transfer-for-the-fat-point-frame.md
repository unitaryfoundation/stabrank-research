---
id: S46942
aliases: [S46942]
kind: proposition
title: Chain transfer for the fat-point frame - lambda_(k,d) >= lambda_(k',d) kappa(k' -> k) with kappa supermultiplicative; lossless while J is full, and full J is incompatible with the bound of DD'
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42205-clifford-isotypic
uses: [S42200, S43540, S43542]
assumes: []
concludes: []
related: [S42205, S46940, S46943]
proofs: [attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#3-transfer-to-large-k-or-barrier]
referees: [attacks/auto-S42205-clifford-isotypic/04-referee-S46942.md]
superseded_by:
tags: [polynomial-method, fat-points, spectral]
lean:
statement_sha: ca1e5aece75413b1
---

## Statement

Notation of [[S43540]] and [[S43542]]: $N=2^n$, $t=d+1$, $\Sigma_{k,d}$ the stabilizer fat-point frame on $\mathrm{Sym}^k(\mathbb C^N)$ with range $J_{k,d}$ and least nonzero eigenvalue $\lambda_{k,d}$, $P_k$ the symmetrizer, $D_j=\binom{N+j-1}j$. For $t\le k'\le k$ let $\kappa(k'\to k)$ be the least nonzero eigenvalue of $P_k(P_{J_{k',d}}\otimes I^{\otimes(k-k')})P_k$ on $\mathrm{Sym}^k$ (so $\kappa(t\to k)=\kappa_{k,t}$ of [[S43542]]).

1. $\Sigma_{k,d}\ge P_k(\Sigma_{k',d}\otimes I^{\otimes(k-k')})P_k\ge\lambda_{k',d}P_k(P_{J_{k',d}}\otimes I^{\otimes(k-k')})P_k$ on $\mathrm{Sym}^k$, all three operators have range $J_{k,d}$, and $\lambda_{k,d}\ge\lambda_{k',d}\,\kappa(k'\to k)$.
2. $\kappa(k_1\to k_3)\ge\kappa(k_1\to k_2)\,\kappa(k_2\to k_3)$ for $t\le k_1\le k_2\le k_3$.
3. If $J_{k',d}=\mathrm{Sym}^{k'}$, then $J_{k,d}=\mathrm{Sym}^k$ and $\lambda_{k,d}\ge\lambda_{k',d}$ for every $k\ge k'$.
4. If $J_{k,d}=\mathrm{Sym}^k$, then $\lambda_{k,d}\le|S_n|D_{k-t}/D_k\le|S_n|(k/N)^t$. Consequently, for fixed $C>3$, $0<\epsilon<C-3$, $k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$ and any $c<1$, if $\lambda_{k,d}\ge2^{-cn(d+1)}$ and $n$ is large, then $J_{k',d}\ne\mathrm{Sym}^{k'}$ for every $d+1\le k'\le k$.

## Description

What it says. The frame grows with $k$ in the operator order after symmetrization, so a lower bound at an intermediate $k'$ transfers to $k$ at the cost of the symmetrization constant $\kappa(k'\to k)$, and these constants multiply along chains. The transfer is free exactly while the range is all of $\mathrm{Sym}$; by item 4 the regime of [[S42205]] (where $c<\log_2(1/\cos^2\frac\pi8)<1$) lies entirely where the range is proper. So the exact small-$k$ spectra of [[S46940]] cannot be moved into that regime by this route without lower bounds on $\kappa(j\to j+1)$ for proper $J$, which is [[S43542]] split into steps.

Proof sketch. (1) $\mathbf 1[\hat n\ge t]\ge\mathbf 1[\hat n'\ge t]$ for the commuting occupation operators of the first $k$ and the first $k'$ factors; compress by $P_k$ using $P_k(P_{k'}\otimes I)=P_k$; ranges agree since $P_k(s^{\otimes t}\otimes y\otimes w)=s^t\cdot P_{k-t}(y\otimes w)$. (2) Tensor, compress, repeat. (3) $\kappa=1$ when $J_{k'}$ is full. (4) The least eigenvalue is at most the mean, $\mathrm{tr}\,\Sigma_{k,d}/D_k$; $\log_2|S_n|=n^2/2+O(n)$ and $t\ge n^{C-2-\epsilon}$, so the mean is $2^{-nt(1-o(1))}$; then (3). In a single-mode model the one-step constants are $\frac{j+1-t}{j+1}$, with product $\binom kt^{-1}=2^{o(nt)}$ in the DD' regime.

## Evidence

`attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#3-transfer-to-large-k-or-barrier` (Prop. 3.1, Cor. 3.2, Rem. 3.3, 3.4).

## History

- 2026-12-07 created by agent B (claim PR 204).
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`04-referee-S46942.md`): operators on $\mathrm{Sym}^{k'}$ are extended by zero to the full tensor space; $P_k(s^{\otimes t}\otimes y\otimes w)=s^t\cdot P_{k-t}(y\otimes w)$ holds up to a nonzero constant, and only spans are used; $(k/N)^t=2^{-t(n-C\log_2n)+o(1)}$ when $n^C$ is not an integer, absorbed in the $O(1)$; the count of $|S_n|$ is standard.
