---
id: S1909
aliases: [S1909]
kind: computation
title: cell and half-sum closures computed - two-strand chains drop from exponent 2(L+1) to 2 at L = 2, 3; random multiplicity-6 families never exceed 2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0710, S0663, S1902]
related: [S1908, S1905, S0826, S0424]
proofs: [attacks/round30-structure/15-multiplicity-form.md]
referees: [attacks/round30-structure/21-referee-15.md]
superseded_by:
tags: [computation, relaxed, enlargement, multiplicity, cells, round30]
statement_sha: 374dc5765eddb31d
---

## Statement

Exact computation of the exponent $e(B')=\min\{e:\varpi^eL_V\subseteq L_{B'}\}$ (an upper bound for the relative exponent $r(V,\mathrm{span}B')$, since $L_{B'}\subseteq L_S(\mathrm{span}B')$) gives: (a) for two-strand sign chains with $L=2$ ($n=7$, $M=10$, $\mu=3$) and $L=3$ ($n=8$, $M=14$, $\mu=3$), $e(B)=2(L+1)$ and $e(B^{\rm cell})=2$, where $B^{\rm cell}$ (18, resp. 26 states) are the restrictions of the basis states to all nonempty intersections of their supports, and already the restrictions to pairwise intersections give $2$; (b) for $35$ random families of stabilizer states with random Clifford phases on $4$ to $6$ qubits ($M=6$ to $10$, multiplicity $3$ to $6$), $e(B)\le2$, $e(B^{\rm cell})\le2$, and $e(B'')\le2$ for the half-sum closure $B''$ of [[S1902]]; (c) for one and two sieve pairs on $4$-bit blocks, $e(B)=2$ and $4$.

## Description

Arithmetic in $R/2^{1400}R$ with exact Smith form (an $R$-basis of $L_V$) and column echelon forms over the DVR $R$ (`scripts/r30_15_zi.py`); each $L_V$ basis vector is tested by forced back-substitution. Validation: (a) reproduces $a_{\max}=2(L+1)$ of [[S0663]] for $e(B)$ (here $e(B)\ge a_{\max}$, with equality on these instances), (c) reproduces [[S0424]]'s tightness on the sieve tower. Random families are uninformative about depth (generic local images, [[S1905]]); (a) is the substantive datum for [[S1908]]: chain depth disappears in the $n$-free cell closure; by `scripts/r30_15_diag.py 2 1` the residual $2$ sits only on the top-level atoms (the two level sets of the affine sign of a top piece: flats that are not intersections of supports), every lower atom, the non-flat $N_0$ included, having exponent $0$ there. Chain instances come from route 03's builder `scripts/r29_03_halving.py` with zero and random translates (4 instances each; the combinatorial counts coincided).

## Evidence

`uv run --with numpy python scripts/r30_15_chain.py 2 2 1`, `... r30_15_chain.py 3 2 5`, logs `attacks/round30-structure/logs/r30_15_chain.log` (L=3), `r30_15_chain_rand.log` (L=2, random translates); `uv run --with numpy python scripts/r30_15_fam.py rand 4 6 3 5 1`, `... rand 5 8 4 6 2`, `... rand 5 10 6 4 7`, log `r30_15_fam.log` (n=6, 20 families; command line not recorded in the log); `... r30_15_fam.py tower 2`.

Independent recomputation (referee route 21, own saturation of $L_V$ and index test with `r26_04_amax.smith_exponents`, not `r30_15_zi.py`): `uv run --with numpy python scripts/r30_21_cell.py chain 2 1 1`, `... chain 2 11 0`, `... chain 3 5 1`, `... chain 4 3 1`, `... tower 2`; see `attacks/round30-structure/21-referee-15.md` Section 6.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 refereed Correct by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 6). The Statement correctly presents $e(B')$ as an upper bound for $r(V,\mathrm{span}B')$ ($L_{B'}$, not $L_S$, is computed). Recomputed with independent code: $L=2$ (zero and random translates) and $L=3$ give $M,\mu,N$, $e(B)=6,8$ and exponent exactly $2$ for both cell variants ($e=0,1$ fail), $L_V/L_B$ cyclic; the sieve towers give $2$, $4$. Beyond the Statement: $L=4$ ($n=10$, $M=18$, $N=51$) gives $e(B)=10$ and cell exponent $2$. Route 15's scripts re-run with identical output (`r30_15_fam.py` rand runs for $n=4,5$, tower, `r30_15_diag.py 2 1`); the $n=6$ log was read but its arguments are not recorded. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
