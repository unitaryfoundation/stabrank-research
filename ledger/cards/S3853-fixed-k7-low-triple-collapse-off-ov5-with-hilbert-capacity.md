---
id: S3853
aliases: [S3853]
kind: theorem
title: Fixed k=7 quartic-to-cubic low-triple collapse off Ov5 with Hilbert capacity
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2940, S3840, S3844, S3846, S4080, S4170]
assumes: []
concludes: []
related: [S2955, S2947, S2952, S3625, S3644, S0622]
proofs: [attacks/round35-repair/W2-D-note.md#sec-5]
referees: [attacks/round37-referee/referee-R01.md]
superseded_by:
tags: [dicke-k7, low-triple-absorption, conditional-bound, successor]
lean:
statement_sha: ea1f813a18b8fab6
---

## Statement

Take `S3846` with $k=7$, $e_{\mathrm{sh}}=0$, $\mu_0=4$, $\bar e=4$, so $T_*=a_N+24$, and fix $d_3^*\ge T_*$. Let $\mathcal J$ be the set of inclusion-maximal hulls $F_*(T,a)$ with $(T,a)\in\mathcal L_4$ such that every $S\in\binom T3$ has $\dim A_S>d_3^*$. For every $E\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T_*}$,
$$\binom n7\le\Big(M+2\binom M3\Big)D_7(d_3^*)+|\mathcal J|\,D_7(T_*)+h_E(7),$$
with $D_7(d)=\sum_{j\le7}\binom dj$. Consequently, if $d_3^*\le C\log_2n$, $|\mathcal J|\le C'M^3$ and $h_E(7)\le(1-\delta)\binom n7$ for some $\delta>0$, then $M=\Omega_{\delta,C,C'}\big(n^{7/3}/(\log n)^{7/3}\big)$.

## Description

Successor of clause 2 of S2955, with $D_7$ the true capacity and "unpaired" replaced by "not zero-residual" (S3846). R09 recorded the $\delta=2$ gap: high 3-cell corrections can be non-zero on domino-paired fibres, so "all domino-paired 4-cells are eliminated at zero closure cost" is not proved. Each triple contributes one flat $A_S$ of capacity $D_7(d_3^*)$ if $\dim A_S\le d_3^*$, and otherwise at most two low hulls of capacity $D_7(T_*)$ (`S2401`), hence the term $2\binom M3$. The parenthetical of the route that the hypothesis on $|\mathcal J|$ is guaranteed in the Overlap-4-Clean regime is not on the sealed card and is not claimed here.

## Evidence

`attacks/round35-repair/W2-D-note.md#sec-5`.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 2 of S2955.
- 2026-10-30 attacks/round36-referee/Z1-report.md: at most two fibres per triple, from S4080(5).
- 2026-10-30 $k=7$: the union form reruns S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R01.md`): Correct. Case check for $m_0\le4$ covers every point off $Y\cup E$; each triple costs at most $2D_7(d_3^*)$; S4170(3) closes. Rate holds under the hypotheses on $d_3^*$ and $|\mathcal J|$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
