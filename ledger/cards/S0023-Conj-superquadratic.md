---
id: S0023
aliases: [S0023]
kind: theorem
title: Superquadratic exact stabilizer rank of T powers
status: refereed
priority: normal
date: 2026-09-05
round: attacks/00-brief.md
uses: [S0001, S41570, S41571]
related: [S0006, S0045, S0354, S41800, S41810]
tags: [T-state, lower-bound, exact]
proofs: [attacks/round65-exponent/liu-zhou-source-check.md, "https://hexagonmath.org/pdf/2611.01073v1"]
referees: [attacks/auto-S0023-referee-exact-superquadratic/referees.md#01-referee-s0023]
statement_sha: 30c19d5756a6b82a
---

## Statement

There is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank); the approximate version asks the same for $\chi_\delta(T^{\otimes n})$ at some fixed $\delta>0$.

## Description

The original exact-rank goal follows from Liu–Zhou’s exponential theorem [[S41570]]. For every fixed $\epsilon>0$ and sufficiently large $n$, $c_T n\ge (2+\epsilon)\log_2 n$, so [[S41571]] yields the stated power bound. The second clause of the sealed Statement describes a separate question. Its open goal is [[S41800]]. The goal for the numerical exact exponent is [[S41810]].

## Evidence

[Liu and Zhou, Theorem 1](https://hexagonmath.org/pdf/2611.01073v1). The comparison with the three cited spectral-geometry results is in `attacks/round65-exponent/liu-zhou-source-check.md`.

`attacks/00-brief.md`, `LITERATURE.md`.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md` **reduced**: reduced exact [[S0023]] in one line (via $\Psi_2(T^{\otimes n}) = (3/4)^n$) to the degree-4 Clifford-invariant stabilizer Renyi-2 / Gowers-$U^3$ conjecture [[S41166]] ([[S41167]]), which bypasses `AND_n` / [[S39404]], [[S40885]], and [[S41001]](1).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md` **partial**: direct $\Psi_4$ Hölder DP without `S2301` Pauli averaging proves $\chi(T^{\otimes n})\ge(\frac{\log_2(16/9)^2}{128}-o(1))\frac{n^2}{\log_2 n}\approx(0.005383-o(1))\frac{n^2}{\log_2 n}$ ([[S41401]]), beating `S4391`'s universal rank-extent constant by $65\%$ while staying at $n^2/\log n$.
- 2026-11-26 `attacks/round64-spectral-point/01-liu-zhou-analysis.md` **reduced**: carded Liu and Zhou's claimed $\chi(T^{\otimes n})\ge2^{cn}$ (`hexagon:2611.01073v1`); their own steps check and give proved reductions from a strict-gap spectral point of the tensor asymptotic spectrum [[S41565]] to $c_T>0$ [[S41570]] ([[S41569]]) and to the exact goal ([[S41571]]), but [[S41565]] rests on three statements of an OpenAI preprint not seen here ([[S41562]], [[S41563]], [[S41564]]), which also imply a $d\times d\times d$ tensor of asymptotic rank above $d$ ([[S41572]]).
- 2026-11-26 `attacks/round64-spectral-point/02-approximate-rank.md` **reduced**: tried to make the Liu–Zhou bound robust for $\chi_\delta$ at constant $\delta$; no proof, the approximate form is reduced to a robust gap of the spectral point on $\delta$-balls around $\Psi^{\otimes N}$ ([[S41575]]) via [[S41576]], with the $\delta$-preserving transfer [[S41577]]; the marginal-entropy route to robustness is barred ([[S41578]]), and exact rank alone controls $\chi_\delta$ only for $\delta<2^{-n(r+1)}$ ([[S41579]]).
- 2026-11-26 `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md` **reduced**: attacked the approximate form at constant $\delta$; distillation run as an instrument gives error reduction $\chi_{O(\delta n^{-\ell})}(T^{\otimes m})\le2\chi_\delta(T^{\otimes15^\ell m})$ ([[S41581]]), so the approximate form is equivalent to the same bound at $\delta=n^{-C}$, follows from [[S0046]] ([[S41582]]), and is reduced to an exponential bound at exponentially small error, TE [[S41583]], via [[S41584]]; exactness plus integrality certifies only rank $O(m/\log m)$ there ([[S41585]]).
- 2026-11-26 `attacks/round64-spectral-point/11-rank-reducing-instruments.md` **barrier**: aimed at $\chi_\delta(T^{\otimes15k})\ge g\,\chi_{\delta'}(T^{\otimes k})$ with $g>1$ by killing or merging terms in a branch of the 15-qubit distillation instrument; all branches are one stabilizer map composed with Clifford symmetries of $T^{\otimes n}$ ([[S41620]]), and random families of $r\le2^{k/2}$ stabilizer states lose at most $30\log_2n+32$ terms and merge none in any branch, at most $18n$ under any stabilizer map, so term counting must use the relation $\sum_ic_is_i\approx T^{\otimes n}$ ([[S41624]]).
  The coefficient-weighted form $\chi_{\delta'}(T^{\otimes k})\le8\delta_2^{-2}(\sum_ia_i^{2/3})^3$ is proved ([[S41627]]) and gives no gain: $\sum_ia_i\ge1-\delta$ and nothing forces uneven code amplitudes (rank-extent wall).
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **reduced**: adversary search for few-term approximations of $T^{\otimes m}$ at constant error; approximate rank equals the capture-normalised rank $\varrho_m=\min_W\dim W/\mathrm{cap}_W$ up to the factors $(1-\delta^2)$ and $2\delta^{-2}$, so the approximate form is $\mathrm{cap}_W(T^{\otimes m})\le\dim W\cdot m^{-2-\epsilon}$ for all stabilizer spans and follows from subadditive capture SA$_T$ ([[S41673]]) via [[S41671]].
  No superadditive span and no construction below the sparsification exponent $\log_2\xi$ was found (product dictionary [[S41670]], plane vectors [[S41660]]); the Gram-conditioning route to the goal is refuted ([[S41668]]).

## History

- 2026-10-02 card created (seed).
- 2026-10-02 working reduction recorded: exact $\chi(D^n_5)\ge n^{2+\epsilon}$ ([[S0045]]) suffices via the exact transfer [[S0043]].
- 2026-10-03 reduction cards wired (`assumes`/`concludes`): [[S0354]] from [[S0045]] (replaces the prose pointer to the deprecated [[S0043]]), [[S0352]] from [[S0351]], [[S0042]] from [[S0046]], [[S0361]] from [[S0066]] (stated only). See Weights in `FRONTIER.md`.
- 2026-11-27 Exact assertion settled. The fixed-error question is tracked independently on [[S41800]]. Its attempts below the original Statement remain part of this card’s history.
- 2026-12-02 referee (`attacks/auto-S0023-referee-exact-superquadratic/referees.md#01-referee-s0023`, fresh-context subagent): Correct. The first clause follows from [[S41570]] and [[S41571]] by instantiating $\epsilon$ (quantifier order checked; the equivalence of $c_T>0$ with a uniform bound $2^{cn}$ re-derived from subadditivity and Fekete); the second clause reports what the fixed-error question asks and asserts nothing, so the card is read as the exact bound, as the title, the Description, and the 2026-11-27 History line say. Remarks: deprecation into one theorem and one conjecture card would have removed the two-clause Statement; the PDF pointer is redundant here, its content being carried by [[S41570]]; the file name keeps "Conj". Status set to refereed (pull request 62).
