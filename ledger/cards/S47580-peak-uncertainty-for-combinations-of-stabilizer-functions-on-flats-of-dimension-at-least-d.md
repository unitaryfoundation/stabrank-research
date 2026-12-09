---
id: S47580
aliases: [S47580]
kind: theorem
title: Peak uncertainty on flats - a combination of N stabilizer functions supported on flats of dimension at least d has max |g|^2 < 2^(Lambda(N)+6-d) ||g||^2, the peak form of S39402
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-intermediate-states
uses: [S2303, S35820, S36660]
assumes: []
concludes: []
related: [S39402, S39401, S46463, S47340, S37570]
proofs: [attacks/auto-S46463-intermediate-states/README.md#02-proof-peak-uncertainty]
referees: [attacks/auto-S46463-intermediate-states/referees.md#04-referee-s47580-s47581]
superseded_by:
tags: [uncertainty-principle, random-restriction, quadratic-phases, Fourier, NORM-BASED]
lean:
statement_sha: c67033ed549f4013
---

## Statement

Let $\Lambda$ be as in [[S36660]]. Let $g=\sum_{j=1}^Nc_jg_j$ on $\mathbb F_2^n$ with $N\ge1$ and $c_j\in\mathbb C$, where each $g_j=\psi_j\mathbf 1_{A_j}$ is a stabilizer function on an affine subspace $A_j$ of dimension at least $d$ ($\psi_j$ a phase function on $A_j$ as in [[S35820]]). Then
$$\max_{x\in\mathbb F_2^n}|g(x)|^2\ \le\ 2^{\Lambda(N)+6-d}\sum_{x\in\mathbb F_2^n}|g(x)|^2 .$$

## Description

The peak (sup-norm) form of the flat-relative support uncertainty [[S39402]]. At $d=n$ it is the peak bound of [[S2303]](2) with a worse function of $N$. A single term ($N=1$) has $\max|g|^2=2^{-\dim A}\|g\|^2$, so the bound says that $N$ terms cannot concentrate the mass more than $2^{\Lambda(N)+6}$ times beyond the least spread term. Here $\Lambda(N)=N^{1/2+o(1)}$ is $o(n)$ for $N\le n^{2-\epsilon}$, but exceeds $n$ near $N=n^2/\log n$, because of the factor $2^{\sqrt{2\log_2(16N)}}$ in $s_N$.

Proof:
1. Restrict to a random linear subspace $L$ through the peak, of dimension $n+\lfloor\log_2p\rfloor-5$ ($p$ the peak fraction). There $g$ is $g(x_0)\delta_{x_0}$ up to an error of squared norm at most $2^{-4}|g(x_0)|^2$.
2. Walsh-transform on $L$: the identity becomes "constant + error = combination of pieces of small invariance".
3. Run Theorem R of [[S36660]] with no face and with the error carried along. A random subflat makes every piece spread, and the final step uses only the peak form of [[S2303]](2), which tolerates the error.

Use: support dimension at least $\beta n$ in every Pauli basis keeps the amplitudes of every vector of the span small in every basis (S47581). That is the Friedrichs floor [[S46463]] for intermediate lists.

## Evidence

Proof in `attacks/auto-S46463-intermediate-states/README.md#02-proof-peak-uncertainty`. NORM-BASED.

## History

- 2026-12-09 stated and proved by agent E (run 144, claim PR 222).
- 2026-12-09 refereed Correct by a fresh-context referee (`04-referee-S47580-S47581.md`). It checked:
  - Lemma R1 within its hypotheses ($x\le\ell-3$, $r\ge3$);
  - the union bound, the independence of the base point, the error mass on $X$, $|\hat e(0)|$ and $\mathbb E|F|^2$;
  - $2^x\le12\mathcal B(s_N)$ and $G<\Lambda(N)-0.41$;
  - the cases $\ell\le0$ and $x\le0$.

  Remarks:
  - Lemma R1 lives only in the proof file of [[S36660]], not in its Statement.
  - [[S37570]](c) was re-derived by the referee.
  - "mean square" in the Description was changed to "squared norm".
- 2026-12-09 [[S37570]] moved from `uses` to `related`. The one step it supported (a stabilizer function of support codimension $c$ is a combination of $2^c$ full-support phases) is now written out in the proof, which the referee had re-derived.
