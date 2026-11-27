---
id: S3897
aliases: [S3897]
kind: lemma
title: Lucas degree law for the layer indicator on free-cone coordinate subcubes
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2560, S2620, S2621, S3895]
assumes: []
concludes: []
related: [S3040, S3045]
proofs: [attacks/round35-repair/W2-F-note.md#sec-6]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [round35, Dicke, lucas-theorem, free-cone, reed-muller]
lean:
statement_sha: 5d3b3214389993fa
---

## Statement

In the setting of [[S3895]], let $J \subseteq C_0(A_T)$ with $|J| = r \ge k$ and $Q_J := \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq J\}$. Then
$$\deg_{\mathbb{F}_2}\!\big(\mathbf{1}_{\Lambda_k}|_{Q_J}\big) = \max\!\left\{w \in \{k, \dots, r\} : \binom{w}{k} \equiv 1 \pmod 2\right\} \ge \max\!\left(k,\; 2^{\lfloor \log_2 r \rfloor} - 1,\; r - k\right),$$
and if $r \ge D_T^{\mathrm{rel}} + k + 1$, then $Q_J \not\subseteq C_T^H \setminus U_{\le T_*}$.

## Description

Successor of clause (3) of S3040. The clause is true; the route's proof of the lower bound is not (it fails at $k = 3$, $r = 31$ and at $r = k = 3$, R13), so `proofs` points at the replacement. The ANF coefficient of $\prod_{i \in I} y_i$ is $\binom{|I|}{k}$ modulo 2 by Moebius inversion. For $w_{\max} \ge r - k$ take the bitwise OR of $r - k$ and $k$; for $w_{\max} \ge 2^b - 1$ take $2^b - 1$ if it is $\ge k$.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 6.
- `attacks/round35-repair/referee-R13.md`, S3040 note.
- Tested for $k \in \{3, 5, 7\}$, $r \le 10$ in `scripts/r31_38_free_cone_global_elimination_check.py` (S3045, clause 3).

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3040(3).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. W2-F section 6: Moebius gives exact degree, OR construction gives $r-k$, split on $k$ gives $2^b-1$; consequence by S2621, S2620. |
