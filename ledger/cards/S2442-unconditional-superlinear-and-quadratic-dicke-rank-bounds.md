---
id: S2442
aliases: [S2442]
kind: theorem
title: unconditional Omega(k_*^2 log^2(2n/k_*) / log n) exact and robust approximate stabilizer rank lower bounds for Dicke states D^n_k across all regimes
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0040, S0311, S0314, S4300, S4301]
assumes: []
concludes: []
related: [S0023, S0042, S0302, S0304, S2301, S2305]
proofs: [attacks/round31-argon/08-dicke-extent-subcube-projections.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: [attacks/round36-referee/referee-N122.md]
superseded_by:
tags: [Dicke, lower-bound, exact, approximate-rank, Sinha-Lovitz, round31]
lean:
statement_sha: d17f3bab749669e8
---

## Statement

There is an absolute constant $c_0>0$ such that for every $n\ge2$ and every $1\le k\le n-1$ with $k_*=\min(k,n-k)$ and $c=k_*/n\in(0,1/2]$:
(1) The exact stabilizer rank satisfies
$$\chi(|D^n_k\rangle)\ \ge\ \max\left(\left\lceil\frac{n-k_*+1}{2}\right\rceil,\ c_0\,\frac{k_*^2\log_2^2(2n/k_*)}{\log_2\bigl(2+k_*\log_2(2n/k_*)\bigr)}\right),$$
which is superlinear whenever $k_*\ge\sqrt n$ and satisfies $\chi(|D^n_k\rangle)=\Omega(n^2/\log n)$ whenever $k_*=\Theta(n)$ (including the balanced middle layer $k=\lfloor n/2\rfloor$).
(2) For every fixed $0\le\delta<1$ and every $1\le k_*\le(1-\varepsilon)n/2$ ($\varepsilon\in(0,1)$ fixed), the approximate stabilizer rank satisfies
$$\chi_\delta(|D^n_k\rangle)\ =\ \Omega_{\varepsilon,\delta}\!\left(\frac{k_*^2\log_2^2(2n/k_*)}{\log_2\bigl(2+k_*\log_2(2n/k_*)\bigr)}\right),$$
and in particular $\chi_\delta(|D^n_{\lfloor cn\rfloor}\rangle)=\Omega_{c,\delta}(n^2/\log n)$ for every fixed $c\in(0,1)\setminus\{1/2\}$ and $0\le\delta<1$.
(3) At $k=\lfloor n/2\rfloor$, $\chi_\delta(|D^n_{\lfloor n/2\rfloor}\rangle)=\Omega(n^2/\log n)$ holds for all $0\le\delta\le\frac12\bigl(2^{-n}\binom{n}{\lfloor n/2\rfloor}\bigr)^{1/2}=\Theta(n^{-1/4})$.

## Description

Combines the Dicke fidelity phase-transition theorem [[S2440]] and the two-parameter extent theorem [[S2441]] with the Sinha-Lovitz stabilizer rank-extent and rank-fidelity bounds (`arXiv:2610.06819v1`, Corollary 3.6, Theorem 6.1, and Corollary 6.2; carded in [[S2301]] and [[S2305]]). Prior to this result, the only unconditional lower bound on $\chi(|D^n_k\rangle)$ in the ledger was the linear bound $\lceil(n-k_*+1)/2\rceil$ of [[S0311]] (and at the middle layer $k=n/2$, the symmetric-subspace sandwich $\chi(T^{\otimes m})\le(m+1)\chi(D^{2m}_m)$ of [[S0304]] loses a factor of $m+1$, giving only $\Omega(m/\log m)$ from $\chi(T^{\otimes m})=\Omega(m^2/\log m)$). Part (1) follows from $\log_2\xi(|D^n_k\rangle)=\Omega(k_*\log_2(2n/k_*))$ ([[S2441]] (3)) and $\log_2\xi(|v\rangle)\le 12\sqrt{\chi\log_2(2\chi)}$. Part (2) follows from $-\log_2 F_S(|D^n_k\rangle)=\Omega_\varepsilon(k_*\log_2(2n/k_*))$ ([[S2440]]) and $F_S(|\phi\rangle)\ge(1-\delta^2)2^{-12\sqrt{\chi_\delta\log_2(2\chi_\delta)}}$. Part (3) applies the span-capture bound $\|P_V|T\rangle^{\otimes n}\|^2\le 2^{12\sqrt{r\log_2(2r)}}\cos^{2n}(\pi/8)$ to a rank-$r$ approximating span $V$ for $|D^n_{\lfloor n/2\rfloor}\rangle$.

## Evidence

`attacks/round31-argon/08-dicke-extent-subcube-projections.md` Section 3 (Theorem 3.1); arXiv:2610.06819 Corollary 3.6, Theorem 6.1, Corollary 6.2.

## History

- 2026-10-22 created in round 31 by agent 08.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Minor. Every clause holds. The lower bound taken from S2441(3) needs a two-line case split at $p_M$; $c_0$ absorbs finite exceptions. S2301, S2305 are missing from `uses`. |
- 2026-10-31 Uses S2440(1), its $\gamma$ display and S2441(3), which stand in S4300, S4301; $(n,k)=(2,1)$ is absorbed by $c_0$; attacks/round36-referee/Y14-report.md.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
