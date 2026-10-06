---
id: S0420
aliases: [S0420]
kind: proposition
title: single-flat Smith bound corrected - a_max <= v(det N') - (M-2) for mu4 phases and v(det N') - 2(M-2) for real phases
status: proved
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0101]
related: [S0125, S0131, S0106, S0103, S0135]
proofs: [attacks/round26-towers/04-exchange-depth-growth.md]
referees: []
superseded_by:
tags: [exact, 2-adic, single-flat, smith, correction]
statement_sha: 270b052566ce4ad4
---

## Statement

Let $B=\{\tau_l\mathbf 1_A\}_{l\le M}$ ($M\ge2$) be independent Clifford phases on one flat $A$, $V=\mathrm{span}B$, and $N$ the atom-value matrix of $\bar\tau_1\tau_l$ ([[S0135]]). For every nonsingular $M\times M$ row-submatrix $N'$ of $N$ with invariant factors $d_1|\cdots|d_M$ over $R$:
$$a_{\max}(V)\ \le\ v(d_M(N'))\ \le\ v(\det N')-(M-2),$$
and if all phases are real ($N'$ a $\pm1$ matrix) $a_{\max}(V)\le v(\det N')-2(M-2)$. Consequently $a_{\max}(V)\le M\log_2M-(M-2)$, resp. $\le M\log_2M-2(M-2)$. The real bound is attained at $M=4$ by the sieve tower square ($a_{\max}=4$). The bounds $M\log_2M-(M-1)$ and $M\log_2M-2(M-1)$ stated in [[S0135]] are false (the real one gives $2$ at $M=4$).

## Description

Correction of the general inequality in [[S0135]] (round 25 route 02 Prop 4.6), whose Smith reformulation and $M=3$ values are right. The slip: from "$M-1$ elementary divisors are divisible by $\varpi$" one only gets $v(d_M)\le v(\det)-(M-2)$, since $d_M$ is itself one of those $M-1$. Proof: $d_1=1$; every $2\times2$ minor of a $\mu_4$-matrix has $v\ge1$ (entries $\equiv1\bmod\varpi$) and of a $\pm1$ matrix $v\ge2$, so $v(d_k)\ge1$ (resp. $2$) for $k\ge2$; and the exponent of $L_V/L_B=\{c:Nc\in R^{\mathcal A}\}/R^M$ is at most that of $\{c:N'c\in R^M\}/R^M$, which is $v(d_M(N'))$. Hadamard gives $v(\det N')\le M\log_2M$.

## Evidence

`attacks/round26-towers/04-exchange-depth-growth.md` Remark 1.3; the counterexample to the old bound is $V_2^{\otimes2}$ ([[S0125]]), checked exactly by `scripts/r26_04_s0187.py` (single flat $\mathrm{odd}\times\mathrm{odd}$, four real phases, $L_V/L_S\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$).

Review note 2026-10-06: [[S0135]] is deprecated (its displayed bound is wrong) and moved to `related`; only its first clause, the Smith reformulation $L_V/L_B\cong\mathrm{tors}(R^{\mathcal A}/NR^M)$ with $a_{\max}$ the largest elementary-divisor exponent for lattice-rigid $B$, is used, and it is re-derived in `attacks/round26-towers/04-exchange-depth-growth.md` §1.

## History

- 2026-10-05 created in round 26 by agent 04 (route 04). The coordinator / route 02 referee should decide whether [[S0135]] is to be deprecated with `superseded_by: S0420`.
- 2026-10-06 coordinator review (round 26 close): S0135 moved from uses to related to avoid tainting by a deprecated card; the used clause is re-derived in the route file.
