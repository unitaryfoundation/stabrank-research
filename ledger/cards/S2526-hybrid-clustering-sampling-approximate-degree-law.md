---
id: S2526
aliases: [S2526]
kind: proposition
title: hybrid clustering-sampling approximate degree law for nearly-orthogonal code decompositions
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1700, S2521]
assumes: []
concludes: []
related: [S1421, S1425, S1483, S1710, S2520, S2523, S2527]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: [attacks/round37-referee/referee-R26.md]
superseded_by:
tags: [approximate-degree, clustering, extent, sampling, Sinha-Lovitz, round31]
lean:
statement_sha: 409233d4cad577a8
---

## Statement

Let $f:\mathbb F_2^n\to\{0,1\}$ have density $\delta(f)=|f^{-1}(1)|2^{-n}$, and suppose $f=\sum_{i=1}^k c_i|s_i\rangle$ ($k\ge1$, $|s_i\rangle$ normalized stabilizer states) is partitioned into $C$ clusters $I_1,\dots,I_C$ ($1\le C\le k$) contained in stabilizer codes $\mathcal C_1,\dots,\mathcal C_C$ of dimensions $d_1,\dots,d_C$ whose orthogonal projectors $P_{\mathcal C_j}$ satisfy $\|P_{\mathcal C_j}P_{\mathcal C_{j'}}\|_{\mathrm{op}}\le(2k)^{-1}$ for all $1\le j\ne j'\le C$. Then for every $\epsilon\in(0,1/2)$,
$$\deg_\epsilon(f)\le\min\Biggl\{\,C\bigl(\lceil\log_2(C/\epsilon)\rceil+3\bigr)+\sum_{j=1}^C\log_2 d_j-2,\;\;\frac{404\sqrt{2\delta(f)\sum_{j=1}^C d_j}}{\epsilon}\left(2\log_2\frac{101\sqrt{2\delta(f)\sum_{j=1}^C d_j}}{\epsilon}+1\right)\,\Biggr\}.$$
In particular, if $|\langle s_i|s_{i'}\rangle|\le(2k)^{-1}$ for all $1\le i\ne i'\le k$ ($C=k$, $d_j=1$), then $L_\mu(f)\le\sqrt{2k\delta(f)}$ and $\deg_\epsilon(f)\le\frac{404\sqrt{2k\delta(f)}}{\epsilon}\bigl(2\log_2\frac{101\sqrt{2k\delta(f)}}{\epsilon}+1\bigr)$.

## Description

Combines the code-cluster feature degree bound [[S2521]] with the terminal-cluster extent estimate of Sinha-Lovitz Lemma 3.3 (arXiv:2610.06819) and the measure-weighted mass law [[S1700]]. Writing $v_j=\sum_{i\in I_j}c_i|s_i\rangle\in\mathcal C_j$, pairwise projector overlap $\le(2k)^{-1}$ gives $\|f\|_2^2\ge\frac12\sum_{j=1}^C\|v_j\|_2^2$, and expanding each $v_j$ in an orthonormal stabilizer basis of $\mathcal C_j$ gives $\Lambda_S(|f\rangle)^2\le(\sum_{j=1}^C d_j)(\sum_{j=1}^C\|v_j\|_2^2)\le 2(\sum_{j=1}^C d_j)\|f\|_2^2$, so $L_\mu(f)\le\sqrt{2\delta(f)\sum_{j=1}^C d_j}$. Thus any decomposition in the terminal clustering regime is simultaneously controlled by $C+\sum_j\log_2 d_j$ (when few clusters remain) and by $\sqrt{\delta(f)\sum_j d_j}$ (when many low-dimensional clusters remain). For pairwise $(2k)^{-1}$-nearly-orthogonal states ($r=2$ in Sinha-Lovitz Lemma 3.3), this achieves exponent $\beta=1/2$ ($\deg_\epsilon(f)=\tilde O_\epsilon(\sqrt{k\delta(f)})$), matching the orthogonal case of [[S1710]] while allowing off-diagonal overlaps up to $(2k)^{-1}$.

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 5.2, Proposition 5.2.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R26.md`): Minor. Both bounds hold. The proof omits monotonicity of the bound in $L_\mu$; repaired in Notes. Needs $\deg0=-\infty$ as in S1700's Description. S2300 is missing from `uses`. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
