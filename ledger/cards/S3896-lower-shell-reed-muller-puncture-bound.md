---
id: S3896
aliases: [S3896]
kind: lemma
title: Lower-shell Reed-Muller puncture bound on a downward coordinate k-subcube
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2560, S2620, S2621, S3895, S4130]
assumes: []
concludes: []
related: [S3040, S3041, S3045]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md, attacks/round35-repair/referee-R13.md]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [round35, dicke, downward-subcube, reed-muller, free-cone]
lean:
statement_sha: 6015766994485f88
---

## Statement

In the setting of [[S3895]] with $T_* \ge k$, let $S \in \binom{C_0(A_T)}{k}$ with $\mathbf{1}_S \in C_T^H \setminus U_{\le T_*}$, write $U_T^H$ as in [[S2621]], and put $N_S := |\{y \in Q_S \setminus \{\mathbf{1}_S\} : g_T^H(y) \ne 0\}|$. Then $|(Q_S \setminus \{\mathbf{1}_S\}) \cap (U_{\le T_*} \cup U_T^H)| \ge N_S$, and:
- if $|T| = 1$, then $N_S = 2^k - 1$;
- if $|T| \in \{2, 3\}$, then $N_S \ge 2^{k-2} - 1$;
- if $D_T^{\mathrm{rel}} < k$, then $N_S \ge 2^{k - D_T^{\mathrm{rel}}} - 1 \ge 1$.

## Description

Corrected form of clause (2) of S3040. The sealed chain continued $2^{k - D_T^{\mathrm{rel}}} - 1 \ge 2^{k - 3(m-1)} - 1 \ge 1$ with $m = |T|$. Its last link is false for $D_T^{\mathrm{rel}} < k \le 3(m-1)$: at $m = 2$, $k = 3$, $D_T^{\mathrm{rel}} = 2$ it reads $0 \ge 1$, and $g = \frac12 + \frac12(-1)^{y_1 y_2}$ with the remainder in single points, at $\mathbf{1}_{\{3,4,5\}}$, realizes this case (R13). The middle term is deleted.

$T_* \ge k$ is added to match S2742. For $k = 3, 5, 7$ the second bound reads $\ge 1, 7, 31$.

Proof: on $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k$, $g_T^H = 0$ by S2621(1), and $Q_S \setminus \{\mathbf{1}_S\}$ misses $\Lambda_k$. For $|T| \in \{2, 3\}$, a cut-out polynomial of degree $\le 2$ from S2742(1) is non-zero at $\mathbf{1}_S$, so it has $\ge 2^{k-2}$ points on $Q_S$. For the third bound apply Reed-Muller distance to $P_T^{\ne 0}|_{Q_S}$.

## Evidence

- `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md`, Lemma 1.1(2).
- `attacks/round35-repair/referee-R13.md`, S3040 note.
- The Reed-Muller step of the second bound is tested in `scripts/r31_38_free_cone_global_elimination_check.py` (S3045, clause 3).

## History

- 2026-10-30 created in round 35 by agent W2-F, corrected form of S3040(2).
- 2026-10-30 The second bound uses the cut-out of S2742(1), which stands; re-pointed to S4130; attacks/round36-referee/Z6-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. Inclusion by S2621(1); three bounds by value $g(\mathbf 1_S)=1$, S4130(1) and Reed-Muller distance; $\ge1$ link now valid since $k-D\ge1$. |
