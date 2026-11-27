---
id: S33531
aliases: [S33531]
kind: proposition
title: l2 identity for W decompositions - m <= ||c||^2 sum |A_t cap E_m|^2 2^(-dim), so high-dimensional decompositions need large l2 coefficient mass and an l2 bound gives the mass form WM
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33122, S33230, S33530, S33532, S33536]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md]
referees: [attacks/round52-first-rungs/35-referee-30.md]
superseded_by:
tags: [W-state, NORM-BASED, gram, stability]
lean:
statement_sha: e29929dde4248298
---

## Statement

Let $S$ be a finite set of stabilizer states on $m$ qubits, $\hat t$ the normalized states, $A_t$ their supports, $d_t=\dim A_t$, $E_m=\{e_1,\dots,e_m\}$, and $m^{-1/2}\mathbf 1_{E_m}=\sum_{t\in S}\hat c_t\hat t$. Then (i) $m\le\|\hat c\|_2^2\sum_{t\in S}|A_t\cap E_m|^22^{-d_t}$; (ii) if $\Delta=\max_t\sum_{t'\ne t}|\langle\hat t,\hat t'\rangle|<1$ then $\|\hat c\|_2^2\le(1-\Delta)^{-1}$; (iii) if all $d_t\ge D\ge2$ then $\|\hat c\|_2^2\ge\frac m{|S|}\frac{2^D}{(D+1)^2}$; (iv) if $|S|\le m$ and $\|\hat c\|_2^2\le C$ then $\sum_{t:\,d_t\le w}2^{-d_t}\ge\frac m{(w+1)^2}\bigl(\frac1C-(w+2)^22^{-w-1}\bigr)$ for every $w\ge1$.

## Description

Proposition 2 of the route file. NORM-BASED. (i) is Cauchy–Schwarz on $1=\sum_t\hat c_t\langle\hat W,\hat t\rangle$ with $|\langle\hat W,\hat t\rangle|\le|A_t\cap E_m|2^{-d_t/2}m^{-1/2}$; (ii) is the Schur test. Meaning: a decomposition of $W_m$ by terms of dimension $\ge D$ needs normalized coefficients of $\ell^2$-mass about $2^{D+1}/D^2$ (heavy cancellation), so a bound on $\|\hat c\|_2$ for near-optimal decompositions gives W-stability in the mass form (S33536). Calibration: pairings and $W_4$-blocks have $\|\hat c\|_2^2=1$, the $5$-gadget families of S33000 have $\|\hat c\|_2^2\to2$.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.3.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/35-referee-30.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
