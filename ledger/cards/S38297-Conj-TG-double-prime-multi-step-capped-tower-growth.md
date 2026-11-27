---
id: S38297
aliases: [S38297]
kind: conjecture
title: Conj TG'' - multi-step capped tower growth - r_(j+l) >= min((1+delta) r_j, m^(2+eps)) with l = ceil(m^theta), theta < eps/2; weaker than TG' (S38190), still implies the goal (S38298)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38298, S38299, S38300, S38190, S38296, S38294, S38018, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, layer-induction, cross-height, open]
lean:
statement_sha: f141ddfebae2040e
---

## Statement

There are $\delta>0$, $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$ and $m_0$ such that for every integer $m\ge m_0$, with $\ell=\lceil m^\theta\rceil$ and $s=\lceil\frac{3\log_2m}{\log_2(1+\delta)}\rceil$, and every integer $j$ with $1\le j\le\ell s$,
$$\chi\big(W_m^{\otimes(j+\ell)}\big)\ \ge\ \min\Big\{(1+\delta)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\}.$$

## Description

TG$'$ ([[S38190]]) asks a factor $1+\delta$ per added block; TG$''$ allows $m^\theta$ blocks per factor, and still implies [[S0023]] because the resulting height $O(m^\theta\log m)$ stays below $m^{\eta}$, $\eta<\frac\epsilon2$, of the height lemma [[S38018]] ([[S38298]]). TG$'$ implies TG$''$ with $\theta=0$ ([[S38298]]). Known part ([[S38296]]): the inequality holds, with factor $2$, whenever $\chi(W_m^{\otimes j})\le(m^{2+\theta})^{2/3}2^{-C\sqrt{\log m}}$; **open window $[m^{4/3+2\theta/3-o(1)},m^{2+\epsilon})$**, whose bottom is at most $m^{4/3+\epsilon/3}$. A per-step sufficient form is the polynomial-gain law [[S38299]].

Restatement check. (1) Weaker than TG$'$ for $\theta>0$; equal to it up to the height range at $\theta=0$. (2) Not implied by the relations listed in [[S38294]]: that profile violates TG$''$ for $\theta<\frac{3\kappa}2$. (3) At the top of the window a gain $\delta m^{2+\epsilon}$ is needed over $m^\theta$ blocks, i.e. more than $m^{2+\epsilon/2}$ per block, beyond the $O(m^2)$ per block of certified cluster descents (round 57, `cards-06/S37853`) and of flattenings ([[S38295]]). (4) False in the world where [[S0023]] fails (contrapositive of [[S38298]]). (5) Consistent with all known upper bounds (products multiply by about $m/2$ per block).

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.6 and §2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md` **partial**: simultaneous J-block sign-free closure proves chi(W_m^(x)J) >= (Jm)^(4/3-o(1)) for J >= 10 log2(2m) ([[S40404]]), shrinking the open window at l = ceil(m^theta) (theta > 0) from [m^(4/3+2theta/3-o(1)), m^(2+eps)) to [m^(4/3+4theta/3-o(1)), m^(2+eps)) and refuting [[S38471]], but hits the N^(4/3) total-qubit ceiling ([[S40604]]) short of m^(2+eps).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **partial**: multi-block closure on union_j Y_(B_j) ([[S40522]], [[S40523]]) proves doubling up to (ell m)^(4/3 - o(1)), shrinking the open window from [m^(4/3+2theta/3-o(1)), m^(2+eps)) to [m^(4/3+4theta/3-o(1)), m^(2+eps)) and refuting [[S38471]], but hits the total-qubit ceiling [[S40524]] before closing theta < eps/2.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: multi-block fat-kernel extraction ([[S40683]], [[S40684]]) breaks m^2 for linear absorption on W_m^(x)J tensor Q up to c(delta) (Jm)^2 / log2(2Jm) (reaching m^(2+2theta)/log m at J = ceil(m^theta)), and [[S40681]] proves single-step polynomial growth up to g << m^2/sqrt(log m) for all C|R-product / bounded-Schmidt-rank decompositions; low-dimensional entangled bases Psi = W_m^(x)j in [m^(4/3+4theta/3-o(1)), m^(2+eps)) remain open.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md` **partial**: directional-diversity rigidity ([[S40727]]) rules out every multi-block stall with D_B^avg <= ell m / 4300 non-NORM-BASED at all ranks K (including above m^(2+eps)) and raises the NORM-BASED doubling threshold of [[S40523]] from (ell m)^(4/3) continuously to (ell m)^(4/(3-2alpha)) under D_B^* <= K^(1-alpha), while high-diversity stalls with D_B^* >= (ell m)^2 K^(-1/2-o(1)) remain open and consistent with [[S40840]].
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md` **partial**: Multi-Block Robust Shell-E_infinity ([[S40923]], [[S41080]]) shatters [[S40681]]'s m^2 wall for fully-product W-towers up to Omega_delta(m^(4-delta)/log m) at height O_delta(m) (and Omega(m^(2+2theta-delta)/log m) at height O_delta(m^theta)), and crosses m^2 even on a SINGLE bipartite cut W_m^(x)J tensor W_m^(x)J for J = floor(m^theta), theta > 2/5 (reaching m^(8/3-o(1)) at J = floor(m/16)); general entangled decompositions stall at the Mod-r Vector-Valued Point-Rank threshold alpha = 4/3 ([[S40920]], [[S41081]], [[S40926]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md` **partial**: [[S41042]] upgrades non-NORM-BASED directional rigidity at all ranks K to zero-intersection average-component rigidity kappa_bar_B^(0),avg(T; M_i) > ell m / 19200 (forcing non-NORM-BASED quadratic diversity Omega((ell m)^2 / rho) for connected/low-component stalls and fixing raw D_B^avg product calibration), while [[S40964]] proves every MST-certified R5 descent caps at floor((n_0+1)^2/4) m_max even at Lambda(K) = 1.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md` **partial**: [[S41123]] upgrades [[S41042]](d) non-NORM-BASED at all ranks K (including above m^(2+eps)) to true non-MST common-Pauli covering rigidity C_bar_cp^(0),avg(T; P_i) > ell m / 19200 (killing [[S40964]](b)-type common-Pauli-clustered stalls), while [[S41122]](b) proves closure axioms alone (even non-MST at Lambda = 1) cap single-Pauli descents at O(N^2), strictly below [[S38018]].
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md` **partial**: Multi-block MVPR(alpha) transfer ([[S41205]]) shows any MVPR(alpha) with alpha > 4/3 shatters m^2 for general entangled W_m^(x)H (reaching m^(2 alpha - delta) at H = O(m)), while [[S41321]](d) shows feeding S39060's approximate-rank bound chi_delta(W_m^(x)J) = Omega~(J^2) into MVPR_delta(alpha) ties N^(4/3) at alpha = 2 and requires either alpha > 2 or a superlinear chi_delta(W_m^(x)J) >= (Jm)^(1+eps) input.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md` **barrier**: [[S41361]](d.2) shows [[S41122]](b)'s unit-step (Lambda = 1) closure ensemble satisfies C_bar_cp(X; P) >= K/(4N) for all P <= N - 1, matching [[S41123]](b.3)'s Omega(N) covering threshold at K = Theta(N^2) so closure axioms alone cannot trigger [[S41123]](b.3) above N^2.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md` **partial**: [[S41444]] unconditionally proves constant-delta approximate and exact uniform W-tower bounds shattering N^(4/3) across m^(1/2) <= H <= m^2 and reaching chi_delta(W_m^(x)(m/8)) = Omega(N^(3/2)) = Omega(m^3) with zero log loss (also settling S41321(d.2)'s superlinear chi_delta threshold with eps=1/2); crossing total-qubit N^2 still hits S2300's d^2/log d ceiling.

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
