---
id: S0060
aliases: [S0060]
kind: theorem
title: F2 shadow (Thm 10.13): rho_2(1_{Lambda_k}) = Omega((n/log n)^k)
status: refereed
priority: archived
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041, S0047]
proofs: [attacks/round24-k5/10-exact.md]
referees: [attacks/round24-k5/11-referee-10.md, attacks/round36-referee/referee-N63.md]
tags: [exact, F2-shadow, Dicke]
statement_sha: 84105998c09312bc
---

## Statement

With $\rho_2$ the $\mathbb F_2$-shadow rank of the Dicke draft (`writeup/dicke/main.tex` l. 1527): $\rho_2(\mathbf 1_{\Lambda_k})\ge N/D_k(a_N+k)=\Omega((n/\log n)^k)$. In particular $\rho_2(\mathbf 1_{\Lambda_2})\ge(1-o(1))\,n^2/(4\log_2^2n)$.

## Description

Refutes the draft's rem:noevidence ([[S0061]]), which claimed $\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$; the draft's $n/2$ cap applies only to the derivative recursion. Caution (Prop 11.3): $\rho_2$ bounds $\chi$ only for 2-integral decompositions, so the shadow must not be read as evidence FOR a quadratic $\chi$. Thm F2cap in the draft remains correct, but its subsection title (l. 1525) and intro l. 150 are false as worded.

## Evidence

`attacks/round24-k5/REPORT.md` (REFEREED route 11 on 10); LaTeX corrections P1–P5 in `11-referee-10.md` §5, not yet applied.

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N63.md`): Correct. Thm 10.13 proves the bound for the $\rho_2$ of `main.tex` l. 1527; $N/D_2(a_N+2)\sim n^2/(4\log_2^2n)$ checked. $\Omega$ is for fixed $k$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
