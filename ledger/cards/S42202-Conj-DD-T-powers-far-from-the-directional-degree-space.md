---
id: S42202
aliases: [S42202]
kind: conjecture
title: Conj DD - for k = n^C and d = k / n^(2+eps), the k-th power of T^n is at distance at least n^(-l) from J_(k,d)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42007-symmetric-rank-methods
uses: [S0001, S42200]
assumes: []
concludes: []
related: [S41800, S42204, S42205]
proofs: []
referees: []
superseded_by:
tags: [T-state, approximate-rank, polynomial-method, fat-points, open]
lean:
statement_sha: d42f9f4b47d90c35
---

## Statement

There are constants $C,\epsilon,\ell>0$ such that for all sufficiently large $n$, with $k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$ and $J_{k,d}$ as in [[S42200]],
$$\mathrm{dist}\big((T^{\otimes n})^{\otimes k},\ J_{k,d}\big)\ \ge\ n^{-\ell}.$$

## Description

What it says. The $k$-th tensor power of $T^{\otimes n}$ keeps a polynomially large component orthogonal to the span of symmetric products that contain some stabilizer state $d+1$ times. Equivalently: some form of unit Bombieri norm, of degree at most $d$ along every stabilizer direction, takes a value at least $n^{-\ell}$ at $T^{\otimes n}$.

Why it matters. With [[S42200]] it gives $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ at $\delta$ polynomially small, and [[S41581]] carries that to fixed error: DD implies the goal [[S41800]] ([[S42203]]). The method it uses is not a uniform-count rank method and has no constant ceiling ([[S42204]]).

What is known. Nothing obvious puts $(T^{\otimes n})^{\otimes k}$ in or near $J_{k,d}$ at polynomial $k$: expansions in orthonormal stabilizer bases give only upper bounds of order $\binom k{d+1}\sum_ip_i^{d+1}$ on the component inside $J$, which is negligible; product structure gives no obstruction (`03-directional-degree.md`, Section 3.2). A sufficient spectral condition is DD' ([[S42205]], via [[S42206]]). The distance is a signed sum over the Clifford commutant of $n$-th powers of one-qubit quantities (Section 3.5 there), with coefficients nobody has controlled.

## Evidence

`attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md`, Sections 3 and 5.

## Attempts

- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **partial**: error budget of [[S41581]] at depth $\ell\approx b\ln m/\ln15$; DD weakens to quasi-polynomially small distance $e^{-c(\ln m)^2}$ below an explicit threshold (Conjecture DD-qp [[S42207]], reduction [[S42208]]); stops at $e^{-\omega(\log^2m)}$.
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **barrier**: product witnesses $\prod_i\langle h_i|x\rangle$ and products of bounded-degree forms; Paley-Zygmund on the stabilizer 2-design gives $k/d<2\bar e$, so they certify at most 2 ([[S42209]]).
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **barrier**: witnesses built from forms vanishing on the stabilizer states (the sextics of [[S42201]], products, contractions); $k/d>5/4$ forces $f\notin I_S^{k-d}$ ([[S42210]]); the sextic alone gives distance $\ge\frac12\sqrt{2-2(5/8)^n}$ at ratio $6/5$ ([[S42211]]).
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **stalled**: symmetrisation over the Clifford symmetry group of $T^{\otimes n}$ (free, only restricts to equivariant forms), stabilizer-map pullbacks (value costs $c^k$), tensor products across qubit cuts (ratio divided by Schmidt rank); no explicit family with $k/d$ superlinear in $n$.
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **stalled**: refuting DD by orthogonal stabilizer-span decompositions ([[S42212]]) or border-rank effects; decompositions refute DD only where the rank bound itself fails; the remaining loophole is a fat-point frame gap $\lambda_{k,d}\le2^{-\Omega(nd)}$ ([[S42205]]).
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/README.md` **stalled**: exact spectrum of the fat-point frame at $n\le2$, $k\le22$ (numerical, not carded): $\lambda_{k,d}\in[0.25,0.99]$ on every proper $J$; $T^{\otimes2k}\in J_{k,d}$ already at $k/d\approx1.4$; sizes too small to test DD.

## History

- 2026-12-02 stated by agent E (pull request 19).
