---
id: S39022
aliases: [S39022]
kind: theorem
title: Mass law in every stabilizer basis of R - for a spanning set whose span contains a vector agreeing with W_m tensor Psi on weights at most r, the R-marginal supports of the terms in any stabilizer basis sum to at least iota_r(m) times the support of Psi in that basis; single-frame stalls force a sparse stabilizer basis for Psi
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0030]
assumes: []
concludes: []
related: [S38851, S38643, S38646, S38252, S38332, S39020, S39021]
proofs: [attacks/round59-bk-star/11-weight-five.md]
referees: [attacks/round59-bk-star/14-referee-11.md]
superseded_by:
tags: [W-tower, vanishing, weight, mass-law, single-frame, imitation-rank]
lean:
statement_sha: 4a1cbd34547df862
---

## Statement

Let $C$ be a block of $m$ qubits, $R$ disjoint, $\Psi\ne0$ on $R$, $1\le r\le m$, and $\iota_r(m)=\min\{\chi(f):\langle x|f\rangle=\langle x|W_m\rangle\ \forall|x|\le r\}$. Let $T$ be a finite set of stabilizer states on $C\cup R$ whose span contains a vector $\Theta$ with $(\langle x|_C\otimes I_R)\Theta=\langle x|W_m\rangle\Psi$ for all $|x|\le r$. For a Clifford $U$ on $R$ and a vector $v$ on $C\cup R$ (or on $R$) let $s_U(v)$ be the number of $\lambda\in\mathbb F_2^R$ with $(I\otimes\langle\lambda|U^\dagger)v\ne0$. Then:
(a) $\sum_{t\in T}s_U(t)\ge\iota_r(m)\,s_U(\Psi)$; for $r=m$ the factor is $\lceil m/2\rceil$.
(b) $s_U(t)\ge2^{r_t}$, $2^{r_t}$ the Schmidt rank of $t$ across $C|R$.
(c) If every nonzero slice $(\langle x|_C\otimes I)t$ of every $t\in T$ is a multiple of some $U|\lambda\rangle$, then $|T|\ge s_U(\Psi)$.

## Description

Proof: (a) for $\lambda$ with $\langle\lambda|U^\dagger\Psi\rangle\ne0$ the contractions $(I\otimes\langle\lambda|U^\dagger)t$ are stabilizer states on $C$ or $0$, and a combination of them agrees with a nonzero multiple of $W_m$ on weights $\le r$, so at least $\iota_r(m)$ are nonzero; double count ($\iota_m=\chi(W_m)$, S0030). (b) the $R$-marginal of $t$ has dimension $2^{r_t}$ and lies in the span of $s_U(t)$ basis vectors. (c) the unit-slice identity at one unit writes $\Psi$ in at most $|T|$ basis vectors.

Meaning. At a stall ($|T|<(1+\delta)\chi(\Psi)$, $r=m$) the mean $R$-marginal support exceeds $\frac{m}{2(1+\delta)}$ in every stabilizer basis of $R$, which generalizes S38851(c) from single-frame to all decompositions; and a single-frame stall forces $\min_Us_U(\Psi)<(1+\delta)\chi(\Psi)$, a property of $\Psi$ alone (it needs stabilizer fidelity of $\Psi$ above $\frac1{(1+\delta)\chi(\Psi)}$). The factor quantifies what the vanishing buys as linear relations: $\iota_4=2$ (weights $\le4$, the rank-2 state $f_4$), $\iota_5(m)\to\infty$ (referee 08 R4, Ramsey rate), $\lceil m/2\rceil$ (all weights). $T\otimes T$ meets (a) with equality ($\chi(T)=2$). Not a contradiction with stalls: large $s_U$ can come from frame misalignment instead of entanglement.

## Evidence

`attacks/round59-bk-star/11-weight-five.md` §1.3 (Theorem 7).

## History

- 2026-11-23 created in round 59 by line 11.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/14-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
