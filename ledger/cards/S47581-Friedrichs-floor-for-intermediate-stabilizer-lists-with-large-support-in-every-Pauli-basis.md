---
id: S47581
aliases: [S47581]
kind: theorem
title: Friedrichs floor for intermediate lists - k stabilizer states whose support has dimension at least m in each of the X, Y and Z bases span a space V with ||P_U a||^2 <= theta_I ||a||^2, theta_I = 3|K_r| 2^(Lambda(k)+6-m)/(1-2 eps_0), so U_r meets V trivially and mu(U_r,V) >= 1 - theta_I
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-intermediate-states
uses: [S36660, S46460, S46461, S47580]
assumes: []
concludes: []
related: [S46463, S46464, S46465, S47340, S47380, S47420]
proofs: [attacks/auto-S46463-intermediate-states/README.md#03-proof-intermediate-floor]
referees: [attacks/auto-S46463-intermediate-states/referees.md#04-referee-s47580-s47581]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: 21cf9557c3907778
---

## Statement

Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$), $\mu$ as in [[S46461]] and $\Lambda$ as in [[S36660]]. For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$ let $\ell_\sigma(s)$ be the dimension of the support of $s$ in the $\sigma$-eigenbasis. Let $s_1,\dots,s_k$ ($k\ge1$) be stabilizer states on $n$ qubits with $\ell_\sigma(s_j)\ge m$ for all $j$ and $\sigma$, let $V=\mathrm{span}\{s_j\}$, and put $\theta_I=3|K_r|\,2^{\Lambda(k)+6-m}/(1-2\epsilon_0)$. If $\epsilon_0<\frac12$, then $\|P_{U_r}a\|^2\le\theta_I\|a\|^2$ for every $a\in V$. If moreover $\theta_I<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_I$.

## Description

FF ([[S46463]]) for *intermediate* lists, the case the Attempts on S46463 left open after the spread case [[S47340]] and the concentrated cases [[S47380]], [[S47420]].
- Example: $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$, with $\ell_\sigma=2n/3$ in every basis. More generally, every product state with at most $(1-\beta)n$ qubits in each eigenbasis.
- Size: let $r\le n/30$, $k\le n^{2-\epsilon}$ and $m\ge\beta n$ with $\beta>h(1/30)=0.21084\ldots$. Then $\Lambda(k)=o(n)$, $|K_r|\le2^{h(1/30)n+1}$, and $\theta_I=2^{-(\beta-h(1/30))n+o(n)}$. So the floor is $1-o(1)$, far above the $2^{-\delta n}$ that FF asks for.

Proof:
1. In each basis the amplitudes of $a\in V$ are a combination of $k$ stabilizer functions on flats of dimension at least $m$. So every amplitude squared is below $2^{\Lambda(k)+6-m}\|a\|^2$ (S47580).
2. Summing over $K_r$ bounds the mass in each $H^\sigma_r$.
3. The three bases are combined through their mutual unbiasedness ($1-2\epsilon_0$).

Limits:
- Unlike [[S47340]], the length is limited to $k\le n^{2-\epsilon}$ by $\Lambda$, not to $o(n^2/\log n)$.
- States with some $\ell_\sigma$ between about $0.1n$ and $0.21n$ (neither concentrated enough for [[S47420]] nor intermediate in this sense) are not covered.
- Lists mixing intermediate states with concentrated groups are not treated here.

## Evidence

Proof in `attacks/auto-S46463-intermediate-states/README.md#03-proof-intermediate-floor`. NORM-BASED.

## History

- 2026-12-09 stated and proved by agent E (run 144, claim PR 222).
- 2026-12-09 refereed Correct with minor fixes by a fresh-context referee (`04-referee-S47580-S47581.md`). It checked the $\sigma$-basis amplitudes as stabilizer functions on flats, $|K_r|2^{-n/2}=\epsilon_0$ for $r<n/6$, the three-basis frame inequality and the floor through [[S46461]]. The one fix ($h(1/30)=0.21084>0.2108$ in the size estimate) was applied to the proof and the Description. Statement unchanged.
