---
id: S3733
aliases: [S3733]
kind: theorem
title: a deep two-strand vector with nonzero gamma and a lift in V through the all-ones functional has gamma = 1 and chi(c) <= 2L+3
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S4291, S4292, S4293, S4295]
assumes: []
concludes: []
related: [S3535, S2283, S1546, S1322, S4403, S4404]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: []
superseded_by:
tags: [lossless-lifts, two-strand-chain, round35]
lean:
statement_sha: 5d1a4fb35942711e
---

## Statement

Let $V$, $c$, $\gamma$ be as in [[S3729]] and let $\tilde t\in\{0,1\}^{2^{n+k}}$ be a lift of $c$ in $V$ through $\varphi=\mathbf 1_k$. If $\gamma\ne0$ then $\gamma=1$ and $\chi(c)\le2L+3<4L+2$.

## Description

For $\varphi=\mathbf 1_k$ the condition (a) of [[S3729]] is automatic when $\gamma\ne0$: $c(x)=0$ forces $\tilde t(x,\cdot)=0$ by non-negativity, so $\mathrm{supp}(b_z)\subseteq\mathrm{supp}(c)\subseteq S_V$ (as remarked in [[S2282]](2)). Then [[S3730]] gives $\gamma=1$ and [[S3732]] applies. So [[S2283]](2) extends from $\gamma\notin\{0,1,2,\dots,2^k\}$ to every $\gamma\ne0$, for deep $c$ with $\chi(c)=M$. What remains of the question [[S1546]] at $\varphi=\mathbf 1_k$ is $\gamma=0$ and lifts not in $V$. [[S1322]] is not settled.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 6. New in this repair note; not in route 14. Needs a referee.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 Needs gamma=1 in regime (a), which rested on the false S3730. Missing step: support preservation for all-ones lifts, or a direct proof of gamma=1. attacks/round36-referee/Y13-report.md.
- 2026-10-31 Open without (S). S4404 has $\gamma=1$ and $c=2$ somewhere, so S0921 cannot give the bound. Missing lemma in attacks/round38-prove/P09-report.md.
