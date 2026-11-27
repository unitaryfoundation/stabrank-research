---
id: S33297
aliases: [S33297]
kind: theorem
title: IL3 (S33292) and IL4 (S33293) together imply chi(D^n_4) = Omega(n^3), hence S0622 at k = 4
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0311]
assumes: [S33292, S33293]
concludes: [S0622]
related: [S0623, S33294, S33295]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, fourth-layer, growth-law, reduction, super-quadratic]
lean:
statement_sha: 17ca04c3bbdd9f36
---

## Statement

If [[S33292]] and [[S33293]] hold, then there is $c>0$ with $\chi(D^n_4)\ge c\,n^3$ for all large $n$. So [[S0622]] holds with $k=4$ and every $\epsilon<1$.

## Description

Reduction card. It uses no input at layer 2 beyond the linear bound [[S0311]]. By [[S33294]], $\chi(D^m_3)\ge c_3m^2$ for $m\ge m_1$. Telescoping IL4 from $N=\max(n_0,m_1+1)$ gives $\chi(D^n_4)\ge\epsilon c_3\sum_{m=N}^{n-1}m^2$, which is cubic in $n$. Each increment law raises the exponent by one (route file, Lemma 1.7.3), so two of them on top of the linear second layer already pass $2$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
