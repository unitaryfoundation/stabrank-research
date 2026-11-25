---
id: S40887
aliases: [S40887]
kind: theorem
title: Constructive sub-exponential superspace healing for tau_stab(V) - unconditional n-independent 2^(O(s^(2/3) log s)) and n-dependent 2^(O(sqrt(s log s log n))), beating S4462
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2301, S4547]
assumes: []
concludes: []
related: [S4391, S4462, S4545, S4580, S40642, S40643]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md, attacks/round62-dicke-beyond-32-25/16-referee-13.md]
referees: [attacks/round62-dicke-beyond-32-25/16-referee-13.md]
superseded_by:
tags: [conditioning, superspace, gram, stabilizer-basis, healing, subexponential, round62]
lean:
statement_sha: b83ed6b8515b92e9
---

## Statement

For any nonzero subspace $V\subseteq(\mathbb C^2)^{\otimes n}$, define the Clifford-invariant stabilizer superspace conditioning number
$$\tau_{\mathrm{stab}}(V):=\min\left\{\frac{\dim W}{\lambda_{\min}(G(P))}:W\supseteq V,\ P\text{ a basis of normalized stabilizer states of }W\right\},$$
so that $\tau_{\mathrm{stab}}(FV)=\tau_{\mathrm{stab}}(V)$ for all $F\in\mathrm{Cliff}_n$, $\tau_{\mathrm{stab}}(V)\le\tau(V)$ whenever $V$ is spanned by phases, and $\xi(|v\rangle)\le\tau_{\mathrm{stab}}(V)\||v\rangle\|^2$ for all $|v\rangle\in V$. Then for every $n\ge1$ and every subspace $V\subseteq(\mathbb C^2)^{\otimes n}$ spanned by $s\ge1$ stabilizer states:

1. *(Exact orthogonal telescoping):* If $n\ge2$, there exists a superspace $W\supseteq V$ admitting a normalized stabilizer basis $P$ with $\lambda_{\min}(G(P))\ge\frac12$ and $\dim W\le2^{2\sqrt2\sqrt{s\log_2(2s)\log_2n}}$, hence
   $$\tau_{\mathrm{stab}}(V)\ \le\ 2\cdot2^{2\sqrt2\sqrt{s\log_2(2s)\log_2n}}.$$
   In particular, whenever $n\le\mathrm{poly}(s)$, $\tau_{\mathrm{stab}}(V)\le2^{O(\sqrt s\log s)}$.
2. *(Dimension-free greedy telescoping, completely independent of $n$):* For every $n\ge1$ and every $s\ge2$, there exists a superspace $W\supseteq V$ admitting a normalized stabilizer basis $P$ with $\lambda_{\min}(G(P))\ge\frac14$ and $\dim W\le2^{6s^{2/3}\log_2(2s)}$, hence
   $$\tau_{\mathrm{stab}}(V)\ \le\ 4\cdot2^{6s^{2/3}\log_2(2s)}$$
   (and $\tau_{\mathrm{stab}}(V)=1$ for $s=1$).

## Description

First unconditional, $n$-independent sub-exponential ($2^{o(s)}$) superspace conditioning theorem, exponentially beating [[S4462]]'s $s(16s)^{s-1}=2^{\Theta(s\log s)}$ (via [[S2306]](1)) from exponent $s^1$ down to $s^{2/3}$ (and down to $\sqrt s\log s$ for all $n=\mathrm{poly}(s)$). Every construction is elementary and explicit (no SDP relaxation or black-box rounding as in [[S40642]]):

- For (1): combines [[S2300]](3) clustering at adaptive threshold $r=\lceil\sqrt{(t\log_2n)/(2L_t)}\rceil$ with an exact orthogonal telescoping decomposition $(\mathbb C^2)^{\otimes n}=\mathcal C\oplus^\perp\bigoplus_{l=1}^k\mathrm{range}(P_{g_1}\cdots P_{g_{l-1}}Q_{g_l})$ ($k\le n$), using ambient-code invariance so recursive superspaces remain pairwise orthogonal ($\lambda_{\min}\ge\frac12$ without degradation) and solving the resulting DP with [[S4391]]'s adaptive-$r$ arithmetic at $\gamma=n$.
- For (2): removes the $n$-dependence by replacing all $k\le n$ generators of $H=\mathrm{Stab}(\mathcal C)$ with a greedy subgroup $K\le H$ of dimension $m\le s\,r_0(h)$ that either kills each outside state ($P_K|s_j\rangle=0$), absorbs it into $\mathcal C$ ($H_j+K=H\implies P_K|s_j\rangle\in\mathcal C$), or leaves it at symplectic codimension $c(H,G_{u_j})=\mathrm{codim}_H(H_j+K)\ge r_0(h)$ (exact via the modular law). Tracking $c(H,G_u)$ under Pauli projections ($-1$ per projector) and code merges ($-\log_2D_{\max}$) keeps $\|P_{\mathcal C}P_{W_2}\|_{\mathrm{op}}\le\frac1{2d_{\max}}$ across depth $d_{\max}=\lfloor s/r\rfloor$, yielding $\lambda_{\min}\ge\frac14$ and $\log_2\dim W\le6s^{2/3}\log_2(2s)$ at $r=\lceil(s^2/4)^{1/3}\rceil$.

Open gap remaining for [[S4580]]: transferring from $\tau_{\mathrm{stab}}(V)$ to full-support $\tau(V)$ (blocked by support-codimension growth along deep telescoping paths) and breaking the $\gamma=1/2$ barrier.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.8 (Theorem 10).

## History

- 2026-11-25 created in round 62 by line 13.
