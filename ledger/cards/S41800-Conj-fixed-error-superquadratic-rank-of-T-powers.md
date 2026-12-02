---
id: S41800
aliases: [S41800]
kind: conjecture
title: Superquadratic stabilizer rank of T powers at fixed error
status: stated
priority: goal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001, S0040]
related: [S0023, S4552, S41570, S41575, S41583, S41671, S41673, S41811]
tags: [T-state, approximate-rank, lower-bound, goal]
statement_sha: 8f1afd60cd4a0c85
---

## Statement

There are constants $0<\delta<1$ and $\epsilon>0$ such that $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all sufficiently large $n$.

## Description

This is the fixed-error question originally posed in [[S0023]]. The exponential theorem [[S41570]] concerns exact decompositions. At fixed Euclidean error the ledger records $\chi_\delta(T^{\otimes n})=\Omega_\delta(n^2/\log n)$ ([[S4552]]). The reductions from a robust spectral gap ([[S41576]]), robust Dicke rank ([[S41582]]), tiny-error exponential rank ([[S41584]]), subspace capture ([[S41671]]) and rank–extent control ([[S41811]]) all reach this goal.

## Evidence

`attacks/round64-spectral-point/00-brief.md` states the fixed-error goal.

## Attempts

- 2026-11-26 `attacks/round64-spectral-point/02-approximate-rank.md` **reduced**: tried to make the Liu–Zhou bound robust for $\chi_\delta$ at constant $\delta$; no proof, the approximate form is reduced to a robust gap of the spectral point on $\delta$-balls around $\Psi^{\otimes N}$ ([[S41575]]) via [[S41576]], with the $\delta$-preserving transfer [[S41577]]; the marginal-entropy route to robustness is barred ([[S41578]]), and exact rank alone controls $\chi_\delta$ only for $\delta<2^{-n(r+1)}$ ([[S41579]]).
- 2026-11-26 `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md` **reduced**: attacked the approximate form at constant $\delta$; distillation run as an instrument gives error reduction $\chi_{O(\delta n^{-\ell})}(T^{\otimes m})\le2\chi_\delta(T^{\otimes15^\ell m})$ ([[S41581]]), so the approximate form is equivalent to the same bound at $\delta=n^{-C}$, follows from [[S0046]] ([[S41582]]), and is reduced to an exponential bound at exponentially small error, TE [[S41583]], via [[S41584]]; exactness plus integrality certifies only rank $O(m/\log m)$ there ([[S41585]]).
- 2026-11-26 `attacks/round64-spectral-point/11-rank-reducing-instruments.md` **barrier**: aimed at $\chi_\delta(T^{\otimes15k})\ge g\,\chi_{\delta'}(T^{\otimes k})$ with $g>1$ by killing or merging terms in a branch of the 15-qubit distillation instrument; all branches are one stabilizer map composed with Clifford symmetries of $T^{\otimes n}$ ([[S41620]]), and random families of $r\le2^{k/2}$ stabilizer states lose at most $30\log_2n+32$ terms and merge none in any branch, at most $18n$ under any stabilizer map, so term counting must use the relation $\sum_ic_is_i\approx T^{\otimes n}$ ([[S41624]]).
  The coefficient-weighted form $\chi_{\delta'}(T^{\otimes k})\le8\delta_2^{-2}(\sum_ia_i^{2/3})^3$ is proved ([[S41627]]) and gives no gain: $\sum_ia_i\ge1-\delta$ and nothing forces uneven code amplitudes (rank-extent wall).
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **reduced**: adversary search for few-term approximations of $T^{\otimes m}$ at constant error; approximate rank equals the capture-normalised rank $\varrho_m=\min_W\dim W/\mathrm{cap}_W$ up to the factors $(1-\delta^2)$ and $2\delta^{-2}$, so the approximate form is $\mathrm{cap}_W(T^{\otimes m})\le\dim W\cdot m^{-2-\epsilon}$ for all stabilizer spans and follows from subadditive capture SA$_T$ ([[S41673]]) via [[S41671]].
  No superadditive span and no construction below the sparsification exponent $\log_2\xi$ was found (product dictionary [[S41670]], plane vectors [[S41660]]); the Gram-conditioning route to the goal is refuted ([[S41668]]).
- 2026-12-02 `attacks/auto-S41800-literature-watch/05-linear-rank-barrier.md` **barrier**: tried to port the flattening certificate that gives exponential fixed-error bounds for Gaussian rank (Wei, Wu, Liu, Liu, arXiv:2610.02172); the robust half ports ([[S42000]]: orthonormal images and rank at most $C$ on stabilizer states give $\chi_\delta\ge(1-\delta^2)D/C$), but every linear map into matrices has rank at least $(1+2^{-n})R/2$ on some stabilizer state ([[S42002]], and [[S42001]] for orthogonal unitaries), because stabilizer states are a 2-design, so no linear rank method certifies more than rank $2$. Left open: maps that are not linear in the state. (A linear reduction followed by a flattening is linear, so it is covered.)
- 2026-12-02 `attacks/auto-S41800-literature-watch/08-degree-k-note.md` **stalled**: flattenings of $\psi^{\otimes k}$, the first rank method not closed by [[S42002]]; the free set becomes the symmetrised products of $k$ stabilizer states, the 2-design average acquires $2^k$ marginals across the copies that scaling does not control, and two candidate degree-2 maps (the rearrangement $[\psi(x)\psi(x\oplus a)]$ and the Pauli expansion of $\psi\psi^\dagger$) have full rank on cross terms between different stabilizer states. No certificate and no barrier.
- 2026-12-02 `attacks/auto-S42005-bilinear-rank-methods/01-barrier.md` **barrier**: degree-$k$ rank methods, as a possible route after [[S42002]]; applying [[S42002]] one slot at a time gives $R_k<2^kC_k$ for every $k$-linear map ([[S42006]]), so the count $\chi^k\ge R_k/C_k$ certifies at most rank $2$ for every $k$, and maps linear in $\psi\psi^\dagger$ are covered too. Only the symmetric count is left, and it can certify at most about rank $k+1$ ([[S42007]]).
- 2026-12-02 `attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md` **reduced**: sharpened the tiny-error route of [[S41584]]; with [[S41581]] a square-root rate $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{C\sqrt k}$ with $C>2\sqrt{2A\log_215}$ (WTE, [[S42080]]) already gives the goal ([[S42081]]), and the converse [[S42082]] shows this is the exact counterpart of polynomial rank at constant error, so the threshold cannot be lowered through [[S41581]]. Known bounds give no positive square-root rate.
- 2026-12-02 `attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md` **reduced**: a pattern-refined certificate outside [[S42002]] and [[S42006]]: forms of degree at most $d$ along every stabilizer direction (fat points of order $k-d$ at the stabilizer points) vanish on all spans of fewer than $k/d$ stabilizer states, robustly at error below $k^{-1/2}$ ([[S42200]]), with no constant ceiling ([[S42204]]); the goal follows from Conjecture DD, a polynomial lower bound on the distance from $(T^{\otimes n})^{\otimes k}$ to the inverse system $J_{k,d}$ at $k=n^C$, $d=k/n^{2+\epsilon}$ ([[S42202]], via [[S42203]]). Broke at lower-bounding that distance; a spectral gap of the Clifford-twirled frame would suffice ([[S42205]], [[S42206]]).
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **reduced**: weakened the hypothesis of the directional-degree route; running [[S41581]] at depth growing like $\log m$, a distance $e^{-c(\ln m)^2}$ from $J_{k,d}$ at $k/d\ge m^\gamma$, $k\le e^{C'(\ln m)^2}$, $c+C'/2<(\gamma-2)(\gamma+2)/(8\ln15)$, suffices (Conjecture DD-qp [[S42207]], via [[S42208]]). Witness constructions broke: products certify at most 2 ([[S42209]]), forms built from vanishing forms at most $5/4$ ([[S42210]]).

## History

- 2026-11-27 Split the fixed-error question from the settled exact assertion of [[S0023]]. The four Round 64 entries above retain their original dates and sources.
