---
id: S41569
aliases: [S41569]
kind: theorem
title: reduction - the strict-gap spectral point S41565 implies c_T > 0, with c_T >= log2(2^(-j) phi(Psi)) / (4 (2^(3j) - 1)) (Liu-Zhou Theorem 1, transfer through S0307)
status: refereed
priority: high
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0300, S0307, S41561, S41568]
assumes: []
concludes: []
related: [S0023, S0308, S41565, S41566, S41570, S41571]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md, "literature: Liu, Zhou, An exponential lower bound on the exact stabilizer rank, hexagon:2611.01073v1 (2026-11-25), Theorem 1"]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/03-referee-S41569.md]
superseded_by:
tags: [reduction, T-state, lower-bound, asymptotic-spectrum, transfer, exponent, round64]
lean:
statement_sha: e0e5b173db816887
---

## Statement

If [[S41565]] holds with $\phi$, $j$ and $\Psi\in V_j$, then
$$c_T\ \ge\ \frac{\log_2\big(2^{-j}\phi(\Psi)\big)}{4\,(2^{3j}-1)}\ >\ 0,$$
and consequently $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n\ge1$ ([[S41570]]).

## Description

Theorem 1 of Liu and Zhou, with their transfer step replaced by a card of this ledger.

Proof. Put $\rho=2^{-j}\phi(\Psi)>1$ and $q=2^{3j}$. By [[S41568]] with $n=3j$, $\chi(\Psi^{\otimes m})\ge\rho^m$ for all $m\ge1$. $\Psi$ is a vector on $3j$ qubits and is not a stabilizer state ($\phi(\Psi)>2^j\ge\phi(s)$ for stabilizer $s$), so the upper half of [[S0307]] (machine-checked, for every vector) gives $\chi(\Psi^{\otimes m})\le(m+1)^{q-1}\chi(T^{\otimes4(q-1)m})$. Hence $\log_2\chi(T^{\otimes4(q-1)m})\ge m\log_2\rho-(q-1)\log_2(m+1)$; dividing by $4(q-1)m$ and letting $m\to\infty$ gives the bound on $c_T$. By [[S0300]], $c_T$ is the infimum of $n^{-1}\log_2\chi(T^{\otimes n})$, which gives the last clause.

The paper's own route. Liu and Zhou use that sublevel sets of spectral points are closed (cited from Christandl, Hoeberechts, Nieuwboer, Vrana and Zuiddam, arXiv:2411.15789v2, Cor. 2.4), pick a Clifford+$T$ state in the open set $\{\phi>2^j\}$, and inject its $t$ $T$ gates. That route is also sound as far as I checked, but I did not open the cited corollary. The route above needs neither it nor the density of Clifford+$T$ states, because [[S0307]] converts states with arbitrary amplitudes. The constants differ and neither is effective, since $\phi$, $j$, $\Psi$ are only known to exist.

Scope. Exact stabilizer rank only: [[S41568]] needs an exact decomposition and [[S0307]] is an exact conversion. Nothing follows for $\chi_\delta$.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 3. Liu and Zhou, page 3 ("From a witness to $T$ states").

## History

- 2026-11-26 created; proof checked by the carding agent, not refereed.
- 2026-11-27 The hypotheses were discharged. The application of this implication, including its proved hypotheses, is recorded in the dependencies of [[S41570]].
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/03-referee-S41569.md`, fresh-context subagent, agent B's pull request 28): Correct; [[S0307]] is applied with $d=3j$ qubits (not the register dimension $2^j$), giving the constant $4(2^{3j}-1)$, and its non-stabilizer hypothesis follows from [[S41568]] with $n=3j$. Status set to refereed.
