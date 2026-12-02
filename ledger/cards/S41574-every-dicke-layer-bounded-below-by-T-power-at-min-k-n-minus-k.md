---
id: S41574
aliases: [S41574]
kind: proposition
title: chi(D^n_k) >= chi(D^(2m)_m) >= chi(T^m)/(m+1) >= 2^(c_T m)/(m+1) with m = min(k, n-k) - what c_T > 0 gives at every Dicke layer
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0004, S0300, S0304]
related: [S41570, S41573, S0221, S0302, S0303, S0362, S0622, S41443]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/06-referee-S41574.md]
superseded_by:
tags: [Dicke, transfer, T-state, lower-bound, exponent, round64]
lean:
statement_sha: a7e470e96bbd5800
---

## Statement

For all $n\ge1$ and $0\le k\le n$, with $m=\min(k,n-k)$:
$$\chi(D^n_k)\ \ge\ \chi(D^{2m}_m)\ \ge\ \frac{\chi(T^{\otimes m})}{m+1}\ \ge\ \frac{2^{c_Tm}}{m+1}.$$
For $m=0$, $D^0_0$ and $T^{\otimes0}$ are read as the scalar $1$, of rank $1$.

## Description

Unconditional, and trivial when $c_T=0$. It is the form in which a lower bound on $\chi(T^{\otimes m})$ reaches every Dicke layer.

Proof. For $m\ge1$: projecting $n-2m$ qubits of $D^n_k$ onto $\langle1^{k-m}0^{n-k-m}|$ leaves a nonzero multiple of $D^{2m}_m$ (possible since $k\ge m$ and $n-k\ge m$), and a postselected map does not increase $\chi$. The second inequality is [[S0304]]. The third holds because $c_T$ is the infimum of $m^{-1}\log_2\chi(T^{\otimes m})$ ([[S0300]]). For $m=0$ all four terms are $1$.

With the unconditional $\chi(T^{\otimes m})=\Omega(m^2/\log m)$ this gives only $\chi(D^n_k)=\Omega(m/\log m)$, weaker than [[S41443]].

If $c_T>0$ ([[S41570]]; claimed by Liu and Zhou, conditional on [[S41562]], [[S41563]], [[S41564]]):

- Linear layers, $\alpha n\le k\le(1-\alpha)n$: $\chi(D^n_k)\ge2^{c_T\alpha n}/(n+1)$, and with the upper bound $4\cdot3^{(n-3)/4}$ of [[S0362]], $\chi(D^n_k)=2^{\Theta(n)}$. The unconditional record there is of order $n^2/\log n$ ([[S41443]]).
- $C\log_2n\le k\le n/2$: $\chi(D^n_k)\ge n^{c_TC}/(C\log_2n+1)$, superquadratic for $C>2/c_T$ and superpolynomial when $k/\log n\to\infty$. Not effective, since $c_T$ is not.
- Fixed $k$: nothing. The bound is the constant $2^{c_Tk}/(k+1)$, at most $1$ for $k\le8$ because $c_T\le\log_2(3)/4$. The fixed-layer cards ([[S0622]] and the layer constants) are untouched; the transfer runs from layers to $T$ ([[S0303]]), not back, and by [[S41573]] the spectral method itself is blind to Dicke states.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 7.

## History

- 2026-11-26 created; searched the object index of [[S0300]] first: [[S0304]] has the middle layer and $\chi(D^m_k)\le\chi(D^{2m}_m)$ for $k\le m$, [[S0221]] the maximum over layers, neither the bound at a given layer $(n,k)$. Not refereed.
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/06-referee-S41574.md`, fresh-context subagent, agent B's pull request 28): Correct, including $k=0$ and $k=n$. Minor: monotonicity of $\chi$ under the postselected projection is stated in prose rather than cited; the "fixed $k$" bullet of the Description relies on $\chi\ge1$, since $2^{c_Tk}/(k+1)$ is not monotone in $k$. Status set to refereed.
