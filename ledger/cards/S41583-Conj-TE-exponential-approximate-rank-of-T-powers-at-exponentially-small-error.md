---
id: S41583
aliases: [S41583]
kind: conjecture
title: Conj TE - tiny-error exponential bound - chi_(2^(-Bm))(T^m) >= 2^(c' m) for some constants B and c' > 0
status: deprecated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040]
related: [S0023, S41570, S41575, S41579, S41581, S41585, S47908, S47914]
proofs: []
referees: []
superseded_by: S47914
tags: [T-state, lower-bound, approximate-rank, round64]
lean:
statement_sha: 5ba61eafff0b1413
---

## Statement

There are constants $B>0$ and $c'>0$ such that $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$. Equivalently: every span of fewer than $2^{c'm}$ stabilizer states on $m$ qubits is at distance greater than $2^{-Bm}$ from $T^{\otimes m}$.

## Description

Much weaker than an exponential bound at constant error ([[S41575]] and its consequence): $B$ may be as large as one likes. Much stronger than what exactness gives: with $c_T>0$ ([[S41570]]), [[S41579]] and [[S41585]] give distance $2^{-O(R\log R)}$ from a span of $R$ states, which at $R=2^{c'm}$ is doubly exponentially small.

Why it matters: by error reduction it implies $\chi_\delta(T^{\otimes n})\ge n^K$ for every $K$ at constant $\delta$ ([[S41584]]), hence the approximate form of [[S0023]].

Reformulations (pointer, Section 4). For $B>\frac12$ the hypothesis on an approximant $g=\sum_{i\le R}c_is_i$ is pointwise: $g(x)=\zeta^{|x|}(1+\varepsilon_x)$ with $|\varepsilon_x|\le2^{-(B-1/2)m}$. Dually, TE holds if every family of $R<2^{c'm}$ stabilizer functions whose span misses $\zeta^{|x|}$ has an integer dual certificate of $\ell_1$-norm $2^{O(m)}$: a $\lambda\in\mathbb Z[i]^{\mathbb F_2^m}$ killing the family and not $\zeta^{|x|}$ ([[S41585]]). Equivalently the relation lattice of the point vectors $v_x=(s_i(x))_i$ is generated over $\mathbb Q$ by relations of norm $2^{O(m)}$, at least in the directions that detect the weight mod 8.

Status of evidence: none either way. The contrapositive of [[S41581]] says that a polynomial approximate rank at constant $\delta$ would refute TE for every $B$ and $c'$.

## Evidence

`attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`, Sections 3.3 and 4.

## Attempts

- 2026-11-26 `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md` **partial**: exactness plus integrality gives the gap $(R+1)^{-2}R^{-R}$ in sup norm for $R$ terms ([[S41585]]), which certifies only $R=O(m/\log m)$ at error $2^{-Bm}$; entrywise powers, symmetrisation over the Clifford symmetries of $T$ and coefficient-height arguments do not improve the precision needed per term.
- 2026-11-26 `attacks/round64-spectral-point/10-short-relations.md` **partial**: relations that are tensor products of single-qubit stabilizer functionals (random, union bound) prove TE with exact non-membership for small-support, low diagonal-free phase rank (at most $0.415m$), locally stabilized and many-factor classes ([[S41600]]); in general Siegel-Bombieri-Vaaler makes all but $R/(2\beta)$ dimensions of the relation lattice short, so near membership is exact membership in the short-relation closure $\widetilde W_\beta$ ([[S41604]]).
  Whether $\tau_m\notin\widetilde W_\beta$ for $R<2^{c'm}$ was not decided; pigeonhole on small point sets and the relation module of a $V_J$-invariant span gave nothing.
- 2026-11-26 `attacks/round64-spectral-point/10-short-relations.md` **barrier**: bounding the last successive minimum of the relation lattice, or one stabilizer functional with a union bound over all stabilizer functions: the growth gadget on 2-flats gives $R=O(m)$ stabilizer functions with a relation direction of norm $3^{\Omega(R)}$ ([[S41605]]) and, at $R=2^d-1$, a span that misses $\tau_d$ by $3^{-R/8}$ ([[S41606]]), so non-membership alone gives nothing and the hypothesis $R<2^{c'm}$ must be used.
  Every distribution on single stabilizer functionals leaves some stabilizer function alive with probability at least $e^{-1}$ (pointer, Proposition 4.2, refereed, not carded).
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **partial**: robust regularisation of stabilizer rank: TE is $\tilde\chi^\flat(T)>1$, postselection amplitude and the subsequence of $N$ cost only $B$ ([[S41647]]); by Zariski closedness of the sublevel sets TE is equivalent to $\mathrm{TR}_\chi$ at any single state and follows from the tiny-radius spectral gap at any single tensor ([[S41658]]); truncation around a stabilizer state bounds the admissible $(B,\rho)$ ([[S41651]]).
  No witness is easier than another for the existence of $B$, nothing decides $\tilde\chi^\flat>1$, and no use of the low stabilizer rank of the approximant was found.
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **barrier**: adversary search for approximants of rank $2^{o(m)}$, which would refute TE: combinations of the product states with factors $|+\rangle,|{+i}\rangle$ need $(1-\delta^2)\xi^m$ terms ([[S41670]]), near misses through the plane $\mathrm{span}(T^{\otimes m},(ZT)^{\otimes m})$ cost half the exact rank ([[S41660]]), and symmetric constructions and independent sampling stay at $\xi^m$; no approximant found.
  On the proving side the Gram-conditioning lead PC$_\gamma$ is refuted ([[S41668]]), and the necessary conditions N1 to N5 on an approximant (pointer, Section 3, refereed, not carded) are consistent with polynomial rank as far as checked.
- 2026-12-02 `attacks/auto-S41583-oai26-price-robustness/README.md` **stalled**: tried to get $\mathrm{TR}_\phi$ (hence TE by [[S41658]]) from how the OAI26 preprint builds the Euclidean-price spectral point; every point there comes from Strassen duality (strict spectral comparison, prescribed targets, ultralimits), and the strict-gap tensor of [[S41566]] comes from a contradiction, so the construction constrains no value at a neighbour of $\Psi^{\otimes N}$. A gap above $2^j$ on $V_j$ can never be certified by restricting to EPR and GHZ networks (stabilizer cap [[S41568]]).
- 2026-12-02 `attacks/auto-S41583-oai26-price-robustness/README.md` **stalled**: robustness at exponential radius of the EPR-constrained maximum $F_E$ (an asymptotic network rank) at unit tensors; this is the asymptotic subrank of neighbours of $\langle r\rangle^{\otimes N}$, where no torus degeneration returns to the unit tensor and exact restrictions recover only a $D\times D\times2$ diagonal slice. Not decided.
- 2026-12-02 `attacks/auto-S41583-oai26-price-robustness/README.md` **stalled**: Galois norm of the Gram determinant over $\mathbb Q(\sqrt2)$ with the integral span lattice $\Lambda_W$ gives $d(T^{\otimes n},W)\,d((ZT)^{\otimes n},W)\ge2^{-n}/\det\Lambda_W$; this beats [[S41579]] only for spans whose saturated lattice has covolume $2^{O(n)}$, and the covolume is $2^{\Theta(nR)}$ for spans of large supports. Union bounds over spans fail for the same count ($2^{\Theta(N^2)}$ stabilizer states against radius $2^{-BN}$).

## History

- 2026-11-26 created as the reduced target for the approximate goal.
- 2026-12-14 settled: true, by [[S47914]] (rate $0.01455$ at error $o(2^{-0.0254375m}/m)$), which is [[S47908]], refereed twice with both referees confirming that this card follows, combined with the import [[S47912]] from the preprint *Arithmetic tensor geometry*, whose proof is unchecked here. Closed with [[S41800]] at the owner's request. Reductions assume this card ([[S41584]], [[S42083]]), so it stays a conjecture card for the builder and, as for [[S41810]], is closed as `deprecated` with `superseded_by: S47914`: it is settled, not withdrawn.
