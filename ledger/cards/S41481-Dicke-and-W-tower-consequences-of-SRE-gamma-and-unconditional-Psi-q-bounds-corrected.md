---
id: S41481
aliases: [S41481]
kind: theorem
title: Dicke-state and W-tower consequences of SRE_gamma (S41166) - superquadratic chi(D^n_k) = Omega(n^(1/gamma)) across all linear layers including k = floor(n/2), exact (n,k) thresholds, and unconditional Omega(n^2/log n) bounds (corrects S41405)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S3796, S41165, S41400, S41401, S41404]
assumes: []
concludes: []
related: [S0023, S0622, S4300, S4303, S37820, S38018, S38296, S41166, S41167, S41405]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md, attacks/round62-dicke-beyond-32-25/28-referee-26.md]
referees: []
superseded_by:
tags: [Dicke, W-state, W-tower, stabilizer-renyi, lower-bound, NORM-BASED, successor, round62]
lean:
statement_sha: 2e153df80655d79e
---

## Statement

Let $p^*:=\sin^2(\pi/8)=\frac{2-\sqrt2}4$ and $x_+:=\max(x,0)$.

1. *(Conditional $W$-tower and Dicke-state bounds under [[S41166]]):* Suppose there exist $\gamma\in(0,\frac12)$ and $C>0$ such that $\Psi_2(|f\rangle)\ge 2^{-C\chi(|f\rangle)^\gamma}$ for every $n\ge1$ and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$. Then:
   - (a) *(Multi-block $W$-tower):* For every $m\ge3$ and every $J\ge1$,
     $$\chi(W_m^{\otimes J})\ \ge\ \left(\frac{J\log_2\!\big(\frac{m^3}{7m-6}\big)}{C}\right)^{1/\gamma}.$$
     In particular, for $N=Jm$ qubits, this beats the quadratic wall $N^2$ whenever $J\log_2 m\gg N^{2\gamma}$ (e.g. $\chi(W_3^{\otimes J})\ge(J\log_2(9/5)/C)^{1/\gamma}=\Omega(N^{1/\gamma})\gg N^2$), and beats the unconditional $W$-tower bound $(Jm^2)^{2/3-o(1)}$ ([[S38296]]) whenever $J\gg m^{\frac{4\gamma}{3-2\gamma}}/(\log_2 m)^{\frac3{3-2\gamma}}$ (well inside $J=o(m)$).
   - (b) *(Sublinear and linear Dicke layers $1\le k\le\lfloor n/3\rfloor$ via [[S3796]]):* With $m:=\lfloor n/k\rfloor\ge3$,
     $$\chi(D^n_k)\ \ge\ \chi(W_m^{\otimes k})\ \ge\ \left(\frac{k\log_2\!\big(\frac{m^3}{7m-6}\big)}{C}\right)^{1/\gamma}.$$
     This beats $n^{4/3}$ ([[S37820]]) whenever $k\log_2(n/k)\gg n^{4\gamma/3}$ and beats the quadratic wall $n^2$ whenever $k\log_2(n/k)\gg n^{2\gamma}$ (a sublinear layer threshold $k=o(n)$ since $2\gamma<1$).
   - (c) *(All linear Dicke layers including the middle layer $k=\lfloor n/2\rfloor$, with optimal magic-angle constant):* For every $n\ge20$ at $k=\lfloor p^*n\rfloor$,
     $$\chi\!\left(D^n_{\lfloor p^*n\rfloor}\right)\ \ge\ \left(\frac{\big(n\log_2(4/3)-5\log_2(n+1)-5\big)_+}{C}\right)^{1/\gamma}\ =\ \Omega(n^{1/\gamma})\ \gg\ n^2$$
     (positive inside $(\cdot)_+$ for all $n\ge91$), matching [[S41167]]'s exact $T^{\otimes n}$ rate $\log_2(4/3)$. Moreover, for **every** $n\ge20$ and every $k\in[\lceil p^*n\rceil,\lfloor n/2\rfloor]$ (including the middle layer $k=\lfloor n/2\rfloor$, where $\Psi_2(D^n_k)=\Theta(n^{-2})$ is only polynomial), postselecting $a:=\lfloor\frac{k-p^*n}{1-p^*}\rfloor$ qubits onto $|1\rangle$ leaves $m:=n-a\ge\frac{n-k}{1-p^*}\ge(2-\sqrt2)n$ qubits at density $k'/m\in[p^*,p^*+1/m)$, yielding
     $$\chi(D^n_k)\ \ge\ \chi(D^m_{k'})\ \ge\ \left(\frac{\big(\frac{n-k}{1-p^*}\log_2(4/3)-5\log_2(n+1)-5\big)_+}{C}\right)^{1/\gamma}\ =\ \Omega(n^{1/\gamma})\ \gg\ n^2$$
     (and symmetrically for $k\in[\lceil n/2\rceil,\lfloor(1-p^*)n\rfloor]$ by $X^{\otimes n}$).
2. *(Unconditional Sinha--Lovitz-free $\Omega(n^2/\log n)$ Dicke lower bounds via [[S41401]]):* As $n\to\infty$:
   - $\chi(D^n_{\lfloor p^*n\rfloor})\ge\big(\frac{\log_2(4/3)^2}{64}-o(1)\big)\frac{n^2}{\log_2 n}$ (with $\frac{\log_2(4/3)^2}{64}=0.00269150\ldots$, directly from [[S41401]](1) and [[S41404]](4a));
   - $\chi(D^n_{\lfloor n/3\rfloor})\ge\chi(W_3^{\otimes\lfloor n/3\rfloor})\ge\big(\frac{\log_2(81/25)^2}{1152}-o(1)\big)\frac{n^2}{\log_2 n}$ (with $\frac{\log_2(81/25)^2}{1152}=0.00249687\ldots$, from [[S41401]](2) at $q=4$, [[S3796]], and $\Psi_4(W_3)=\frac{25}{81}$);
   - uniformly over all $k\in[\lceil p^*n\rceil,\lfloor n/2\rfloor]$, $\chi(D^n_k)\ge\big(\frac{(n-k)^2}{(1-p^*)^2}\cdot\frac{\log_2(4/3)^2}{64}-o(n^2)\big)/\log_2 n$ (at $k=\lfloor n/2\rfloor$, leading constant $(2-\sqrt2)^2\frac{\log_2(4/3)^2}{64}=0.00092358\ldots$).

## Description

NORM-BASED. Clean corrected replacement for [[S41405]] (Referee 28 audit `28-referee-26.md`). Fixes a genuine finite-$n$ domain bug in [[S41405]](1)(c): for $n\ge20$, the numerator $n\log_2(4/3)-5\log_2(n+1)-5$ is strictly negative for $20\le n\le 90$ (equal to $-18.661$ at $n=20$), and $\frac{n-k}{1-p^*}\log_2(4/3)-5\log_2(n+1)-5$ at $k=\lfloor n/2\rfloor$ is strictly negative for $20\le n\le 174$, so raising it directly to a real non-integer power $1/\gamma$ is undefined in $\mathbb R$. Taking the positive part $(\cdot)_+=\max(\cdot,0)$ fixes both displays cleanly for all $n\ge20$ and all $\gamma\in(0,\frac12)$. Also sharpens the 6-digit decimal reporting in Clause (2) (noting $\frac{\log_2(81/25)^2}{1152}=0.00249687\ldots<0.002497$, $\frac{\log_2(4/3)^2}{64}=0.00269150\ldots$, $(2-\sqrt2)^2\frac{\log_2(4/3)^2}{64}=0.00092358\ldots$) and cross-references [[S4300]]/[[S4303]] in `related`.

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.6 (Theorem 6).
- `attacks/round62-dicke-beyond-32-25/28-referee-26.md`, Section 2.7 (independent re-derivation, finite-$n$ domain fix in (1)(c), and exact constant audit in (2)).

## History

- 2026-11-25 created in round 62 by referee 28 as a corrected replacement for S41405 (adding positive part $(\cdot)_+$ in Clause (1)(c) for $n\ge20$ and clarifying exact decimal constants in Clause (2)).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
