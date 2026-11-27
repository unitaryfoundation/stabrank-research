---
id: S3963
aliases: [S3963]
kind: theorem
title: Free-cone-free hull layer bound in outer form D_{k-1}(d) + (s_max - 1)/k binom(d, k-1)
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S3962]
assumes: []
concludes: []
related: [S3141, S3145, S3962]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round37-referee/referee-R30.md]
superseded_by:
tags: [round35, Dicke, layer-hull, degree-drop]
lean:
statement_sha: 04dcf5235325cc52
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), $d := \dim A^{(k)}$, $s_{\max} := s_{\max}^{(k)}(A)$ (with $s_{\max} := 1$ when $r_1 = k$). Then
$$|A \cap \Lambda_k| \le D_{k-1}(d) + \frac{s_{\max} - 1}{k} \binom{d}{k - 1}.$$

## Description

The outer bound of S3141(2) and (3); the coordinator's `superseded_by` for S3141 and S3145 names this card. For $r_1 = 0$ it is S3962 with the indicator dropped. For $r_1 \ge 1$ it is $|A \cap \Lambda_k| \le D_{k - r_1}(d) \le D_{k-1}(d)$ from S2820(3), and the second term is non-negative. So the bound is not derived from S3962 at $r_1 \ge 1$, and that is the link S3141 got wrong.

S3141(3) is the instances $k = 3, 5, 7$; at $k = 3$ the right side is $1 + d + \frac{s_{\max} + 2}{3}\binom{d}{2}$. At $k = 3$ it is also the first term of the minimum in sealed S3145(2), which holds for every $r_1$; the second term holds only for $r_1 = 0$, and that is S3959.

## Evidence

Route 43, section 2, last sentence of the proof of Theorem 2.1. Referee: `attacks/round35-repair/referee-R17.md`, S3141, S3145.

## History

- 2026-10-30 created in round 35 by agent W2-I from S3141(2), outer bound, and S3141(3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R30.md`): Correct. $r_1 = 0$ is S3962 at $k' = k$ with the indicator dropped; $r_1 \ge 1$ is S2820(3), second term non-negative. $r_1 = k$ forces $d = 0$, value 1. |
