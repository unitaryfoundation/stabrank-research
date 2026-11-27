---
id: S35210
aliases: [S35210]
kind: computation
title: corrected check of S33501 on few qubits - three independent stabilizer states spanning a point (n <= 5) have least dimension <= 2, spanning a line (n <= 4) <= 3, both attained (replaces the incomplete S35093)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33501]
assumes: []
concludes: []
related: [S35093, S33503, S33504, S35091]
proofs: [attacks/round52-first-rungs/numerics/NC3-referee.md]
referees: []
superseded_by:
tags: [computation, exact, span-gap, cross-check]
lean:
statement_sha: 13c8ff3353cc2f54
---

## Statement

Let $t_1,t_2,t_3$ be linearly independent stabilizer states on $n$ qubits. If $n\in\{3,4,5\}$ and $\delta_0=\sum_jc_jt_j$ with all $c_j\ne0$, then $\min_j\dim A_{t_j}\le2$. If $n\in\{3,4\}$ and $\delta_0+\delta_{e_1}=\sum_jc_jt_j$ with all $c_j\ne0$, then $\min_j\dim A_{t_j}\le3$. Both bounds are attained for each such $n$.

## Description

Replaces [[S35093]], whose computation (mode `fcheck` of `nc3_chain.cpp`) is incomplete: the states on $\mathbb F_2^n$ were stored with the normalisation of $O_{n+1}$ and the third state was looked up with the normalisation of $\mathbb F_2^n$, so about half of all states (552 of 1080 at $n=3$, 19104 of 36720 at $n=4$, 1274496 of 2423520 at $n=5$) could never be the third state; the logged counts are reproduced exactly by this diagnosis (referee file, Section 3). Recomputed with `numerics/nc3r_fcheck.py`: the first state over the orbit representatives of the stabilizer of the target (completeness argued in the referee file; for $n=3$ also over all $1080$ states), the other two found as a parallel pair modulo $\langle\tau,t_1\rangle$ among all states, every span decided by exact Cramer coefficients. Ordered spans $(t_2,t_3)$ over the representatives: point $3776$, $13350$, $50790$ ($n=3,4,5$; NC3 found $1399$, $4037$, $13381$); line $13916$, $48338$ ($n=3,4$; NC3 $7502$, $26706$); largest least dimension $2$ for the point and $3$ for the line throughout. Two grouping methods (row-unique and hash) agree at $n=3,4$. The line at $n=5$ was still running on the box at hand-back and can be added by a successor card. Dependent triples are not covered by the computation; for them $\tau$ lies in the span of two of the states and $F(2)=2$ ([[S33501]]) gives the same bounds. Lower bounds: the quadratic lift of [[S33501]].

## Evidence

`attacks/round52-first-rungs/numerics/NC3-referee.md` Section 3; `numerics/nc3r_fcheck.py` (with `nc3r_lib.py`, `nc3r_w5.py`, `nc3r_lift.py`); logs `numerics/logs/nc3r_fcheck.log` ($n\le4$, laptop), `numerics/logs/nc3r_fcheck5_partial.log` ($n\le4$ by hash grouping and the $n=5$ point, box `stabrank-r52`).

## History

- 2026-11-22 created in round 52 by the NC3 referee (fix card for S35093). Own computation of the referee, so it needs its own referee before `refereed`.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-22 the line case at $n=5$ finished on box `stabrank-r52` (`attacks/round52-first-rungs/numerics/logs/nc3r_fcheck5.log`, exit 0, 2227 s): 181528 ordered spans $(t_2,t_3)$ over the representatives (NC3 found 103640), largest least dimension 3. So the line bound also holds at $n=5$; not part of the Statement, a successor card can state it. Box deleted the same day.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
