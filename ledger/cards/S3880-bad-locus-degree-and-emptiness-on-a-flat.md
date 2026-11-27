---
id: S3880
aliases: [S3880]
kind: theorem
title: Deep bad-locus degree 2(rho-1)+r on a flat and its emptiness below the proper-subflat cutoff
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2620, S3797, S4040]
assumes: []
concludes: []
related: [S3023, S3024]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-3]
referees: [attacks/round36-referee/referee-N27.md]
superseded_by:
tags: [round35, Dicke, subflat-closure, bad-locus, reed-muller]
lean:
statement_sha: 21c5f1c4c406fa8b
---

## Statement

In the setting and notation of [[S3797]], let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d > T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$ with $s_{\mathrm{deep}} := |F_{\mathrm{full}}^{\mathrm{deep}}(F)| \ge 1$, let $\rho := \dim_{\mathbb{Q}(i)} \operatorname{span}\{\tau_l|_F : l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)\}$, let $r := r_{\lambda, \mathrm{rel}}$ be the relative linear-part rank of this family on $F$ ([[S2620]]), and put $A := 2(\rho - 1) + r$. Then the bad locus $B_{\mathrm{full}}^{\mathrm{bad}}(F)$ of [[S3797]] has Boolean degree $\le A \le 3(\rho - 1) \le 3(s_{\mathrm{deep}} - 1)$ on $F$. If moreover $d > A + T_* + \lceil\log_2 M\rceil + 1$ and $\max_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} \dim(A_l \cap F) \le d - A - \lceil\log_2 M\rceil - 1$, then $B_{\mathrm{full}}^{\mathrm{bad}}(F) = \emptyset$.

## Description

Successor of clause (1) of S3023, which is correct; the card exists so that S3023 can be deprecated for its clause (2b). The degree is S2620(1) with $\mathcal{S} = \mathbb{C} \setminus \varpi^{-e_{\mathrm{sh}}}R$. The inclusion of the bad locus in $U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)}(A_l \cap F)$ is S2883(1). Under the two dimension hypotheses that union has at most $M 2^{d - A - \lceil\log_2 M\rceil - 1} < 2^{d - A}$ points, so S2620(3) leaves no room for a non-empty bad locus.

## Evidence

- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 3.1(1).
- `attacks/round35-repair/referee-R12.md`, S3023 note: clause (1) correct.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3023(1).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: the proof uses only the inclusion of S2883(1), now S4040, and its notation, now S3797.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N27.md`): Correct. S2620(1) with $\mathcal S=\mathbb C\setminus\varpi^{-e_{\mathrm{sh}}}R$ gives the degree. S4040 and $M2^{d-A-\lceil\log_2M\rceil-1}<2^{d-A}$ against S2620(3) give emptiness. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
