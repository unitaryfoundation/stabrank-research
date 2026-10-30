---
id: S3732
aliases: [S3732]
kind: theorem
title: a deep two-strand lift in V in regime (R) with gamma a unit is unit-scalar, so chi(c) <= 2L+3
status: proved
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0921, S1542, S2282, S3729, S3730, S3731]
assumes: []
concludes: []
related: [S3535, S2283, S1546, S1322]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: []
superseded_by:
tags: [lossless-lifts, two-strand-chain, round35]
lean:
statement_sha: 2d0411d3580c66e8
---

## Statement

In the setting and under the hypothesis of [[S3729]], if $\gamma\in\mu_4$ then $\sigma_l\in\mu_4$ for all $l\in\mathcal B$, $c(x)\in\{0\}\cup\mu_4$ for all $x$, and $\chi(c)\le2L+3<4L+2$.

## Description

The part of [[S3535]] that survives, with a different proof. The root's proof applied the bound of [[S3528]] to a pulled-back $0/1$ vector, which fails: two-strand spans contain deep $0/1$ vectors ([[S0663]], [[S0924]]). Its model also had the wrong number of pieces. The working lever is [[S0921]] through [[S1542]]: $\gamma\in\mu_4$ gives singleton fibres over the atom ([[S3730]]), hence $d=0$ and unit $\sigma_l$ ([[S3731]]), so the lift is unit-scalar and [[S1542]] applies. For $\delta=2$ the hypothesis (b) of [[S3729]] holds for every $\gamma\in\mu_4$ since $B_z(0)\subseteq2\mathbb Z[i]$, so this adds the case $\gamma\in\mu_4$ to [[S2283]](1), which excludes the other values $\gamma\not\equiv0$ mod $2$ outside $\mu_4\varpi^{\mathbb Z_{\ge0}}$.

Scope: lifts in $V$ with $\gamma\in\mu_4$ only. The values $\gamma=0$ and $v_\varpi(\gamma)\ge1$, and lifts not in $V$, stay open. [[S1546]] and [[S1322]] are not settled.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 6. New in this repair note; not in route 14. Needs a referee.

## History

- 2026-10-30 created in round 35 by agent succ-14.
