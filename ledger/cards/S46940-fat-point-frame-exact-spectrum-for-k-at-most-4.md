---
id: S46940
aliases: [S46940]
kind: proposition
title: Exact spectrum of the stabilizer fat-point frame for k <= 4 - scalar on Sym^k for k <= 3, two Clifford components V_+ and V_- at k = 4, lambda_(k,d) = 2^(n^2/2+3n/2-n(d+1)+O(1))
status: proved
priority: normal
date: 2026-12-07
round: attacks/auto-S42205-clifford-isotypic
uses: [S42200, S43540]
assumes: []
concludes: []
related: [S42205, S43541, S43542]
proofs: [attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#2-the-frame-on-each-component]
referees: []
superseded_by:
tags: [polynomial-method, fat-points, spectral, clifford]
lean:
statement_sha: abfd0d144c2b10af
---

## Statement

Notation of [[S43540]]: $N=2^n$, $S_n$ the set of $n$-qubit stabilizer states (one per ray), $t=d+1$, $\Sigma_{k,d}=\sum_{s\in S_n}\Pi_{s^t\cdot\mathrm{Sym}^{k-t}}$ on $\mathrm{Sym}^k(\mathbb C^N)$, $\lambda_{k,d}$ its least nonzero eigenvalue, $D_j=\binom{N+j-1}{j}$, $P_k$ the symmetrizer. For every $n\ge1$:

1. If $1\le t\le k\le3$, then $\Sigma_{k,d}=|S_n|\frac{D_{k-t}}{D_k}P_k$; so $J_{k,d}=\mathrm{Sym}^k$ and $\lambda_{k,d}=|S_n|D_{k-t}/D_k$.
2. Let $k=4$, $\Pi_4=N^{-2}\sum_{P\in\{I,X,Y,Z\}^{\otimes n}}P^{\otimes4}$, $V_+=\mathrm{Sym}^4\cap\mathrm{ran}\,\Pi_4$ (dimension $\frac{(N+1)(N+2)}6$), $V_-$ its orthogonal complement in $\mathrm{Sym}^4$ (dimension $\frac{(N-1)(N+1)(N+2)(N+4)}{24}$), and $c_n=\frac{24|S_n|}{N(N+1)(N+2)}$. Then $\Sigma_{4,d}$ is a scalar $\sigma_+(t)$ on $V_+$ and $\sigma_-(t)$ on $V_-$, with
   - $t=4$: $\sigma_+=c_n/4$, $\sigma_-=c_n/(N+4)$;
   - $t=3$: $\sigma_+=c_n/4$, $\sigma_-=c_n(N+1)/(N+4)$;
   - $t=2$: $\sigma_+=c_n(2N-1)/4$, $\sigma_-=c_n\frac{N^2+2N-2}{2(N+4)}$;
   - $t=1$: $\sigma_+=c_n(2N^2+1)/12$, $\sigma_-=c_n\frac{N^3+4N^2+2N+2}{6(N+4)}$.

   All are positive, so $J_{4,d}=\mathrm{Sym}^4$ and $\lambda_{4,d}=\min(\sigma_+,\sigma_-)$, which is $\sigma_-$ for $t\in\{2,4\}$ and $\sigma_+$ for $t\in\{1,3\}$.
3. In both cases $\lambda_{k,d}$ lies between $\frac14$ and $1$ times the Haar value $|S_n|D_{k-t}/D_k$, and $\log_2\lambda_{k,d}=\frac{n^2}2+\frac{3n}2-nt+O(1)$.

## Description

What it says. At bounded $k$ the frame is computed exactly by its Clifford symmetry: $\Sigma_{k,d}$ commutes with $U^{\otimes k}$ for every Clifford $U$. For $k\le3$ the Clifford group is a 3-design and $\mathrm{Sym}^k$ is irreducible; at $k=4$ it splits into the two irreducibles of Gross-Nezami-Walter. The least eigenvalue sits on the nonzero-Pauli-charge part $V_-$ at even $t$ and on $V_+$ at odd $t$ (the sign of the $j=4$ term in the inclusion-exclusion).

Proof sketch. The inclusion-exclusion identity $\mathbf 1[m\ge t]=\sum_{j\ge t}(-1)^{j-t}\binom{j-1}{t-1}\binom mj$ writes $\Sigma_{k,d}$ through $M_{k,j}=\binom kjP_k(Q_j\otimes I)P_k$ of [[S43540]]; for $j\le3$, $Q_j=\frac{|S_n|}{D_j}P_j$ (3-design: Webb; Zhu); $Q_4=|S_n|(q_+P_{V_+}+q_-P_{V_-})$ with $q_+=\frac{N+3}{4D_4}$, $q_-=\frac{N+3}{(N+4)D_4}$ because $\langle s^{\otimes4}|\Pi_4|s^{\otimes4}\rangle=1/N$ and $V_\pm$ are inequivalent Clifford irreducibles (Gross-Nezami-Walter 2017, Thm 4.3; Zhu-Kueng-Grassl-Gross 2016). External facts E1-E3 are cited in the proof. Checked at $n=1$ against frame potentials and Wigner-matrix second moments.

Use. Far from the regime of [[S42205]]: here $J$ is full and $t\le4$, so the bound of DD' holds with room $2^{\Omega(n^2)}$. These are the only exact values of $\lambda_{k,d}$ for general $n$.

## Evidence

`attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#2-the-frame-on-each-component` (Prop. 2.1, 2.2, checks at $n=1$), with the decomposition in `#1-clifford-decomposition-at-small-k`.

## History

- 2026-12-07 created by agent B (claim PR 204).
