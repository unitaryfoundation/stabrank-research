---
id: S4343
aliases: [S4343]
kind: theorem
title: Layer slicing inequality for the shifted telescoped web - low unclean 3-atoms and 4-atoms and the unclean part of Ov5
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S0047, S3621, S3920, S4342, S3622]
assumes: []
concludes: []
related: [S3331, S3335, S3624, S3640, S3931]
proofs: [attacks/round38-prove/P03-note.md#s4343]
referees: [attacks/round38-prove/referee-Q05.md]
superseded_by:
tags: [round38, layer-slicing, hilbert-function, zero-crosstalk]
lean:
statement_sha: 28d48071b28aeea0
---

## Statement

In the setting of S4342, with $D_k$ as in S0041 and $h$ the Hilbert function of a subset of $\mathbb{F}_2^n$ (S0047),
$$\binom{n}{k} \le |L|\,D_k(T_*) + h_{\mathcal{E}_3}(k) + h_{\mathcal{E}_4}(k) + h_{\mathcal{O}}(k).$$
Moreover $h_{\mathcal{E}_3}(k) \le |\mathcal{R}_3|\,D_k(T^\flat(k, e_{\mathrm{cut}}))$ and
$$h_{\mathcal{E}_4}(k) \le |\mathcal{R}_4'|\,D_k(T^\flat(k, e_{\mathrm{cut}})) + |\mathcal{R}_4''|\,D_k(T_\#(e_{\mathrm{cut}} + 4)),$$
where $\mathcal{R}_4''$ is the set of Hadamard atoms in $\mathcal{R}_4$ and $\mathcal{R}_4' := \mathcal{R}_4 \setminus \mathcal{R}_4''$.

## Description

The slicing form of S4342. By S4341 the atoms of $\mathcal{R}_4''$ are Type $(4)$ at depths $e_{\mathrm{cut}} + 3$, $e_{\mathrm{cut}} + 4$. So at the threshold $T^\flat$ of S3931, with no increase, Type $(2+1+1)$ and Type $(2+2)$ atoms with $\dim A_{Q,a} > T^\flat$ leave the residual. Compare S3640, whose uniform threshold is higher by at least $k$ dimensions, and S3931, which stops at level 3 and keeps $\mathrm{Ov}_4$.

As in S3931 and S3624, all sets are subsets of $\mathbb{F}_2^n$, and off-layer points count. This proves no lower bound by itself. It says what must be bounded, and no card bounds $\mathcal{O}$ or the number of unclean atoms.

Proof: S3621(1) with $a = a_\#$. Original pieces have depth at most $e_{\mathrm{cut}} + 2$ and dimension $> T_* \ge T^\flat$. Correction pieces clear their thresholds by the selection rule. The congruence is S4342(1). The bounds on $h_{\mathcal{E}_m}$ follow from S4342(2): unselected atoms lie in flats of dimension at most $T_\#(e(Q,a))$.

## Evidence

`attacks/round38-prove/P03-note.md`, section S4343.

## History

- 2026-10-31 created in round 38 by agent P03, successor of S3331 (slicing form).
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q05.md`): Correct. S3621(1) hypotheses checked with $e_\alpha=\max(0,-v(b_\alpha))$ of S3620; every piece clears its threshold; $\Lambda_k\subseteq E$ handled apart; the Hilbert bounds are subadditivity plus S4342(2). |
- 2026-10-31 attacks/round38-prove/P03-report.md: slicing form of S4342.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
