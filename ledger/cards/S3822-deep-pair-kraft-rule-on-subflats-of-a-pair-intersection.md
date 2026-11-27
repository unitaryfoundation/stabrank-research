---
id: S3822
aliases: [S3822]
kind: lemma
title: Kraft rule on affine subflats of a deep pair intersection where the ratio leaves the locked atom
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2242]
assumes: []
concludes: []
related: [S2706, S2566, S2568, S3821]
proofs: [attacks/round35-repair/W2-C-note.md#s3822]
referees: [attacks/round37-referee/referee-R06.md]
superseded_by:
tags: [Dicke, kraft-inequality, outside-layer-protrusion, phase-locking, successor]
lean:
statement_sha: 8029d5c7e2a73a0d
---

## Statement

In the setting of [[S2242]](2), let $l_1\ne l_2\in H_{\mathrm{deep}}$ with $e_1=e_2\ge e_{\mathrm{sh}}+3$ and $C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, and let $\zeta_{12}$ be the atom of [[S2242]](2). Let $Q\subseteq A_{l_1}\cap A_{l_2}$ be an affine subflat on which $\bar\tau_{l_1}\tau_{l_2}$ is not identically $\zeta_{12}$. Then, with terms for $Q\cap A_{l_3}=\emptyset$ read as $0$,
$$\sum_{l_3\in H_{\mathrm{deep}}\setminus\{l_1,l_2\}}2^{-\mathrm{codim}_Q(Q\cap A_{l_3})}\ \ge\ \frac14-|L|\,2^{T_*-\dim Q}.$$

## Description

Corrected form of the second bullets of the refuted [[S2706]]. The root kept a term $\binom{s}{k}2^{-s}$ that the cover does not need and then claimed $\ge\frac1{16}$. That chain fails: $k=3$, $n=9$, $T_*=6$, $|L|=1$, $s_0=9$ gives the middle term $-\frac5{128}$, while the sum is $\frac12$ (`attacks/round35-repair/referee-R05.md`, rechecked in the note).

When $\dim Q\ge T_*+\lceil\log_2(8\max(1,|L|))\rceil$ the right side is at least $\frac18$. So this replaces the root's $\frac1{16}$, and needs no bound on $\binom{s_0}{k}$.

The case split of the root is "constant or not". Here it is "identically $\zeta_{12}$ or not", which also covers a constant ratio different from $\zeta_{12}$, where the bound is even $1-|L|2^{T_*-\dim Q}$. The subflats of the root are $Q_0(A_{12})$ and $Q_{v,\mathrm{even}}(x_0)$ of [[S2568]]; the case $Q=A_{12}$ is route 14 Theorem 5.2(2).

No card uses [[S2706]].

## Evidence

Proof: `attacks/round35-repair/W2-C-note.md`, section S3822.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2706.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R06.md`): Minor. Proof holds for Clifford phases, the setting of S2242 and route 29; S2240's sealed text says only $\tau_l(x)\in\mu_4$, and the bound fails for arbitrary $\mu_4$ phases (note). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
