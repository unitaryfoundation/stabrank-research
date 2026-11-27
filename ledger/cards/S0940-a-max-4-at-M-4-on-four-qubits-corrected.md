---
id: S0940
aliases: [S0940]
kind: computation
title: a_max = 4 at M = 4 on 4 qubits (corrected) - the rigid real family V4 attains the lower bound A(4) >= 4
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0124, S0392]
assumes: []
concludes: []
related: [S0546, S0421, S0125, S0424, S0103]
proofs: [attacks/round29-depth/17-referee-r28-01.md, scripts/r29_17_v4.py]
referees: [attacks/round29-depth/25-referee-wave.md]
superseded_by:
tags: [exchange-depth, a-max, sieve-tower, computation, round29]
lean:
statement_sha: f3dfe88d0cd8b07b
---

## Statement

On $4$ qubits let $q_1=x_0x_1+x_0x_2+x_1x_2$, $q_2=x_0+x_0x_1+x_1x_3$ and $V_4=\mathrm{span}\{\mathbf 1,(-1)^{q_1},(-1)^{q_2},(-1)^{q_1+q_2}\}\subseteq\mathbb Q(i)^{16}$. Then $V_4$ is rigid, its atoms are the four cells of $(q_1,q_2)$ (sizes $5,3,3,5$, none a flat), $L_{V_4}/L_S(V_4)\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$ and $a_{\max}(V_4)=4=2\log_2\dim V_4$. Consequently $V_4^{\otimes m}$ is rigid with $a_{\max}=4m$ at dimension $4^m$ on $4m$ qubits, and the lower bound $A(4)\ge4$ is attained on $4$ qubits. A beam search over $\mathbb Q(i)^{16}$ (beam $8$, every extension by all $36720$ stabilizer states, exact values) reached no span with $a_{\max}>4$ at $M=4,5,6$.

## Description

Corrected replacement of [[S0546]], whose Statement also claimed "$A(4)=4$". Only $A(4)\ge4$ is known ([[S0392]], [[S0421]]); the general bound is $4\log_24=8$ ([[S0103]]), and the beam search is not exhaustive. The mathematical content is unchanged. $V_4$ is the sieve tower square [[S0125]] compressed from $8$ to $4$ qubits, a full-image character family ($\Phi=(q_1,q_2)$) for which the bound of [[S0424]] is attained. Proof: $K=M=4$ atoms and no zero atom, so $V_4$ is the space of all cell-constant functions; the cell-constant stabilizer states are exactly the $4$ basis states (own enumeration of all $36720$ states of $4$ qubits); so $L_S=L_B$, $L_V=R^4$, and $L_V/L_S$ is the cokernel of the atom-value matrix $H_2\otimes H_2$, whose determinantal divisors give $\varpi$-exponents $[0,2,2,4]$. The tensor-power clause is [[S0124]] (a rigid factor has no Pauli pair; rays of the product are products, $a_{\max}$ adds). The beam clause is read from the round-28 box log.

Status: `proved`, not refereed. The independent recomputation in `scripts/r29_17_v4.py` is the work of round 29 route 17, which also wrote the replacement, so it cannot referee this card; it confirms round 28 route 01's computation (the referee report of [[S0546]]), and a second agent should referee S0940 itself. (Done: refereed by round 29 route 25, see History.)

## Evidence

- `attacks/round29-depth/17-referee-r28-01.md` Sections 2 (S0546) and 3; `uv run --with numpy python scripts/r29_17_v4.py`: 36720 distinct states, 4 cell-constant states, exponents $[0,2,2,4]$, `sigma_and_amax` agrees ($|\Sigma|=4$, $K=4$).
- Original computation: `attacks/round28-amax/01-adversary.md` Computation 2.8; beam log `attacks/round28-amax/data/r28_01_beam_n4.log`.

## History

- 2026-10-10 created in round 29 route 17 as the corrected replacement of S0546.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 4), a second agent as the card requests. Own enumeration of the $36720$ four-qubit rays (`scripts/r29_25_lib.py`, code independent of `r29_17_v4.py`): cells $[5,3,3,5]$, none a flat, only $\mathbb F_2^4$ is a flat union of cells, exactly $4$ cell-constant rays, own determinantal divisors $[0,2,2,4]$ (`scripts/r29_25_amax.py`). Tensor clause from [[S0124]] (refereed); beam clause read from the round-28 log (maxima $4$ at $M=4,5,6$), not re-run. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
