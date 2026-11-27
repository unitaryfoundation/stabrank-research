---
id: S3706
aliases: [S3706]
kind: lemma
title: Off low flats a deep hub with shallow sum never has exactly one further deep piece
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240]
assumes: []
concludes: []
related: [S3367, S3707, S3708]
proofs: [attacks/round35-repair/succ-07-note.md#sec-5]
referees: [attacks/round36-referee/referee-N103.md]
superseded_by:
tags: [round35, Dicke, multi-cell-sunflower, deep-hub, overlap-forcing]
lean:
statement_sha: 0f06ace0055cfee6
---

## Statement

In the setting of [[S2240]], for $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ put $T_{\mathrm{deep}}(x) := \{l \in H_{\mathrm{deep}} : x \in A_l\}$. Let $T_0 \subseteq H_{\mathrm{deep}}$ with $x \in A_{T_0}$ and $\sum_{l \in T_0} c_l\tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Then $|T_{\mathrm{deep}}(x) \setminus T_0| \ne 1$. In particular, if $x$ lies in at least $|T_0| + 1$ flats of $H_{\mathrm{deep}}$, then it lies in at least $|T_0| + 2$ of them.

## Description

Successor of S3367(1). The sealed clause took the hub $T_0 \subseteq H$, and its forcing into $\mathrm{Ov}_{m_0+2}(H_{\mathrm{deep}})$ is false for a hub with a shallow member: note Section 5 gives a shallow $T_0 = \{l_1\}$ whose petals sit in exactly two deep flats. The review's repair, $T_0 \subseteq H_{\mathrm{deep}}$, is adopted. The sunflower plays no role, so the statement is pointwise. A sunflower hub $T_0$ may be replaced by $T_0 \cap H_{\mathrm{deep}}$, so nothing is lost. The hypothesis holds in particular when $g_{T_0}^H$ vanishes at $x$.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 5, from S2240(1) and the ultrametric inequality.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N103.md`): Correct. S2240(1) minus the $T_0$ sum leaves the residual sum in $\varpi^{-e_{\mathrm{sh}}}R$; a single residual term has valuation at most $-e_{\mathrm{sh}}-1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
