---
id: S3626
aliases: [S3626]
kind: lemma
title: Dimension caps of cells with an unselected atom - T_3+2 at 3-cells, T_4+3 at 4-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2940, S3622, S3623, S3624]
assumes: []
concludes: []
related: [S3266, S3264, S3272]
proofs: [attacks/round35-repair/succ-01-note.md#sec-4]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [round35, ambient-subflat, dimension-cap]
lean:
statement_sha: a2af8e21fa9674c1
---

## Statement

In the setting of S3624 with $\mu_0=4$, let $T_3=T_*(e_{\mathrm{sh}}+2)+\Delta_3$ and $T_4=T_*(e_{\mathrm{sh}}+4)+\Delta_4$. If a $3$-cell $S$ has an active atom outside $\mathcal H_3$, then $\dim A_S\le T_3+2$. If a $4$-cell $Q$ has an active atom outside $\mathcal H_4$, then $\dim A_Q\le T_4+3$, and $\dim A_Q\le T_*(e_{\mathrm{sh}}+2)+\Delta_4+3$ if that atom is not a Hadamard atom of S3622.

## Description

Replaces the caps of S3266, S3264 and S3272(2). An atom outside $\mathcal H_m$ has $\dim A_{Q,a}\le T_*(e(Q,a))+\Delta_m$; the depth bounds of S3623 give $e\le e_{\mathrm{sh}}+2$ at level 3 and at non-Hadamard 4-atoms, $e\le e_{\mathrm{sh}}+4$ at Hadamard 4-atoms; and $\dim A_{Q,a}\ge\dim A_Q-(|Q|-1)$.

The cap of S3266 at 3-cells, $T_*^{(3)}+1$, is off by one for these webs: the level-3 flats carry both relative parity equations, because the 4-cell level needs vertical containment. Dropping a locked equation (S3260(2)) is possible only at the top level, and only lowers a cap by $r_{\mathrm{lock}}$; that variant is not carded, since no exponent depends on it.

The $+3$ at 4-cells is the unreduced ambient cap; route 01's $+2$ needs the lock of S2943(2) on the whole of $\Omega_Q^\circ$ and a top-level reduced flat. Its threshold $T_*(e_{\mathrm{sh}}+3)$ is not available: S3622 gives $e_{\mathrm{sh}}+4$ on Hadamard atoms.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 4, "Caps".

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of the caps in S3266 and S3272(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Correct. An unselected atom has $\dim A_{Q,a}\le T_*(e)+\Delta_m$; the S3623 depth clause gives $e\le e_{\mathrm{sh}}+2$ or $+4$; atoms are fibres of an affine map to $\mathbb F_2^{\lvert Q\rvert-1}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
