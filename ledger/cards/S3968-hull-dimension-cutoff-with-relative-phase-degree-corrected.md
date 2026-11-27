---
id: S3968
aliases: [S3968]
kind: theorem
title: Downward-induction hull dimension cutoff with relative-phase degree, raised by 3(m-1)
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S2621, S2820, S2824, S3964]
assumes: []
concludes: []
related: [S3144, S2825, S3967]
proofs: [attacks/round35-repair/W2-I-note.md#sec-5]
referees: [attacks/round37-referee/referee-R30.md]
superseded_by:
tags: [round35, Dicke, active-cell, layer-hull, downward-induction, relative-phase]
lean:
statement_sha: 7b140ba6fba270da
---

## Statement

In the setting of `S3964`, let $\mu_0 \ge 1$, $1 \le |T| \le \mu_0$, and define $\bar{d}^{\mathrm{hull}}$ on $\{1, \dots, \mu_0 + 1\}$ by
$$\bar{d}^{\mathrm{hull}}(\mu_0 + 1) := T_*, \qquad \bar{d}^{\mathrm{hull}}(m) := \bar{d}^{\mathrm{hull}}(m + 1) + (k + 1) + 3(m - 1) + \lceil \log_2 M \rceil + 1.$$
If every $T' \supsetneq T$ in $H$ meeting $(A_T^{(k)} \setminus \Lambda_k) \setminus U_{\le T_*}$ satisfies $\dim(A_{T'} \cap A_T^{(k)}) \le \bar{d}^{\mathrm{hull}}(|T| + 1)$, then
$$\dim A_T^{(k)} \le \bar{d}^{\mathrm{hull}}(|T|) \qquad \text{and} \qquad |A_T \cap \Lambda_k| \le D_k\big(\bar{d}^{\mathrm{hull}}(|T|)\big).$$

## Description

Replaces S3144(2), which is refuted. In closed form $\bar{d}^{\mathrm{hull}}(m) = d^{\mathrm{hull,rel}}_{\mathrm{cut}}(m) + 3(m - 1)$. The sealed formula has value $T_* - 3\mu_0$ at $m = \mu_0 + 1$; the example of `attacks/round35-repair/referee-R17.md` ($k = 3$, $T_* = 1$, $\mu_0 = |T| = 16$, $n = 23$) has $d^{(3)}(A_T) = 20 > 18$. The route's step is right: S2825 with degree $3(|T| - 1)$ from S2620 in place of $3|T|$, using S2824(2).

This is a single step. A full downward induction needs its hypothesis at the next level for all supersets, so it inherits the base hypothesis of S2825(2). The last sentence of S2825(2) has the gap R16 records under its collateral notes; this card does not state an induction. For fixed $\mu_0$, $k$ and $T_* = O(\log nM)$ the bound is $O_{\mu_0, k}((\log nM)^k)$, the sealed conclusion.

## Evidence

`attacks/round35-repair/W2-I-note.md`, section 5; route 43, section 5, proof of Theorem 5.1(2).

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3144(2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R30.md`): Correct. W2-I section 5 proves the step. Recursion and base match the sealed definition, $\bar d^{\mathrm{hull}}(m+1) \ge T_*$, count $\le M 2^{\bar d^{\mathrm{hull}}(m+1)}$ gives $d \le \bar d^{\mathrm{hull}}(m) - 1$. |
