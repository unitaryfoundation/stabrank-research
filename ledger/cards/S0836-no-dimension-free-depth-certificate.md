---
id: S0836
aliases: [S0836]
kind: proposition
title: no dimension-free depth certificate; character-integral functionals on a d-flat have denominators up to 2^d
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100]
related: [S0423, S0424, S0740]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md, attacks/round36-referee/referee-N40.md]
superseded_by:
tags: [certificate, duality, relaxed, round29]
statement_sha: 3214163e63072f12
---

## Statement

(i) For integral $t\ne0$ and $a\ge1$ there is no $\psi\in R^{2^n}$ with $\psi(t)\ne0$ and $v(\psi(s))\ge a+v(\psi(t))$ for every stabilizer state $s$ on $n$ qubits. (ii) For a flat $E$ of dimension $d$, a functional $\psi$ on $\mathbb Q(i)^E$ takes $R$-values on all character states $\chi_\xi\mathbf 1_E$ iff $2^d\psi\in\widehat{R^E}$ (Fourier image), and $\psi=2^{-d}\mathbf 1_E$ shows that denominators $2^d$ occur.

## Description

(i) Point states: $t=\sum t(x)\delta_x$. So a certificate of relaxed depth $\ge a$ ([[S0240]] applied to every $V'$ of dimension $\le K$) must use $K$, as the counting proof of [[S0740]] does through its low cover. (ii) Fourier inversion. The log bound [[S0424]] comes from separating configurations ([[S0423]]) that exist only because few characters are present, not from bounded denominators, so it does not give lower bounds for enlargements.

## Evidence

`attacks/round29-depth/11-enlargement.md` Propositions C.1, C.2.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct after fix by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 10). Statement corrected before first build: (i) lacked the normalisation $\psi(t)\ne0$ of [[S0240]](2) and was false for $\psi=0$ (both sides $+\infty$); old "no $\psi\in R^{2^n}$ with $v(\psi(s))\ge\dots$", new "no $\psi\in R^{2^n}$ with $\psi(t)\ne0$ and $v(\psi(s))\ge\dots$". (ii) re-derived (Fourier inversion; $\psi=2^{-d}\mathbf 1_E$). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Correct. (i) Point states give $v(\psi(t))\ge a+v(\psi(t))$, impossible for $\psi(t)\ne0$. (ii) Fourier inversion with the unnormalised transform; $2^{-d}\mathbf 1_E$ takes values $0,\pm1$ on characters. |
- 2026-10-30 Referee N40: neither sealed clause invokes them. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
