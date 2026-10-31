---
id: S0425
aliases: [S0425]
kind: theorem
title: single-flat spans of dimension <= 4 have a_max <= 4, and real single-flat spans of dimension 5 have a_max <= 4
status: refereed
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0101, S0420, S0125]
related: [S0131, S0106, S0421, S0424, S0183, S0135]
proofs: [attacks/round26-towers/04-exchange-depth-growth.md]
referees: [attacks/round29-depth/25-referee-wave.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [exact, 2-adic, single-flat, computer-assisted, small-rank]
statement_sha: 8d68a118aef9f48d
---

## Statement

Let $V$ be spanned by $M$ independent Clifford phases ($\mu_4$-valued) on one flat. If $M\le4$ then $a_{\max}(V)\le4$; if $M=5$ and all phase ratios are real then $a_{\max}(V)\le4$. Hence $a_{\max}(V)\le2\log_2\dim V$ for all such $V$ (rigid or not), with equality at $M=4$ for the sieve tower square. In particular [[S0131]] holds for single-flat spans of dimension $\le4$ and for real single-flat spans of dimension $5$.

## Description

Computer-assisted, exact. $a_{\max}(V)\le\epsilon(P)$, the exponent of the realised phase matrix ([[S0135]], [[S0420]]). Real: exhaustive Smith forms of normalised $\pm1$ matrices of orders 4 and 5 give largest exponent $4$. $\mu_4$, $M=4$: the matrix ceiling is $5$ (Smith form $(0,1,1,5)$); all $159$ pattern sets $P\ni0$ with $\epsilon(P)\ge5$ were enumerated, and realisability (the reduction mod 2 of Clifford exponents is affine, so $P\bmod2$ must be an affine subspace) leaves $48$, each with $|P|=4$ and injective reduction, whose atoms are therefore flats, so $V=\tau_1\cdot\{\text{atom-constant functions}\}$ contains $\tau_1\mathbf 1_{\text{atom}}$ and $a_{\max}(V)=0$. For $M=3$ the general bound $2$ is [[S0183]]. The method fails at real $M=6$: thin pattern sets with $\epsilon=6>2\log_26$ exist (route file Computation 3.1), so the next case needs the realisation constraint, not matrix theory.

## Evidence

`attacks/round26-towers/04-exchange-depth-growth.md` Theorem 2.3, Computation 2.4; scripts `scripts/r26_04_hmatrix.py`, `scripts/r26_04_mu4_M4.py` (exact Smith forms over $\mathbb Z[i]_{(1+i)}$, library `scripts/r26_04_amax.py`).

Review note 2026-10-06: [[S0183]] is not needed. For $M\le3$ the $M=3$ clause of [[S0135]] / [[S0420]] ($a_{\max}\le3<2\log_23$) and the trivial $M\le2$ bound already give $a_{\max}\le2\log_2M$, so the card does not inherit S0183's unrefereed status. Logs of `r26_04_hmatrix.py` and `r26_04_mu4_M4.py` were not saved to `data/`; their outputs are quoted in the route file.

Review note 2026-10-06: [[S0135]] is deprecated (its displayed bound is wrong) and moved to `related`; only its first clause, the Smith reformulation $L_V/L_B\cong\mathrm{tors}(R^{\mathcal A}/NR^M)$ with $a_{\max}$ the largest elementary-divisor exponent for lattice-rigid $B$, is used, and it is re-derived in `attacks/round26-towers/04-exchange-depth-growth.md` §1.

## History

- 2026-10-05 created in round 26 by agent 04 (route 04).
- 2026-10-06 coordinator review (round 26 close): S0183 moved from uses to related (not needed).
- 2026-10-06 coordinator review (round 26 close): S0135 moved from uses to related to avoid tainting by a deprecated card; the used clause is re-derived in the route file.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 3). Real part proved by hand ($2^{M-1}\mid\det$, $|\det|\le M^{M/2}<2^{M+1}$ at $M=4,5$, so $v_2(d_M)\le2$) and re-enumerated (max exponent $4$ at orders $4$, $5$). $\mu_4$ part re-run with independent code (`scripts/r29_25_mu4.py`, batched determinantal divisors): max exponent $5$; $144$ seeds, $159$ sets, $48$ affine mod $2$, all of size $4$ with injective reduction, as in the route file; completeness (seed-and-extend) and the affine-image realisability constraint re-derived, both independent of $n$ and $\dim A$. $M\le3$ follows from [[S0420]] with Hadamard ($\le2$, $\le3$). [[S0125]] (refereed) moved from `related` to `uses` for the equality clause. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Correct. Real part by hand. $\mu_4$, $M=4$: seed-and-extend, affine filter and flat atoms all sound; the exponent-5 structure also re-derived by hand, without running scripts. |
