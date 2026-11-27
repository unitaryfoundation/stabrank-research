---
id: S35907
aliases: [S35907]
kind: theorem
title: reduction - wall removal TS (S35906) gives gamma(m,m) >= m^(1+kappa)/(4 C^(2+kappa)), hence chi(D^n_2) >= n^(1+kappa/2) for large n (S1125)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0004, S0314, S0320, S35903]
assumes: [S35906]
concludes: [S1125]
related: [S35908, S0338]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: [attacks/round54-second-layer/05-referee-04.md]
superseded_by:
tags: [reduction, W-state, second-layer, operator-picture, round54]
lean:
statement_sha: fd6e62d104bbd645
---

## Statement

If the answer to [[S35906]] is yes with constants $C,\kappa,m_0$, then $\gamma(m,m)=\chi(W_m\otimes W_m)\ge m^{1+\kappa}/(4C^{2+\kappa})$ for all $m\ge m_0$, and $\chi(D^n_2)\ge n^{1+\kappa/2}$ for all large $n$; in particular [[S1125]] holds with $\epsilon=\kappa/2$.

## Description

Apply [[S35903]](1) to the wall-free $T'$ with $D=\lfloor m'^{1-\kappa}\rfloor$: $C|T|\ge|T'|\ge m'\lceil m'/2\rceil/(D+1)\ge m'^{1+\kappa}/4\ge(m/C)^{1+\kappa}/4$. S35903 does not need $T'$ to be optimal. Then $\chi(D^n_2)\ge\chi(D^{n'}_2)\ge\gamma(n'/2,n'/2)$ with $n'=2\lfloor n/2\rfloor$, by [[S0314]] and [[S0320]].

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 2, Proposition 7.

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
