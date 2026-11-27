---
id: S0622
aliases: [S0622]
kind: conjecture
title: Conj - some fixed Dicke layer k has exact chi(D^n_k) >= n^(2+eps)
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S0045, S0023, S0303, S0351, S0623]
proofs: []
referees: []
superseded_by:
tags: [Dicke, exact, lower-bound, open, general-k]
lean:
statement_sha: 107ee1c8a190261e
---

## Statement

There are an integer $k\ge3$ and $\epsilon>0$ such that $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank).

## Description

The layer-free form of the working goal [[S0045]] (which is the case $k=5$). It is what the general-$k$ reductions of round 29 conclude: the exchange route may now pick the layer, and a depth law of exponent $\theta$ for $0/1$ targets works at any $k>2/(1-2\theta)$ ([[S0626]], [[S0628]]). It implies the goal [[S0023]] by [[S0623]] (instance of [[S0303]]). [[S0045]] implies it; it is implied by $c^\ast_k>0$ for some $k\ge3$ ([[S0352]], [[S0351]]).

## Evidence

`attacks/round29-depth/01-general-k.md` §3, §4.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md` **partial**: simultaneous multi-block closure reaches chi(D^n_k) >= n^(4/3-o(1)) with an absolute constant for 10 log2(2n) <= k <= n/3 ([[S40404]]), and junk-aware local closure reduces beating 6/5 and 32/25 to bounded junk excess ([[S40600]], [[S40601]]), while single-annulus forcing hits the N^(4/3) global ceiling ([[S40604]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: coordinate-support local closure ([[S40800]]) pins any m^(6/5+eps) (resp. m^(32/25+eps)) decomposition to average block-A coordinate support >= m^(1-5eps-o(1)) and reduces beating 6/5 and 32/25 to SC(eta) ([[S40803]], [[S40804]], fixing [[S40410]]'s S0319 calibration conflict [[S40802]](b)); random restriction ([[S40686]]) forces unconditional m^(4/15-o(1)) single-halving drops ([[S40801]](a)), while multi-move epochs hit the exact m^(6/5) rate and slice closure hits the Z_S primal-dual barrier ([[S40801]](b)).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md` **reduced**: [[S40920]] proves Mod-r Vector-Valued Point-Rank unconditionally at alpha = 4/3 (r + |S_F| >= d^(4/3-o(1))), [[S41081]] isolates the continuous-norm and R^3 code-merging barriers above 4/3, and [[S40927]] reduces beating n^(32/25) (at alpha > 32/21), beating n^(4/3) (at alpha > 4/3), reaching n^(2-(4/5)^(k-1)-o(1)) (at alpha = 2), and settling [[S0622]]/[[S0023]] (at alpha > 2) to Conj MVPR(alpha) ([[S40926]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md` **partial**: [[S41203]] unconditionally breaks N^(4/3) up to N^(3/2)/log N for general arbitrarily entangled W_m^(x)J tensor T^(x)n and W_m^(x)J tensor D^n_(floor(n/4)) via fidelity-driven MVPR ([[S41201]]), and [[S41205]] extends [[S40927]] to multi-block MVPR(alpha) (giving general entangled W-tower rank m^(alpha(1+theta)-delta) and Dicke rank n^(alpha-delta) at k = Theta(sqrt n) for all alpha > 4/3); fixed-layer Dicke D^n_3 beyond n^(32/25) still needs MVPR(alpha) in the r >> d, L_Psi << d regime.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md` **partial**: exact evaluation $\Psi_2(D^n_k)=(C_k+o(1))n^{-2k}$ at fixed $k$ ([[S41404]](4b)) shows `S41166` (`SRE_\gamma`) cannot settle fixed-layer `S0622` (yielding only $(\log n)^{1/\gamma}$), though `S41166` yields superquadratic $\chi(D^n_k)=\Omega(n^{1/\gamma})\gg n^2$ for all linear layers (including $k=\lfloor n/2\rfloor$) and sublinear $k\log(n/k)\gg n^{2\gamma}$ ([[S41481]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md` **partial**: Direct Gilbert-Varshamov Shell-E_infinity + Perturbed Code-Capture proves unconditional constant-delta approximate and exact pure-Dicke rank chi_delta(D^N_k) >= c_delta N k_* log2(2N/k_*)/log2(2N) ([[S41443]]), hitting Omega(N^(1+beta)) with zero log loss across beta in [1/3, 1) (beating S40447, S2442, and S41320) and giving the first superlinear chi_delta(D^N_k) down to k_* = Theta_delta(log N), while fixed k = O(1) stays linear in N under code-capture splitting.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
