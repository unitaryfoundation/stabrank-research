---
id: S0990
aliases: [S0990]
kind: computation
title: exact F2 flat rank, hence integral rank, of small quadric products is the product of the factors' ranks (S0834 at m = 2, n <= 8)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0820, S0821, S0822]
related: [S0834, S0832, S0828, S0581, S0125, S0991, S0986]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [computation, integral-rank, shadow, tensor, multiplicativity, round29]
statement_sha: fcecf95e15e44c46
---

## Statement

Exact finite computation. Write `B:c` for the level set $\{q=c\}$ of $q=x_0x_1+x_2x_3+\cdots(+x_{B-1}$ if $B$ odd$)$ on $B$ bits. Then $\rho_2$ of the single blocks `2:0`, `3:0`, `4:0`, `4:1`, `6:0`, `6:1` is $2,2,3,2,4,3$, and for products on disjoint blocks: $\rho_2(\text{`2:0 2:0`})=4$ ($n=4$), $\rho_2(\text{`2:0 4:1`})=4$, $\rho_2(\text{`3:0 3:0`})=4$, $\rho_2(\text{`2:0 4:0`})=6$ ($n=6$), $\rho_2(\text{`4:1 4:1`})=4$ ($n=8$), and $\rho_2(\text{`2:0 2:0 2:0`})\ge6$ (product value $8$; at $r=6$, $3233$ of $3234$ SAT cubes are UNSAT and one is undecided). In each of the five $m=2$ cases $\rho_2$ equals the product of the factors' $\rho_2$, which equals the product of their ladder costs ([[S0822]]), so $\chi_R$ of the product equals the product of the factors' $\chi_R$. Consequently (restriction) $6\le\rho_2\le\chi_R\le9$ for `4:0 4:0` and $6\le\rho_2\le\chi_R\le8$ for `2:0 6:0` ($n=8$).

## Description

Answers [[S0834]] at $m=2$ for these sizes: the integral rank of a quadric square is the product, not "additive-like" ($\rho_2(u)+\rho_2(v)-1$ is excluded in every discriminating case). Methods, each complete: SAT with route 08's encoder (`scripts/r29_19_f2prod.py`, `scripts/r29_19_batch.py`; distinct RREF flats, lex order), a SAT cube split with one flat forced through a support point (`scripts/r29_19_cubes.py`), and an exact meet-in-the-middle on the box for $n\le6$ (`scripts/r29_19_mitm.py`: all $26387$ flats, $|S_2|=290112400$ sums of two, orbit representatives under the blocks' affine automorphism groups). Several values were obtained by two methods. Upper bounds: tensoring ladders ([[S0821]](iv)), and decoded SAT witnesses. Lower bound for `4:0 4:0` and `2:0 6:0`: restriction to `2:0 4:0`. Analogue for flat/integral rank of [[S0581]] (stabilizer rank of $u\otimes u$). Commands: route file Section 5.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Computed 2.1, 2.2, Corollary 2.5; logs `attacks/round29-depth/logs/r29_19_batch.log`, box `~/stabrank-research/logs/r29_19_mitm_{a,b}.log`.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct after fixes by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0990 section).
  - "Hence $\chi_R$" holds with equality: $\rho_2\le\chi_R\le\prod$ ladder costs $=\rho_2$, by S0821(ii),(iv) and S0822.
  - The completeness of the SAT, cube and MITM methods was checked in the code.
  - Independent anchored exhaustive search (`uv run --with numpy python scripts/r29_32_rho.py 4 2:0 2:0`; `... 3 3:0 3:0`; `... 3 2:0 4:1`; blocks `6:0`, `6:1`, `4:0`, `4:1`, `3:0`) reproduces every value tested.
  - The box (`scripts/r29_32_box.py 5 7 2:0 4:0`, subspace orbits under 144 linear automorphisms) gives $\rho_2(\text{`2:0 4:0`})>5$.
  - S0834 moved from `uses` to `related`.

  Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
