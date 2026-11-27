---
id: S4334
aliases: [S4334]
kind: theorem
title: Low-pair residual inequality - low flats, M^2 pair flats, high-pair residual cells, Ov_5, at every k
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S3624, S3626, S3844, S0041]
assumes: []
concludes: []
related: [S3277, S3625, S4332]
proofs: [attacks/round38-prove/P02-note.md#s4334]
referees: [attacks/round38-prove/referee-Q04.md]
superseded_by:
tags: [Dicke, k5, ambient-subflat, low-pair, slicing, hilbert-function, successor, round38]
lean:
statement_sha: 1ff183ce4677dfd9
---

## Statement

In the setting of [[S3624]] with $\mu_0=4$, let $T=T_*(e_{\mathrm{sh}}+2)$, $U=U_{\le T}$, $M_{\mathrm{deep}}=|H_{\mathrm{deep}}|$, $T_3=T_*(e_{\mathrm{sh}}+2)+\Delta_3$, $T_4=T_*(e_{\mathrm{sh}}+4)+\Delta_4$, and let $d\ge0$ be an integer. For $m=3,4$ let $\mathcal J^{(m)}\subseteq\mathbb F_2^n$ be the union of the atoms $\Omega_{Q,a}^\circ$ over active $(Q,a)\notin\mathcal H_m$ with $|Q|=m$ and $\dim A_{\{l,l'\}}>d$ for every pair $\{l,l'\}\subseteq Q$, and let $J_m$ be the number of $m$-cells contributing. Then
$$\binom nk\le|L|\,D_k(T)+\binom{M_{\mathrm{deep}}}2D_k(d)+h_{\mathcal J^{(3)}}(k)+h_{\mathcal J^{(4)}}(k)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(k),$$
with $h_{\mathcal J^{(3)}}(k)\le J_3D_k(T_3+2)$ and $h_{\mathcal J^{(4)}}(k)\le J_4D_k(T_4+3)$.

## Description

Successor of [[S3277]], outcome B of round 38, and the pair analogue of [[S3625]]. A residual point of a 3-atom or 4-atom lies in every pair flat of its cell ([[S3844]]). If one has dimension at most $d$ it is absorbed there, and otherwise it is in $\mathcal J^{(3)}$ or $\mathcal J^{(4)}$. There is no case split on types.

Reading at $k=5$: for fixed $e_{\mathrm{sh}}$, $d=\Theta(\log n)$ and $M=o((n/\log n)^{5/2})$, the first two terms are $o(\binom n5)$, so $h_{\mathcal J^{(3)}}(5)+h_{\mathcal J^{(4)}}(5)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(5)\ge(1-o(1))\binom n5$. This is the residual list of S3277, with Hilbert functions in place of in-layer counts and $D_5(d)$ in place of $\binom d5$. It says where a cheap decomposition must live. It is not a lower bound on $M$.

What was wrong with S3277: "surviving" referred to the deprecated constant-coefficient webs, the 3-cell cap was off by one (true cap in [[S3626]]), the Type clause rested on the refuted [[S3265]] (corrected form [[S4332]]), $T_*^{(4)}$ is off by one at odd $e_{\mathrm{sh}}$, and $\binom d5$ is not a capacity.

## Evidence

`attacks/round38-prove/P02-note.md`, sections S3277 and S4334.

## History

- 2026-10-31 created in round 38 by agent P02 as the successor of S3277.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q04.md`): Correct. $E$ of S3623 lies in $U\cup V\cup\mathcal J^{(3)}\cup\mathcal J^{(4)}\cup(\mathrm{Ov}_5\setminus U)$ by S3844; $\binom nk\le h_E(k)$ of S3624 and subadditivity give the display; caps are S3626. |
- 2026-10-31 Created in round 38 as the successor of S3277: low-pair residual inequality at every $k$ with Hilbert functions; see attacks/round38-prove/P02-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
