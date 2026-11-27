---
id: S3890
aliases: [S3890]
kind: theorem
title: Parity subcube dichotomy at degree function psi-star
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S3020, S4161]
assumes: []
concludes: []
related: [S3028, S2885]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-5, attacks/round35-repair/referee-R12.md]
referees: [attacks/round37-referee/referee-R29.md]
superseded_by:
tags: [round35, Dicke, parity-subcube, degree-reset]
lean:
statement_sha: fee6e4b0ac500b74
---

## Statement

In the setting of [[S2885]], with $T_* \ge k$, $\mathcal{P}_v(x_0) = x_0 + \mathrm{Even}(C_v(A_T))$, $s_v = |C_v(A_T)|$, $s_v - 1 > T_*$, $s_{\mathrm{full}} := |\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H|$ and $\psi_*$ as in [[S3020]]: if $2^{s_v - 2 - \psi_*(s_{\mathrm{full}})} > \binom{s_v}{r_0} + |L(\mathcal{P}_v(x_0))| 2^{T_*}$ and $g_{\mathrm{full}, \mathcal{P}_v(x_0)}^H \not\equiv 0$ on $\mathcal{P}_v(x_0)$, then there exists $l' \in H \setminus \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ with
$$1 \le \mathrm{codim}_{\mathcal{P}_v(x_0)}(A_{l'} \cap \mathcal{P}_v(x_0)) \le \psi_*(s_{\mathrm{full}}) + \lceil\log_2 M\rceil + 1.$$

## Description

Successor of clause (3) of S3028, which is correct. The hypothesis $s_v - 1 > T_*$ is added so that the sectors of S3020 are defined on $\mathcal{P}_v(x_0)$; R12 notes that the case $s_v - 1 \le T_*$ is vacuous.

Proof: S3020(2) on $F = \mathcal{P}_v(x_0)$, $d = s_v - 1$, with $D_k(d)$ replaced by $|F \cap \Lambda_k| = \binom{s_v}{r_0}$ (S2885(1)), which is all its proof uses; Branch A is excluded by hypothesis.

## Evidence

- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 5.2(3).
- `attacks/round35-repair/referee-R12.md`, S3028 note, clause (3).

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3028(3).
- 2026-10-30 Uses the slice count $\binom{s_v}{r_0}$ and the setting, which stand in S4161, attacks/round36-referee/Z9-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R29.md`): Correct. S3020(1) on $F=\mathcal P_v(x_0)$, $d=s_v-1$, with S4161(1) for the layer count, then Kraft and averaging. The hypothesis forces $d\ge\psi_*(s_{\mathrm{full}})+2$, so S3020(1) applies. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
