---
id: S41584
aliases: [S41584]
kind: theorem
title: reduction - TE (S41583) implies chi_delta(T^n) >= n^K for every K at every constant delta <= 1/4, hence the approximate form of S0023
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040, S41577, S41581]
assumes: [S41583]
concludes: [S0023, S41800]
related: [S41576]
proofs: [attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md]
referees: [attacks/auto-S41584-referee/02-referee-S41584.md]
superseded_by:
tags: [reduction, T-state, lower-bound, approximate-rank, error-reduction, round64]
lean:
statement_sha: abbd93bcac474f5e
---

## Statement

If [[S41583]] holds with constants $B$ and $c'$, then for every $0<\delta\le\frac14$ and every $K>0$ there is $n_0$ such that $\chi_\delta(T^{\otimes n})\ge n^K$ for all $n\ge n_0$.

## Description

Proof. Put $m=\lceil(K\log_2n+1)/c'\rceil$ and $\ell=\lceil BK/c'\rceil+2$. Let $n'=15^\ell\lfloor n/15^\ell\rfloor$. By monotonicity in the number of qubits ([[S41577]]) and [[S41581]], $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes n'})\ge\frac12\chi_{\delta_\ell}(T^{\otimes n'/15^\ell})$ with $\delta_\ell=O_\ell(n^{-\ell})$. For large $n$, $m\le n'/15^\ell$ and $\delta_\ell\le2^{-Bm}$ (the right side is $n^{-BK/c'}$ up to a constant), so $\chi_{\delta_\ell}(T^{\otimes n'/15^\ell})\ge\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}\ge2n^K$.

With $\ell$ growing like $\log n$ the same argument gives a quasi-polynomial bound $n^{\Omega(\log n)}$. A bound of the form $2^{n^a}$ would need a single-level reduction to error $2^{-n^a}$, which requires distillation codes of growing distance; not worked out.

Together with [[S41576]] this gives two routes from the spectral side: a robust gap at constant radius, or any mechanism proving TE. A robust gap of the spectral point at radius $2^{-BN}$ around $\Psi^{\otimes N}$ implies TE for an exact Clifford+$T$ witness by the same transfer ([[S41577]] with $\epsilon=0$).

## Evidence

`attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`, Section 3.3.

## History

- 2026-11-26 created. Not refereed.
- 2026-11-27 Added [[S41800]] as the explicit fixed-error conclusion of this reduction.
- 2026-12-01 referee (`attacks/auto-S41584-referee/02-referee-S41584.md`, fresh-context subagent): Correct, given S41581 as sealed (not re-refereed). All seven steps and constants recomputed: S41581 is applied on $n'=15^\ell\lfloor n/15^\ell\rfloor$ qubits, so $\delta_\ell\le A_\ell n^{-\ell}$ with an extra factor $2^\ell$; $\delta_\ell\le2^{-Bm}$ once $n^2\ge A_\ell2^{B(1+1/c')}$; $n_0$ is uniform in $\delta\le\frac14$; $\ell=\lceil BK/c'\rceil+1$ would suffice. S0023 in `concludes` is now a proved theorem, so the live target is S41800. Status set to refereed; `ledger/build.py` not yet re-run.
