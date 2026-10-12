---
id: S0546
aliases: [S0546]
kind: computation
title: a_max = 4 at M = 4 is attained on 4 qubits by the rigid real family V4 = span(1, (-1)^q1, (-1)^q2, (-1)^(q1+q2)), q1 = x0x1+x0x2+x1x2, q2 = x0+x0x1+x1x3
status: deprecated
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0124]
assumes: []
concludes: []
related: [S0421, S0125, S0424, S0426, S0392]
proofs: [attacks/round28-amax/01-adversary.md#computation-28]
referees: []
superseded_by: S0940
tags: [exchange-depth, a-max, sieve-tower, computation, round28]
lean:
statement_sha: 9c129de3da1a3e1d
---

## Statement

On $4$ qubits let $q_1=x_0x_1+x_0x_2+x_1x_2$, $q_2=x_0+x_0x_1+x_1x_3$ and $V_4=\mathrm{span}\{\mathbf 1,(-1)^{q_1},(-1)^{q_2},(-1)^{q_1+q_2}\}\subseteq\mathbb Q(i)^{16}$. Then $V_4$ is rigid ($\Sigma(V_4)$ is the basis), its atoms are the four cells of $(q_1,q_2)$ (sizes $5,3,3,5$, none a flat), $L_{V_4}/L_S(V_4)\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$ and $a_{\max}(V_4)=4=2\log_2\dim V_4$. Consequently $V_4^{\otimes m}$ is rigid with $a_{\max}=4m$ at dimension $4^m$ on $4m$ qubits, and $A(4)=4$ is attained on $4$ qubits (not only on the $8$ qubits of the sieve tower square, [[S0421]]). Among all stabilizer-spanned subspaces of $\mathbb Q(i)^{16}$ reached by a full beam search (beam $8$, every extension by all $36720$ stabilizer states, exact values), the maximum of $a_{\max}$ is $4$ at $M=4,5,6$.

## Description

The sieve tower square [[S0125]] compressed by a factor $2$ in qubits: a full-image character family ($\Phi=(q_1,q_2)$, $S=\mathbb F_2^2$) for which the bound $2\lceil\log_2M\rceil$ of [[S0424]] is attained, with the deep vector $\mathbf 1_{\text{cell}}=\frac14\sum_\sigma\pm(-1)^{\sigma\cdot\Phi}$ and no extra stabilizer rays because no union of cells is a flat and no cell-constant phase outside the span is Clifford. Found by the exact beam search of round 28 route 01 (`scripts/r28_01_beam.py 4 6 8 1 0 4` on the box, $6188$ s); re-verified on the laptop with `sigma_and_amax` (exponents $[0,2,2,4]$, $|\Sigma|=4$, $K=4$). The tensor-power clause is [[S0124]] (rigid factors). Answers the round-26 "next step (c)" (whether $A(4)=4$ needs more than $6$ qubits: it needs $4$). Referee note (round 29 route 17): $A(4)\le4$ is not proved anywhere in the ledger, so "$A(4)=4$" here and in the Statement must be read as "the known lower bound $A(4)\ge4$"; see History. The beam maxima at $M=5,6$ (exponents $[0,2,2,2,4]$, $[0,2,2,2,2,4]$) are $V_4$ plus one or two phases: nothing above $4$ was reached on $4$ qubits, consistent with [[S0426]].

## Evidence

- `attacks/round28-amax/01-adversary.md`, Computation 2.8; log `attacks/round28-amax/data/r28_01_beam_n4.log`.

## History

- 2026-10-06 created in round 28 by route 01 (adversary).
- 2026-10-10 referee verdict **Wrong as stated (one unproved clause)**, round 29 route 17 (`attacks/round29-depth/17-referee-r28-01.md` Section 2): the clause "$A(4)=4$ is attained on $4$ qubits" asserts $A(4)\le4$, which no card proves (the ledger has $A(4)\ge4$ only, [[S0392]], [[S0421]]; the general bound is $8$, [[S0103]]; the beam is not exhaustive). Everything else is confirmed independently: own enumeration of all $36720$ states of $4$ qubits gives exactly $4$ rays in $V_4$ (the basis), cells of sizes $5,3,3,5$, own determinantal-divisor Smith form $[0,2,2,4]$ (`scripts/r29_17_v4.py`); tensor-power clause from [[S0124]]; beam maxima as in `data/r28_01_beam_n4.log`. Status left at `proved`; replacement Statement (with "the lower bound $A(4)\ge4$ is attained on $4$ qubits") proposed as S0940 in the referee file for the coordinator to card and deprecate this one.
- 2026-10-10 deprecated, superseded by [[S0940]] (round 29 route 17): the wrong clause is "$A(4)=4$ is attained on $4$ qubits" (only $A(4)\ge4$ is known). The rest of the Statement is confirmed; the correct content lives in S0940.
