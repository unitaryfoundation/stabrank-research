---
id: S0501
aliases: [S0501]
kind: proposition
title: halving-chain webs (corrected): coherent with atom count = piece count, never rigid; all pairs but the top pair can be made rigid, the top pair never is
status: refereed
priority: archived
date: 2026-10-07
round: attacks/round28-amax
uses: [S0001, S0041, S0055, S0100, S0120, S0121, S0122, S0126, S0500, S4181]
related: [S0128, S0129, S0131, S0208]
proofs: [attacks/round28-amax/04-referee-r25-02.md#s0129]
referees: [attacks/round37-referee/referee-R25.md]
superseded_by:
tags: [exact, 2-adic, rigid, deep-chain, barrier]
statement_sha: 2e5f82a986720f06
---

## Statement

Let $P_0,Q_1,P_1,\dots,Q_L,P_L$ be Clifford pieces with the cover structure of the deep chain [[S0055]]: $Q_t\subseteq P_t$, $X_t:=P_{t-1}\cap P_t\subseteq Q_t$, $P_0=H\sqcup X_1$, $P_t=Q_t\sqcup X_{t+1}$ for $t<L$, $P_L=Q_L$ as sets, and no other overlaps; let $\varpi^et=\sum_sg_ss$ with $t$ integral, the local relations $g_{P_{t-1}}\tau_{P_{t-1}}+g_{P_t}\tau_{P_t}+g_{Q_t}\tau_{Q_t}=0$ on $X_t$ and $g_{P_t}\tau_{P_t}+g_{Q_t}\tau_{Q_t}=0$ on $Q_t\setminus X_t$, and $v(g_{P_{t-1}})=v(g_{P_t})+2=v(g_{Q_t})+2$. Then (i) the phase ratios $\bar\tau_{P_t}\tau_{P_{t-1}}$, $\bar\tau_{P_t}\tau_{Q_t}$ are constant on $X_t$ and $\bar\tau_{P_t}\tau_{Q_t}$ is constant on $Q_t\setminus X_t$; (ii) the family is coherent with the $2L+1$ atoms $H,X_1,\dots,X_L,Q_1\setminus X_1,\dots,Q_L\setminus X_L$; (iii) $\mathrm{span}B$ contains the rays $\rho\mathbf 1_{X_t}$ and is never rigid; (iv) the pair $(P_L,Q_L)$ is never rigid: its two-dimensional span contains $\tau_{P_L}\mathbf 1_{X_L}$ (and the hypothesis $P_L=Q_L$ is forced whenever $e>0$: a point covered only by $P_L$ gives $v(g_{P_L})\ge e$, hence $v(g_s)\ge e$ for all $s$ and $e=0$); (v) all other pairs can be made rigid while the depth stays $2L$: take $X_t$ of codimension $2$ in $Q_t$, $Q_t$ a hyperplane of $P_t$ ($t<L$), $X_1$ a hyperplane of $P_0$, real constant $\tau_{P_t}$ and $\tau_{Q_t}=\tau_{P_t}(-1)^{1+(1+\ell_1)(1+\ell_2)}$ with $X_t=\{\ell_1=\ell_2=0\}\subseteq Q_t$.

## Description

Corrects [[S0129]], whose last clause claimed that every pair can be made rigid. For an integral target of depth $2L$ the unit piece $P_L$ has no private points ([[S0126]]), so $P_L=Q_L$ as sets, and the ratio of the two phases takes exactly two values, constant on the flat $X_L$ and on its complement; hence $\tau_{P_L}\mathbf 1_{X_L}$ lies in the two-dimensional span of the top pair ([[S0110]](iii): $k=2$ with three rays for the codimension-2 phase, a Pauli pair with six rays for the codimension-1 phase of [[S0055]]). The remaining clauses are those of [[S0129]] with the cover structure stated explicitly; (ii)-(iii) use [[S0500]](a),(c) (flat atoms are rays). In the construction (v) the piece dimensions are consecutive integers, so disjoint non-adjacent pairs are never Pauli pairs, and the adjacent overlaps are $|\langle P_t,Q_t\rangle|=2^{-3/2}$ ($t<L$), $|\langle P_{t-1},Q_t\rangle|=2^{-3/2}$, $|\langle P_{t-1},P_t\rangle|=2^{-2}$ ($t<L$) or $2^{-3/2}$ ($t=L$), all rigid by [[S0122]]. Consequence for [[S0131]]: pairwise rigidity fails for every chain-type web already at the top pair, so chains are excluded from rigid spans by the pair test alone.

## Evidence

`attacks/round28-amax/04-referee-r25-02.md` (section S0129); `scripts/r28_04_chain_atoms.py` ($L=1$ on 4 qubits: top pair 3 rays, other pairs 2 rays, span 8 rays, $\mathbf 1_{X_1}$ in the span, target $i\mathbf 1_H$ integral of depth 2); round 25 route 02 Prop 4.5 for (i)-(iii).

## History

- 2026-10-07 created in round 28 route 04 (referee of round 25 route 02) as the corrected form of S0129.
- 2026-10-30 Edge S0110 re-pointed to S4181: a flat level set gives a third ray, clause (iii) or (iv); see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R25.md`): Minor. (i)-(v) re-derived, (v) built explicitly. Two slips: $B$ must be independent, as "two-dimensional" in (iv) presupposes; the parenthetical in (iv) needs $\min_sv(g_s)=0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
