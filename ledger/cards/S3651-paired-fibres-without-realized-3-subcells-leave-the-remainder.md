---
id: S3651
aliases: [S3651]
kind: theorem
title: Paired 4-cell fibres without a realized 3-subcell leave the ambient-low remainder
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S0420, S0425, S2240, S2260, S2462, S2682, S2940, S2941, S2952, S3640, S2400, S4170]
assumes: []
concludes: []
related: [S3284, S3302, S3640, S3641, S2943, S2954, S2955]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round37-referee/referee-R03.md]
superseded_by:
tags: [dicke-layer, 4-cell, domino, zero-crosstalk, closure]
lean:
statement_sha: 51b31c3bb23399e9
---

## Statement

In the setting of S3640 write $e_l=-v_\varpi(c_l)$ and $\equiv_{\mathrm{sh}}$ for the relation of S2952. Let $\mathcal D$ be the union of the sets $\Omega^\circ_{Q,a}$, $Q=\{l_1,l_2,l_3,l_4\}\in\binom{H_{\mathrm{deep}}}4$, such that either (A) $e_{l_1}=e_{l_2}\ge e_{l_3}+3$, $e_{l_3}=e_{l_4}$ and $l_1\equiv_{\mathrm{sh}}l_2$; or (B) $e_{l_1}=\dots=e_{l_4}\ge e_{\mathrm{sh}}+3$, $l_1\equiv_{\mathrm{sh}}l_2$, $l_3\equiv_{\mathrm{sh}}l_4$, and $\tau_{l_2}=-\tau_{l_1}$, $\tau_{l_4}=-\tau_{l_3}$ on $\Omega^\circ_{Q,a}$. Then the conclusion of S3640 holds for every $E\subseteq\mathbb F_2^n$ containing $U_{\le T}\cup\mathcal R_3\cup(\mathcal R_4\setminus\mathcal D)\cup(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T})$.

## Description

The sound part of clause (iv) of S3284 and of S3302(3). Run the proof of S3640 with the coefficients of S2952 in place of those of S2343; S2952(1) gives the same depth and the same agreement off $U_{\le T}\cup\mathrm{Ov}_3$. A fibre in $\mathcal D$ has no realized 3-subcell: in (A) by S2344(1) and S2682(2), in (B) by S2344(2). So no 3-cell correction is active on it, and the pair web alone equals $\mathbf 1_{\Lambda_k}$ there by S2952(2),(3), at off-layer points too.

The restriction to $\delta\ge3$ is the point. At $\delta=2$ the subcell $\{l_1,l_2,l_3\}$ can be realized and its high correction need not vanish on the paired fibre (referee R09 on S2954, S2955). So "all domino-paired 4-cells are eliminated" stays unproved at $\delta=2$. The Type $(2+1+1)$ clause of S3284 used S3089, found Wrong by referee R15; only S2943(3), emptiness of coherent cells at $\delta_{13}\ge3$, survives and needs no pruning.

The same replacement holds in S3641 and S3644: read $\mathcal R_4\setminus\mathcal D$ for $\mathcal R_4$ throughout. Any bound on their remainders may therefore be read with $\mathcal D$ removed.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 3, Theorem 3.1.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Sound part of S3284(2)(iv) and S3302(3).
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the Description uses S2344(1),(2), both of which are S2400(1),(2); the Statement does not cite S2344.
- 2026-10-30 $k\ge2$: reruns the pairing, S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R03.md`): Minor. Empty 3-subcells, pair-web value and pairing at depth $e_{\mathrm{sh}}+4$ all check directly. Slip: S2952, S2682 need $\varpi^3$-normalization, absent from S3640's setting; repaired below, $\mathcal D$ only grows. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
