---
id: S0351
aliases: [S0351]
kind: conjecture
title: c*_3 > 0: the third Dicke layer has cubic rank, chi(D^n_3) = Omega(n^3)
status: stated
priority: parked
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309]
related: [S0338, S0312, S0313, S0023, S0045]
proofs: []
referees: []
superseded_by:
tags: [Dicke, layer-constant, open, lower-bound]
statement_sha: 140e4dc28372e70b
---

## Statement

$c^*_3>0$, that is, $\chi(D^n_3)=\Omega(n^3)$.

## Description

The case $k=3$ of Note 6d, Problem 4 ($c^*_k>0$ for $k\ge2$); the two forms are equivalent by [[S0309]]. It is the lowest layer at which positivity of the layer constant is superquadratic: it gives the goal [[S0023]] in one step ([[S0352]]), with exponent $3$. It implies $c^*_2>0$ ([[S0338]]) by [[S0353]], so the second layer is a necessary first case. Known: $0\le c^*_3\le1/12$ ([[S0312]]), the lower bound for $\chi(D^n_3)$ only linear ([[S0311]]). No route specific to $k=3$ is recorded; the obstruction notes [[S0340]], [[S0341]], [[S0343]], [[S0346]] apply already at $k=2$. It also gives Farrokh's working goal [[S0045]] with exponent $3$, since $\chi(D^n_5)\ge\chi(D^{n-2}_3)$ by slice monotonicity ([[S0314]]); that implication has no reduction card.

## Evidence

`writeup/series/06d_layer_constants.tex` (Problem 4).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md` **reduced**: [[S40920]] proves Mod-r Vector-Valued Point-Rank unconditionally at alpha = 4/3 (r + |S_F| >= d^(4/3-o(1))), [[S41081]] isolates the continuous-norm and R^3 code-merging barriers above 4/3, and [[S40927]] reduces beating n^(32/25) (at alpha > 32/21), beating n^(4/3) (at alpha > 4/3), reaching n^(2-(4/5)^(k-1)-o(1)) (at alpha = 2), and settling [[S0622]]/[[S0023]] (at alpha > 2) to Conj MVPR(alpha) ([[S40926]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md` **partial**: [[S41203]] unconditionally breaks N^(4/3) up to N^(3/2)/log N for general arbitrarily entangled W_m^(x)J tensor T^(x)n and W_m^(x)J tensor D^n_(floor(n/4)) via fidelity-driven MVPR ([[S41201]]), and [[S41205]] extends [[S40927]] to multi-block MVPR(alpha) (giving general entangled W-tower rank m^(alpha(1+theta)-delta) and Dicke rank n^(alpha-delta) at k = Theta(sqrt n) for all alpha > 4/3); fixed-layer Dicke D^n_3 beyond n^(32/25) still needs MVPR(alpha) in the r >> d, L_Psi << d regime.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md` **partial**: Direct Gilbert-Varshamov Shell-E_infinity + Perturbed Code-Capture proves unconditional constant-delta approximate and exact pure-Dicke rank chi_delta(D^N_k) >= c_delta N k_* log2(2N/k_*)/log2(2N) ([[S41443]]), hitting Omega(N^(1+beta)) with zero log loss across beta in [1/3, 1) (beating S40447, S2442, and S41320) and giving the first superlinear chi_delta(D^N_k) down to k_* = Theta_delta(log N), while fixed k = O(1) stays linear in N under code-capture splitting.

## History

- 2026-10-03 card created so that the layer-constant route to the goal is in the ledger.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
