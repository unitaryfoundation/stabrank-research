---
id: S0421
aliases: [S0421]
kind: theorem
title: answer to S0187 - the least dimension with a_max >= 3 is 4, and a_max <= floor(log2 dim V) + 1 is false
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0125, S0123, S0124, S0122, S0422, S0392, S4181, S0105, S4220]
related: [S0187, S0106, S0384, S0105]
proofs: [attacks/round26-towers/04-exchange-depth-growth.md]
referees: [attacks/round29-depth/25-referee-wave.md, attacks/round36-referee/referee-N57.md]
superseded_by:
tags: [exact, 2-adic, exchange, lattice, small-rank]
statement_sha: fc801e2a2057eb6f
---

## Statement

The least $M$ such that some stabilizer-spanned $V$ with $\dim V=M$ has $a_{\max}(V)\ge3$ is $M=4$, and at $M=4$ the value $a_{\max}=4$ occurs ($V=V_2^{\otimes2}$, the sieve tower square of [[S0125]], on $8$ qubits; also $a_{\max}=3$ for $V_1\otimes V_2$ on $6$ qubits). Hence $a_{\max}(V)\le\lfloor\log_2\dim V\rfloor+1$ is false, already at $\dim V=4$, and fails by $m-1$ at every $\dim V=2^m$, $m\ge2$. With $A(M)$ as in [[S0106]]: $A(1)=0$, $A(2)=A(3)=2$, $A(4)\ge4$.

## Description

Answers both clauses of [[S0187]]. $M\ge4$ is [[S0183]]; the sieve tower ([[S0125]], via [[S0123]]/[[S0124]], base $a_{\max}(V_2)=2$ from [[S0110]]/[[S0122]]) gives $a_{\max}(V_2^{\otimes m})=2m$ at $\dim2^m$. $A(3)\ge2$ uses monotonicity [[S0422]]. The values at $M=4$ were recomputed independently of [[S0123]]/[[S0124]] by enumerating all stabilizer rays of the product spans exactly. The correct logarithmic question is whether $A(M)\le2\log_2M$ (equivalent to the exchange-stable tower law, [[S0384]]); route 05 of round 25 posed S0187 in parallel with route 02's sieve tower, which is why the ledger already contained the answer.

## Evidence

`attacks/round26-towers/04-exchange-depth-growth.md` Theorem 1.1, Computation 1.2; `scripts/r26_04_s0187.py` (library `scripts/r26_04_amax.py`): $V_2^{\otimes2}$ has exactly $4$ stabilizer rays and $L_V/L_S\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$; $V_1\otimes V_2$: $4$ rays, exponents $[0,1,2,3]$.

Review note 2026-10-06: the value $a_{\max}=4$ at $M=4$ is machine-verified (`scripts/r26_04_s0187.py`, 8 qubits). The lower clause "least $M$ is 4" rests on [[S0183]] and the general-$m$ clause on [[S0123]], [[S0124]], all `proved` but unrefereed (round 25 wave 2).

## History

- 2026-10-05 created in round 26 by agent 04 (route 04).
- 2026-10-06 coordinator review (round 26 close): evidence note on unrefereed dependencies added.
- 2026-10-10 refereed Correct (relative to its `uses`) by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 3): $A(1)=0$, $A(2)\le2$ (S0110), $A(3)\ge2$ (S0422), the $M=4$ values and the $m-1$ gap re-derived; $a_{\max}(V_2^{\otimes2})=4$ recomputed by own code independent of S0123/S0124 (only $O\times O$ is a flat union of cells, $4$ cell-constant Clifford phases on it, determinantal divisors $[0,2,2,4]$) and $V_1\otimes V_2$: $[0,1,2,3]$ (`scripts/r29_25_amax.py`). The lower clause still rests on [[S0183]] (proved, unrefereed), so the effective status stays below refereed until S0183 is refereed. `uses` + S0392 (definition of $A(M)$). Status set to refereed.
- 2026-10-30 Edge S0110 re-pointed to S4181: only $a_{\max}\le2$ at rank 2 and the rigid case of (iii) are used; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N57.md`): Minor. Every clause follows from S0183, S0125, S0124, S0422; $a_{\max}(V_2^{\otimes2})=4$ rechecked by hand. Sealed $V_1$ is undefined and needs S0105, which is not in `uses`. |
- 2026-10-31 Per attacks/round36-referee/referee-N57.md, S0105 defines $V_1$ and gives $a_{\max}(V_1)=1$ and rigidity; it was only in related.
- 2026-10-31 Edge S0183 re-pointed to S4220: only $a_{\max}\le2$ in dimension at most 3 is used; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
