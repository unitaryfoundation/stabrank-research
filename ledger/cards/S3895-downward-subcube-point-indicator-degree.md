---
id: S3895
aliases: [S3895]
kind: lemma
title: Point-indicator degree k on downward coordinate k-subcubes of the free cone
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2560, S2620, S2621, S2741]
assumes: []
concludes: []
related: [S3040, S3896, S3897]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [round35, dicke, downward-subcube, point-indicator-degree, free-cone]
lean:
statement_sha: ea842449b8c05a5d
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 3$, $c_l \in \mathbb{C}^\times$), fix $T_* \ge 0$, let $L$, $H$, $U_{\le T_*}$, $C_T^H$, $g_T^H$ be as in [[S2621]], let $T \subseteq H$ be non-empty with $0 \in A_T$ and free cone $C_0(A_T)$ ([[S2560]]), let $P_T^{\ne 0} := \mathbf{1}_{g_T^H \ne 0}$ on $A_T$, and put $D_T^{\mathrm{rel}} := 2(\rho_T - 1) + r_{\lambda, \mathrm{rel}}(T)$ ([[S2620]]). For $S \in \binom{C_0(A_T)}{k}$ let $Q_S := \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq S\}$. Then $Q_S \subseteq A_T$ and $\mathbf{1}_{\Lambda_k}|_{Q_S}(y) = \prod_{i \in S} y_i$ has exact $\mathbb{F}_2$-degree $k$. If $Q_S \subseteq C_T^H \setminus U_{\le T_*}$, then $P_T^{\ne 0}|_{Q_S}(y) = \prod_{i \in S} y_i$; this is impossible when $D_T^{\mathrm{rel}} < k$, and impossible when $|T| \le 3$.

## Description

Successor of clause (1) of S3040, which is correct (R13). S3040 is deprecated for a false link in clause (2).

Proof: $\mathbf{1}_S$ is the only point of $Q_S$ of weight $k$. On $C_T^H \setminus U_{\le T_*}$, S2621(1) gives $P_T^{\ne 0} = \mathbf{1}_{\Lambda_k}$. The degree of $P_T^{\ne 0}$ is $\le D_T^{\mathrm{rel}}$ by S2620. For $|T| \le 3$, S2741(2): vanishing on the weights $\le 2$ of $Q_S$ forces $g_T^H(\mathbf{1}_S) = 0$.

## Evidence

- `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md`, Lemma 1.1(1).
- `attacks/round35-repair/referee-R13.md`, S3040 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3040(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. Lemma 1.1(1) checks: S2621(1), S2620 degree, S2741(2) for $\lvert T\rvert\le3$ (rechecked by hand). |
