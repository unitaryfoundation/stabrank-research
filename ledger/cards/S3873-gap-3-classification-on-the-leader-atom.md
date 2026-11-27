---
id: S3873
aliases: [S3873]
kind: theorem
title: gap-3 third pieces of a leader pair, extinction and two-cell emptiness on the leader atom
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S3870, S3871, S3872]
related: [S3001, S2682, S2880]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md#thm-31, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round37-referee/referee-R29.md]
superseded_by:
tags: [project-b, leader-pair, extinction]
statement_sha: f69276709b783644
---

## Statement

In the setting of [[S3870]], let $\{l_1,l_2\}$ be a leader pair and $\mathcal T_3^{\ge3}:=\{l_3\in\mathcal T_3(l_1,l_2):e_1-e_3\ge3\}$. Then:

1. Every $l_3\in\mathcal T_3^{\ge3}$ has $e_3=e_{\mathrm{diff}}$ and $\Omega_{\{l_1,l_2,l_3\}}^\circ\subseteq Q_{12}(\zeta_{12})$. In particular $\mathcal T_3^{\ge3}=\emptyset$ if $e_{\mathrm{diff}}\le e_{\mathrm{sh}}$.
2. If $e_1\ge e_{\mathrm{sh}}+3$ and $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+1$, then $C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}=\emptyset$ and
$$Q_{12}(\zeta_{12})\setminus\bigl(U_{\le T_*}\cup\mathrm{Ov}_4(H_{\mathrm{deep}})\bigr)=\bigsqcup_{l_3\in\mathcal T_3^{\ge3}}\Omega_{\{l_1,l_2,l_3\}}^\circ.$$

## Description

Successor of S3001(2), first and third bullets. R11 confirms clause 2 of S3001, and it survives the false parity bullet. The threshold in part 2 is $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+1$, weaker than the sealed $e_{\mathrm{sh}}+3$; route Theorem 5.1(3) uses this form.

Proof. Part 1: [[S3872]], consequences. Part 2: at $x\in C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}$ with phase $\zeta$, [[S2240]](1) gives $\hat c_{12}(\zeta)\in\varpi^{-e_{\mathrm{sh}}}R$, so $e_{12}(\zeta)\le e_{\mathrm{sh}}$. By [[S3871]] and $e_1\ge e_{\mathrm{sh}}+3$ this forces $\zeta=\zeta_{12}$ and $e_{\mathrm{diff}}\le e_{\mathrm{sh}}$, a contradiction. A point of the left side has $T_{\mathrm{deep}}(x)\supseteq\{l_1,l_2\}$ of size at most $3$; the size $2$ is excluded, so $T_{\mathrm{deep}}(x)=\{l_1,l_2,l_3\}$, and $e_3=e_{\mathrm{diff}}\le e_1-3$ by [[S3872]](1), [[S3871]]. The reverse inclusion is part 1, and cells with different $T$ are disjoint.

The parenthetical of the sealed first bullet: if $C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$ then $\mathcal T_3^{\ge3}=\emptyset$. Indeed $\mathcal T_3^{\ge3}\ne\emptyset$ forces $e_1\ge e_3+3\ge e_{\mathrm{sh}}+4$, and part 1 gives $e_{\mathrm{diff}}=e_3\ge e_{\mathrm{sh}}+1$, so part 2 applies. Component-linked pairs are S2682(2).

No successor for two sealed items. The case $e_{\mathrm{diff}}\in\{e_{\mathrm{sh}}+1,e_{\mathrm{sh}}+2\}$ is S2880(3) directly, for the web of S2880 (connectivity is not needed). The composite piece on $H_{12}^{\mathrm{even}}$ with an anchor shift: the shift is one per component, it is not compatible with S3000's web as stated, and no card uses it (R12, note on S3005).

## Evidence

W2-E-note section 5. Route 36 Theorem 3.1(2), proof line 143.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S3001(2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R29.md`): Correct. S3872(1) and S3871 force the atom $\zeta_{12}$ and $e_3=e_{\mathrm{diff}}$; S2240(1) plus $e_1\ge e_{\mathrm{sh}}+3$, $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+1$ empties the 2-cell; the set identity follows from cell disjoi
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
