---
id: S41576
aliases: [S41576]
kind: theorem
title: reduction - RG (S41575) implies chi_delta(Psi^N) >= rho^N and chi_(delta/2)(T^m) >= rho^N for m >= tau_(delta/2)(Psi^N), hence both forms of S0023
status: proved
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040, S41561, S41568, S41577]
assumes: [S41575]
concludes: [S0023, S41800]
related: [S41569, S4233]
proofs: [attacks/round64-spectral-point/02-approximate-rank.md]
referees: []
superseded_by:
tags: [reduction, T-state, lower-bound, approximate-rank, asymptotic-spectrum, transfer, round64]
lean:
statement_sha: 7529681ed35dec03
---

## Statement

If [[S41575]] holds with $\phi$, $j$, $\Psi$, $\rho$, $\delta$, then for every $N\ge1$: $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$, and $\chi_{\delta/2}(T^{\otimes m})\ge\rho^N$ for every $m\ge\tau_{\delta/2}(\Psi^{\otimes N})$, with $\tau$ as in [[S41577]]. If $\Psi$ is prepared exactly from $|0^{3j}\rangle$ by a Clifford circuit with $t$ $T$ gates, then $\chi_\delta(T^{\otimes m})\ge\rho^{\lfloor m/t\rfloor}$ for every $m\ge1$.

## Description

Proof. Let $U$ be within $\delta$ of $\Psi^{\otimes N}$ and in a span of $r$ stabilizer states; $U\ne0$ since $\delta<1$. By [[S41568]] with $n=3jN$, $r\ge\chi(U)\ge2^{-jN}\phi(U)\ge\rho^N$. So $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$. Then [[S41577]] with $\delta_1=\epsilon=\delta/2$ gives the second clause, and with $\epsilon=0$, $\tau_0(\Psi^{\otimes N})\le tN$ and $N=\lfloor m/t\rfloor$ the third.

Rate for a general witness. $\tau_\epsilon(\Psi^{\otimes N})\le N\tau_{\epsilon/N}(\Psi)$ (errors of circuits on disjoint registers add), and $\tau_\epsilon(\Psi)=O_j(\log(1/\epsilon))$ by Ross–Selinger synthesis of the $O(4^{3j})$ rotations of a state-preparation circuit (literature, not carded). So $m=O(N\log N)$ suffices and $\chi_{\delta/2}(T^{\otimes m})\ge2^{\Omega(m/\log m)}$ for large $m$. Either way $\chi_{\delta/2}(T^{\otimes m})$ is superpolynomial at a fixed $\delta$, which is the approximate form of [[S0023]]; the exact form follows since $\chi\ge\chi_{\delta/2}$.

Contrast with the exact reduction [[S41569]]: there the transfer went through the postselected counting circuit of [[S0307]], which would cost a polynomial factor in $\delta$. Here the adaptive circuit is an instrument and costs nothing.

## Evidence

`attacks/round64-spectral-point/02-approximate-rank.md`, Sections 1 and 2.

## History

- 2026-11-26 created; proof by the carding agent, not refereed.
- 2026-11-27 Added [[S41800]] as the explicit fixed-error conclusion of this reduction.
