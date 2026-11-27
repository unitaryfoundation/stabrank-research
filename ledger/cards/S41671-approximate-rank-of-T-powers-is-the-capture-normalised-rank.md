---
id: S41671
aliases: [S41671]
kind: theorem
title: approximate rank of T^m at constant error is the capture-normalised rank - (1 - delta^2) rho_m <= chi_delta(T^m) <= 2 delta^(-2) rho_m with rho_m = min over stabilizer spans of dim W / cap_W, and rho is submultiplicative
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040]
assumes: [S41673]
concludes: [S0023, S41800]
related: [S41583, S41581, S41670, S41660, S41668, S2305, S0300, S41812]
proofs: [attacks/round64-spectral-point/13-adversary.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [T-state, approximate-rank, capture, sparsification, lower-bound, reduction, round64]
lean:
statement_sha: 1a71b14f68f6cd1e
---

## Statement

A *stabilizer span* on $n$ qubits is a subspace $W$ spanned by stabilizer states; $P_W$ is the orthogonal projector onto $W$ and $\mathrm{cap}_W(\psi)=\|P_W\psi\|^2$ for a unit vector $\psi$. Put
$$\varrho(W)=\frac{\dim W}{\mathrm{cap}_W(T^{\otimes n})},\qquad\varrho_n=\min\{\varrho(W):\ W\text{ a stabilizer span on }n\text{ qubits with }\mathrm{cap}_W(T^{\otimes n})>0\}.$$
Then for all $m\ge1$ and $0<\delta<1$:
$$(1-\delta^2)\,\varrho_m\ \le\ \chi_\delta(T^{\otimes m})\ \le\ 2\delta^{-2}\,\varrho_m ,$$
and $\varrho_{n+n'}\le\varrho_n\,\varrho_{n'}$ for all $n,n'\ge1$.

## Description

What it says. Up to the constants $(1-\delta^2)$ and $2\delta^{-2}$, the approximate stabilizer rank of $T^{\otimes m}$ at any constant error is one number, the least ratio of dimension to capture over all stabilizer spans, including spans that are far from $T^{\otimes m}$ (capture $m^{-O(1)}$ or $2^{-\alpha m}$).

Proof. Lower bound: a span of $R=\chi_\delta(T^{\otimes m})$ stabilizer states at distance at most $\delta$ has capture at least $1-\delta^2$ and dimension at most $R$. Upper bound: let $W$ have capture $c>0$ and $g=P_WT^{\otimes m}=\sum_Se_ST_S$ in the magic basis $T_S=Z^ST^{\otimes m}$, so $e_\emptyset=c$ and $\sum_{S\ne\emptyset}|e_S|^2=c-c^2$. The Clifford $C=(X+Y)/\sqrt2$ has $CT=T$, $CZT=-ZT$, so $C^hT_S=(-1)^{\langle h,S\rangle}T_S$. For a subspace $L\le\mathbb F_2^m$ of codimension $d$ and $H=L^\perp$, the average $g_H=2^{-d}\sum_{h\in H}C^hg=\sum_{S\in L}e_ST_S$ lies in $\sum_hC^hW$, a span of $2^d\dim W$ stabilizer states. A uniform $L$ contains a fixed $S\ne\emptyset$ with probability below $2^{-d}$, so some $L$ gives $\|g_H/c-T^{\otimes m}\|^2\le2^{-d}\frac{1-c}c$. Take the least $d$ with $2^d\ge\frac{1-c}{c\delta^2}$ ($d=m$ if that exceeds $m$). Submultiplicativity: $P_{W\otimes W'}=P_W\otimes P_{W'}$.

The upper bound is sparsification in a general form: $W=\mathbb C|+\rangle^{\otimes m}$ gives $O(\xi^m/\delta^2)$, $\xi=1/F=4-2\sqrt2$, $F=\cos^2(\pi/8)$, derandomised by the Clifford symmetries of $T^{\otimes m}$. The factor 2 is the rounding of $|H|$ to a power of two. Any $g\in W$ with $\langle T^{\otimes m},g\rangle\ne0$ works, with its own fidelity in place of $c$.

Also proved in the pointer (Theorem 6.1, Corollary 6.2).

- $1<\varrho_n\le\min(\xi^n,\chi(T^{\otimes n}))$, and $\varrho(W)\ge\lambda_{\min}(G)\,\xi^n$ for the Gram matrix $G$ of a normalised basis of stabilizer states (this one uses the stabilizer fidelity $F^n$ of $T^{\otimes n}$, Bravyi et al. 2019, quoted).
- The rate $\alpha^*=\lim\frac1m\log_2\varrho_m\in[0,\log_2\xi]$ exists and $(1-\delta^2)2^{\alpha^*m}\le\chi_\delta(T^{\otimes m})\le2^{\alpha^*m+o(m)}$ for every fixed $\delta\in(0,1)$.
- No accumulation of error: $\chi_\delta(T^{\otimes(m+m')})\le2\delta^{-2}(1-\delta^2)^{-2}\chi_\delta(T^{\otimes m})\chi_\delta(T^{\otimes m'})$.
- One span $W$ on $n_0$ qubits gives $\chi_\delta(T^{\otimes kn_0})\le2\delta^{-2}\varrho(W)^k$.
- Capture form of the goal: for fixed $\delta$ and $\beta$, $\chi_\delta(T^{\otimes m})=\Omega(m^\beta)$ if and only if $\mathrm{cap}_W(T^{\otimes m})=O(\dim W\cdot m^{-\beta})$ for every stabilizer span. The fixed-error goal [[S41800]] is $\mathrm{cap}_W(T^{\otimes m})\le\dim W\cdot m^{-2-\epsilon}$.

Reduction fields. A positive answer to [[S41673]] is $\varrho_n=\xi^n$ for all $n$; the lower bound then gives $\chi(T^{\otimes m})\ge\chi_\delta(T^{\otimes m})\ge(1-\delta^2)\xi^m$, hence the fixed-error goal [[S41800]], the exact result [[S0023]] and [[S41583]]. The explicit exact exponent under this hypothesis is recorded in [[S41812]].

Limits. No lower bound beyond the literature is proved here; every span analysed in the pointer has $\varrho(W)\ge\xi^n$ (Section 7). Error reduction ([[S41581]]) moved the problem to error $2^{-Bm}$, this card moves it to small capture; both are equivalent to the constant-error problem.

## Evidence

`attacks/round64-spectral-point/13-adversary.md`, Section 6 (Theorem 6.1, Corollary 6.2). Hand checks in the referee report: $\varrho_1=\xi$; $m=2$, $W=\mathbb C|{+}{+}\rangle$, $d=1$.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/13-adversary.md` (round 64, wave 2, proposed id kept). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim A1: Correct. Cosmetic fix applied in the Statement: the minimum is over spans of positive capture. Novelty unchecked.
- 2026-11-26 `assumes`/`concludes` added by the ledger editor: the lower bound at $\varrho_n=\xi^n$ is the implication from [[S41673]] to [[S0023]].
- 2026-11-27 Added [[S41800]] as the explicit fixed-error conclusion of this reduction.
