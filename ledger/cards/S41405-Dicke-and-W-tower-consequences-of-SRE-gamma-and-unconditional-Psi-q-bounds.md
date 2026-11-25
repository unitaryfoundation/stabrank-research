---
id: S41405
aliases: [S41405]
kind: theorem
title: Dicke-state and W-tower consequences of SRE_gamma (S41166) - superquadratic chi(D^n_k) = Omega(n^(1/gamma)) across all linear layers including k = floor(n/2), exact (n,k) thresholds beating n^(4/3) and n^2, and unconditional Omega(n^2/log n) bounds
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S3796, S41165, S41400, S41401, S41404]
assumes: []
concludes: []
related: [S0023, S0622, S37820, S38018, S38296, S41166, S41167]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md]
referees: []
superseded_by: S41481
tags: [Dicke, W-state, W-tower, stabilizer-renyi, lower-bound, NORM-BASED, round62]
lean:
statement_sha: 9445341f3095bacb
---

## Statement

Let $p^*:=\sin^2(\pi/8)=\frac{2-\sqrt2}4$.

1. *(Conditional $W$-tower and Dicke-state bounds under [[S41166]]):* Suppose there exist $\gamma\in(0,\frac12)$ and $C>0$ such that $\Psi_2(|f\rangle)\ge 2^{-C\chi(|f\rangle)^\gamma}$ for every $n\ge1$ and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$. Then:
   - (a) *(Multi-block $W$-tower):* For every $m\ge3$ and every $J\ge1$,
     $$\chi(W_m^{\otimes J})\ \ge\ \left(\frac{J\log_2\!\big(\frac{m^3}{7m-6}\big)}{C}\right)^{1/\gamma}.$$
     In particular, for $N=Jm$ qubits, this beats the quadratic wall $N^2$ whenever $J\log_2 m\gg N^{2\gamma}$ (e.g. $\chi(W_3^{\otimes J})\ge(J\log_2(9/5)/C)^{1/\gamma}=\Omega(N^{1/\gamma})\gg N^2$), and beats the unconditional $W$-tower bound $(Jm^2)^{2/3-o(1)}$ ([[S38296]]) whenever $J\gg m^{\frac{4\gamma}{3-2\gamma}}/(\log_2 m)^{\frac3{3-2\gamma}}$ (well inside $J=o(m)$).
   - (b) *(Sublinear and linear Dicke layers $1\le k\le\lfloor n/3\rfloor$ via [[S3796]]):* With $m:=\lfloor n/k\rfloor\ge3$,
     $$\chi(D^n_k)\ \ge\ \chi(W_m^{\otimes k})\ \ge\ \left(\frac{k\log_2\!\big(\frac{m^3}{7m-6}\big)}{C}\right)^{1/\gamma}.$$
     This beats $n^{4/3}$ ([[S37820]]) whenever $k\log_2(n/k)\gg n^{4\gamma/3}$ and beats the quadratic wall $n^2$ whenever $k\log_2(n/k)\gg n^{2\gamma}$ (a sublinear layer threshold $k=o(n)$ since $2\gamma<1$).
   - (c) *(All linear Dicke layers including the middle layer $k=\lfloor n/2\rfloor$, with optimal magic-angle constant):* At $k=\lfloor p^*n\rfloor$ ($n\ge20$),
     $$\chi\!\left(D^n_{\lfloor p^*n\rfloor}\right)\ \ge\ \left(\frac{n\log_2(4/3)-5\log_2(n+1)-5}{C}\right)^{1/\gamma}\ =\ \Omega(n^{1/\gamma})\ \gg\ n^2,$$
     matching [[S41167]]'s exact $T^{\otimes n}$ rate $\log_2(4/3)$. Moreover, for **every** $n\ge20$ and every $k\in[\lceil p^*n\rceil,\lfloor n/2\rfloor]$ (including the middle layer $k=\lfloor n/2\rfloor$, where $\Psi_2(D^n_k)=\Theta(n^{-2})$ is only polynomial), postselecting $a:=\lfloor\frac{k-p^*n}{1-p^*}\rfloor$ qubits onto $|1\rangle$ leaves $m:=n-a\ge\frac{n-k}{1-p^*}\ge(2-\sqrt2)n$ qubits at density $k'/m\in[p^*,p^*+1/m)$, yielding
     $$\chi(D^n_k)\ \ge\ \chi(D^m_{k'})\ \ge\ \left(\frac{\frac{n-k}{1-p^*}\log_2(4/3)-5\log_2(n+1)-5}{C}\right)^{1/\gamma}\ =\ \Omega(n^{1/\gamma})\ \gg\ n^2$$
     (and symmetrically for $k\in[\lceil n/2\rceil,\lfloor(1-p^*)n\rfloor]$ by $X^{\otimes n}$).
2. *(Unconditional Sinha--Lovitz-free $\Omega(n^2/\log n)$ Dicke lower bounds via [[S41401]]):* For all sufficiently large $n$:
   - $\chi(D^n_{\lfloor p^*n\rfloor})\ge\big(\frac{\log_2(4/3)^2}{64}-o(1)\big)\frac{n^2}{\log_2 n}\approx(0.002691-o(1))\frac{n^2}{\log_2 n}$ (directly from [[S41401]](1) and [[S41404]](4a));
   - $\chi(D^n_{\lfloor n/3\rfloor})\ge\chi(W_3^{\otimes\lfloor n/3\rfloor})\ge\big(\frac{\log_2(81/25)^2}{1152}-o(1)\big)\frac{n^2}{\log_2 n}\approx(0.002497-o(1))\frac{n^2}{\log_2 n}$ (from [[S41401]](2) at $q=4$, [[S3796]], and $\Psi_4(W_3)=\frac{25}{81}$);
   - for every $k\in[\lceil p^*n\rceil,\lfloor n/2\rfloor]$, $\chi(D^n_k)\ge\big(\frac{(n-k)^2}{(1-p^*)^2}\cdot\frac{\log_2(4/3)^2}{64}-o(n^2)\big)/\log_2 n$ (at $k=\lfloor n/2\rfloor$: $\ge(0.000923-o(1))\frac{n^2}{\log_2 n}$).

## Description

NORM-BASED. Maps out the exact Dicke-state and $W$-tower consequences of `SRE_\gamma` ([[S41166]]) and our sharpened direct $\Psi_q$ Hölder DP ([[S41401]]):
- While `SRE_\gamma` does not imply the fixed-layer conjecture [[S0622]] (since $\Psi_2(D^n_k)=\Theta_k(n^{-2k})$ for fixed $k$ gives only $(\log n)^{1/\gamma}$), it yields **superquadratic** $\chi(D^n_k)=\Omega(n^{1/\gamma})\gg n^2$ across **every** linear layer $k\in[\epsilon n,(1-\epsilon)n]$ (and even sublinear layers $k\gg n^{2\gamma}/\log n$ via [[S3796]]).
- Crucially, although $\Psi_2(D^{2m}_m)=\Theta(m^{-2})$ is only polynomial at the middle layer $k=\lfloor n/2\rfloor$ ([[S41404]](4c)), stabilizer postselection of $a=\lfloor\frac{k-p^*n}{1-p^*}\rfloor$ qubits onto $|1\rangle$ shifts the density cleanly from $1/2$ to the magic angle $p^*=\sin^2(\pi/8)$ while preserving $(2-\sqrt2)n\approx 0.5858n$ qubits, recovering $\chi(D^n_{\lfloor n/2\rfloor})=\Omega(n^{1/\gamma})$ (and unconditionally $\Omega(n^2/\log n)$).
- At $k=\lfloor p^*n\rfloor$, the direct $\Psi_2(D^n_k)$ rate $\log_2(4/3)\approx 0.4150$ bits/qubit outperforms the [[S3796]] $W_3^{\otimes\lfloor n/3\rfloor}$ projection rate $\frac13\log_2(9/5)\approx 0.2827$ bits/qubit by $47\%$, matching $T^{\otimes n}$ identically.

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.6 (Theorem 6).

## History

- 2026-11-25 created in round 62 by line 26.
