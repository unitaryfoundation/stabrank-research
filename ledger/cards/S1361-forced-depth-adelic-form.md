---
id: S1361
aliases: [S1361]
kind: proposition
title: forced layer depth in adelic form - a cheap decomposition of 1_{Lambda_k} has a coefficient with |b|^2 <= 2^(-E) Odd(b)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0620, S1120, S1121]
assumes: []
concludes: []
related: [S0103, S0663, S0726, S1362, S1363]
proofs: [attacks/round29-depth/38-hybrid-archimedean.md]
referees: [attacks/round29-depth/39-referee-38.md]
superseded_by:
tags: [exact, 2-adic, archimedean, product-formula, Dicke, round29]
lean:
statement_sha: f95330d0234ae849
---

## Statement

For $b\in\mathbb Q(i)^\times$ let $\mathrm{Odd}(b)=|b|^2\,2^{-v_{1+i}(b)}\in\mathbb Q_{>0}$ (the norm of the odd part of $b$). Let $k\ge2$, $n\ge k$, $N=\binom nk$, $a=\lceil\log_2N\rceil$, $D_k(T)=\sum_{j\le k}\binom Tj$, and let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ be an exact decomposition with all $b_l\ne0$. Put $E=\max_l\max\big(0,\log_2\mathrm{Odd}(b_l)-\log_2|b_l|^2\big)$. Then
$$M\,D_k\big(a-1+\lceil\tfrac k2(E+3)\rceil\big)\ \ge\ N,\qquad E\ \ge\ \frac2k\Big(\frac n{kM^{1/k}}-k\log_2n-2\Big)-3 .$$
In particular, when $E>0$, some coefficient satisfies $|b_l|^2=2^{-E}\mathrm{Odd}(b_l)$; if all $b_l\in\mu_4(1+i)^{\mathbb Z}$ then $\min_l|b_l|\le2^{-E/2}$, and if all $|b_l|\ge1$ then $\max_l\mathrm{Odd}(b_l)\ge2^E$.

## Description

By the product formula on $\mathbb Q(i)$, $-v_{1+i}(b)=\log_2\mathrm{Odd}(b)-\log_2|b|^2$, so $E$ is the depth $\max_l\delta_l$ of [[S1120]], and the display is [[S1120]] with every cap bounded by the one at $\delta_l=E$, plus the arithmetic of [[S0620]]. This is a re-encoding, not a strengthening: the forced $2$-adic depth must be paid either in archimedean smallness of a coefficient or in odd arithmetic (an odd part of norm $\ge2^E$, which for independent pieces (e.g. a basis of the span) is by Cramer an odd factor of a minor of a $\{0\}\cup\mu_4$ matrix; Hadamard allows up to $M^M$). Per piece at $k=2$, [[S1121]] holds with $\delta_l=\max(0,\log_2(\mathrm{Odd}(b_l)/|b_l|^2))$. Equality-type cases: the two-strand chains of [[S0663]] (coefficients $\{0\}\cup\{\pm2^{-j}\}$, deepest $|b|^2=2^{-e}$ with $e=e^{\min}=(M+2)/2$; not a layer target), the sieve pairs of [[S0726]] ($\pm\frac12$, depth $2$), point masses. In all known deep mechanisms the coefficients are dyadic and the deep pieces carry archimedean mass $2^{-\delta/2}$ per point. Deep non-dyadic coefficients of size $\ge1$ exist (e.g. $-\frac98i$ at depth $6$ in a basis of $\mathbb C^8$, route file 1.4).

## Evidence

`attacks/round29-depth/38-hybrid-archimedean.md` Theorem 3.1 and 3.3; computation `uv run --with numpy python scripts/r29_38_gram.py coef 3 60`.

## History

- 2026-10-10 created in round 29 by route 38.
- 2026-10-10 refereed Correct after fixes by round 29 route 39 (`attacks/round29-depth/39-referee-38.md` §S1361: sign convention $|b|^2=2^{v(b)}\mathrm{Odd}(b)$, $E=\max_l\delta_l$, the display from [[S1120]] with uniform cap and [[S0620]]'s arithmetic re-derived; a rewriting, not a strengthening). Fixes before first build: Statement hypothesis $n\ge k$ added (old: "Let $k\ge2$, $N=\binom nk$, ..."; new: "Let $k\ge2$, $n\ge k$, $N=\binom nk$, ..."), as in S1120 and S0620; Description's Cramer remark restricted to independent pieces; S0100 added to `uses` ($v_{1+i}$). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
