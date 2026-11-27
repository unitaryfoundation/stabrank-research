---
id: S3887
aliases: [S3887]
kind: theorem
title: Additive layer slicing on a telescoping coset tree with leaves satisfying subflat slicing
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2880, S3797, S4090, S4119, S4160]
assumes: []
concludes: []
related: [S3027, S2887, S3885, S3886]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-5, attacks/round35-repair/referee-R12.md]
referees: [attacks/round36-referee/referee-N27.md]
superseded_by:
tags: [round35, Dicke, telescoping-tree, additive-hub-bound]
lean:
statement_sha: de9470c719ed3178
---

## Statement

In the setting and notation of [[S2880]], [[S3797]] ($T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$), let $\mathcal{T}$ be a rooted telescoping coset decision tree on $\mathbb{F}_2^n$: each internal node $F_u$ splits along a proper subflat $A_*(u) = F_u \cap A_{T_u} \subsetneq F_u$ ($T_u \subseteq F_{\mathrm{prop}}^H(F_u)$) of codimension $m_u \ge 1$ into the inner child $A_*(u)$ and the $m_u$ outer coset children of [[S2881]], with terminal leaves $\mathcal{L}_{\mathrm{term}} = \mathcal{L}_{\mathrm{lo}} \sqcup \mathcal{L}_{\mathrm{reg}}$, $\dim F_v \le T_*$ on $\mathcal{L}_{\mathrm{lo}}$ and $\dim F_v > T_*$ on $\mathcal{L}_{\mathrm{reg}}$. If every $v \in \mathcal{L}_{\mathrm{reg}}$ satisfies $|F_v \cap \Lambda_k| \le |L(F_v)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k)$, then
$$\binom{n}{k} = \sum_{v \in \mathcal{L}_{\mathrm{term}}} |F_v \cap \Lambda_k| \le \Bigg(|\mathcal{L}_{\mathrm{lo}}| + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} \big(M - s_{\mathrm{full}}^H(F_v)\big)\Bigg) D_k(T_*) + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k).$$
At $e_{\mathrm{sh}} = 0$, on a leaf with $g_{\mathrm{full}, F_v}^H \equiv 0$ the summand $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k)$ may be replaced by $h_{\mathcal{E}_2(F_{\mathrm{prop}}^H(F_v))}(k)$.

## Description

Successor of clause (2) of S3027, which R12 finds correct on leaves regular by the proved thresholds; the hypothesis is now that inequality itself, supplied by S3885 and S3886.

Proof: the leaves partition $\mathbb{F}_2^n$ (S2881(1) at each split); a low leaf costs $\le D_k(T_*)$ (S2420(1)); on a regular leaf $\dim F_v > T_*$ makes $L(F_v)$ and $F_{\mathrm{full}}^H(F_v)$ disjoint, so $|L(F_v)| \le M - s_{\mathrm{full}}^H(F_v)$. The last sentence is the second display of S3021(2).

## Evidence

- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 5.1(2).
- `attacks/round35-repair/referee-R12.md`, S3027 note, clause (2).

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3027(2).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only; the leaf inequality is a hypothesis.
- 2026-10-30 attacks/round36-referee/Z2-report.md: a low leaf costs $D_k(T_*)$ by S2420(1), which stands; re-pointed to S4090.
- 2026-10-30 attacks/round36-referee/Z4-report.md: the last sentence is the second display of S3021(2), which stands in S4119(2) with $a_N$.
- 2026-10-30 Uses the split and the partition only, S4160(1); the sealed citation of S2881 means that clause, attacks/round36-referee/Z9-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N27.md`): Minor. Main display: partition S4160(1), S4090(1), $L(F_v)\cap F^H_{\mathrm{full}}(F_v)=\emptyset$. Last sentence cites S4119(2), which assumes $s\ge1$; at $s=0$ the sum is empty and that proof runs unchanged. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
