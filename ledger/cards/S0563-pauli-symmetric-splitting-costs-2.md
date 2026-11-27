---
id: S0563
aliases: [S0563]
kind: proposition
title: Pauli-symmetric splitting - if PV = V then a_max(V) <= 2 + max(a_max(V_+), a_max(V_-))
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0101, S0205]
related: [S0203, S0105, S0131, S0426, S0565]
proofs: [attacks/round28-amax/02-bounds.md]
referees: [attacks/round28-amax/06-referee-r28.md, attacks/round36-referee/referee-N57.md]
superseded_by:
tags: [exact, 2-adic, lattice, Pauli, recursion]
statement_sha: a4c3ff52df6b9b0b
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned and $P$ a Pauli operator with $PV=V$; put $V_\pm=\tfrac12(1\pm P)V$. Then $V_+$ and $V_-$ are stabilizer-spanned (spanned by the vectors $s\pm Ps$, $s\in\Sigma(V)$, each a multiple of a stabilizer state of $V$ or $0$), $\dim V_++\dim V_-=\dim V$, $L_S(V_\pm)\subseteq L_S(V)$, and
$$a_{\max}(V)\ \le\ 2+\max\big(a_{\max}(V_+),a_{\max}(V_-)\big).$$

## Description

For $s\in\Sigma(V)$ either $P\in\pm S_s$ (then $s\pm Ps\in\{2s,0\}$) or $s\pm Ps$ are the stabilizer states of the Pauli pair $\mathrm{span}(s,Ps)\subseteq V$ ([[S0205]]). For $t\in L_V$, $t\pm Pt\in L_{V_\pm}$ since $P$ permutes coordinates up to $\mu_4$-phases, so $\varpi^{a_\pm}(t\pm Pt)\in L_S(V_\pm)\subseteq L_S(V)$ ([[S0101]]), and $2t=(t+Pt)+(t-Pt)$ with $v(2)=2$. The lattice version of the projection exchange [[S0203]]: a Pauli symmetry halves the problem at cost $2$. The cost is partly necessary: for $V_1$ of [[S0105]] and $P=X_2$ the eigenspaces are one-dimensional ($a_{\max}=0$) while $a_{\max}(V_1)=1$. It does not reduce general spans to rigid ones, since a non-rigid span need not have any Pauli symmetry (route file Section 4).

## Evidence

`attacks/round28-amax/02-bounds.md` Proposition 4.1.

## History

- 2026-10-06 created and proved in round 28 by route 02.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`), with $P$ read as a Hermitian Pauli ($P^2=I$), the reading under which $\frac12(1\pm P)$ are the eigenprojections; for $P^2=-I$ replace $P$ by $iP$.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N57.md`): Minor. Closes after two repairs: $P$ Hermitian, and $s\pm Ps=cw$ with $c\in R$, not a unit as the route says. Then $2\varpi^at\in L_S(V)$ and $\varpi^2=2i$ give the bound. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
