---
id: S2443
aliases: [S2443]
kind: proposition
title: weight-shifted subcube projection boost at k = n/2 without magic-state multiplicativity, and the log2 xi(D^n_k) <= k log2(en/k) barrier for pure extent methods at fixed k
status: deprecated
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0314, S1120, S2442, S4300, S4301]
assumes: []
concludes: []
related: [S0045, S0622, S0023, S1121, S2301]
proofs: [attacks/round31-argon/08-dicke-extent-subcube-projections.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: []
superseded_by: S4303
tags: [Dicke, subcube-projection, barrier, extent, round31]
lean:
statement_sha: e4ee116806ba31a7
---

## Statement

(1) For every $n\ge4$ and $1\le k\le n-1$ with $k_*=\min(k,n-k)>\sin^2(\pi/8)\,n$, projecting $m=\bigl\lfloor k_*-\tan^2(\pi/8)(n-k_*)\bigr\rfloor$ qubits onto $|1\rangle$ (if $k\le n/2$) or $|0\rangle$ (if $k>n/2$) sends $|D^n_k\rangle$ by Pauli postselection to $|D^{n'}_{k'}\rangle$ on $n'=n-m=\Theta(n-k_*)$ qubits with relative weight $k'/n'=\sin^2(\pi/8)+O(1/(n-k_*))$, where [[S2440]] gives $F_S(|D^{n'}_{k'}\rangle)\le 2^{-(4-2\sqrt2)\log_2(4-2\sqrt2)(n-k_*)+O(\log n)}\approx 2^{-0.2676(n-k_*)}$ and hence $\chi(|D^n_k\rangle)\ge\chi(|D^{n'}_{k'}\rangle)=\Omega((n-k_*)^2/\log(n-k_*))$ purely from the combinatorial flat bound [[S2440]] and slice monotonicity [[S0314]], without invoking single-qubit fidelity multiplicativity.
(2) Conversely, because $\xi(|D^n_k\rangle)\le\binom nk\le(en/k_*)^{k_*}$, any lower bound on $\chi(|D^n_k\rangle)$ derived solely from an ambient-dimension-free rank-extent inequality $\xi(|v\rangle)\le F(\chi(|v\rangle))\||v\rangle\|^2$ and the value of $\xi(|D^n_k\rangle)$ cannot exceed $F^{-1}(\binom nk)$; at fixed $k$ under $F(r)=2^{\Theta(\sqrt{r\log r})}$ this caps at $O(k^2\log^2 n/\log\log n)$, so proving [[S0045]] or [[S0622]] requires combining Sinha-Lovitz code clustering with target-specific flat geometry such as the per-piece 2-adic closure [[S1120]] and outside-layer vanishing.

## Description

Part (1) gives an independent, purely combinatorial proof of $\chi(|D^n_k\rangle)=\Omega((n-k_*)^2/\log(n-k_*))$ in the balanced regime $\sin^2(\pi/8)n<k_*\le n/2$ (including $k=\lfloor n/2\rfloor$) without using `[BBC+19]` single-qubit fidelity multiplicativity: restricting $m$ coordinates to $|1\rangle$ is a Pauli projection that maps $|D^n_k\rangle$ to $|D^{n-m}_{k-m}\rangle$ and shifts the relative weight from $k_*/n\approx 1/2$ down to the optimal fidelity-decay ratio $c'=\sin^2(\pi/8)=\frac{2-\sqrt2}{4}$ of [[S2440]]. Maximizing $\frac{n'}{n-k_*}\gamma(c')=\frac{\gamma(c')}{1-c'}$ over $c'\in(0,1/2)$ attains its global maximum $(4-2\sqrt2)\log_2(4-2\sqrt2)\approx 0.26764$ at the exact same ratio $c'=\sin^2(\pi/8)$. Part (2) records the exact barrier for black-box extent lower bounds: the computational basis gives $\xi(|D^n_k\rangle)\le\binom nk$ using $\binom nk$ point masses ($d_l=0$), whereas in [[S1120]] point masses contribute only $D_k(0)=1$ to $\sum_l D_k(\min(d_l,a_N-1+\lceil\frac k2(3+\delta_l)\rceil))\ge\binom nk$.

## Evidence

`attacks/round31-argon/08-dicke-extent-subcube-projections.md` Section 4 (Proposition 4.1 and Section 4.2).

## History

- 2026-10-22 created in round 31 by agent 08.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Overclaimed. (1) is true but needs S2305, so not "purely" S2440 and S0314; $k>n/2$ needs a bit flip. (2) ends in an unproved claim that S0045 "requires" Sinha-Lovitz clustering. |
- 2026-10-31 Overclaimed (N122): the closing 'requires' clause is unproved, S2305 was missing, the bit flip was lost; corrected in S4303; the clauses it uses stand; attacks/round36-referee/Y14-report.md.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
