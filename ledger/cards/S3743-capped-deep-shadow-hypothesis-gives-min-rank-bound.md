---
id: S3743
aliases: [S3743]
kind: proposition
title: A deep-shadow hypothesis capped at B pieces gives chi(D^n_k) >= min(B+1, delta C(n,k) / D_k(T_*))
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2880]
assumes: []
concludes: []
related: [S3550, S3549, S2346, S3221, S3220]
proofs: [attacks/round35-repair/succ-13-15-note.md#s3743]
referees: [attacks/round37-referee/referee-R04.md]
superseded_by:
tags: [Dicke, super-quadratic, layer-slicing, capped-hypothesis]
lean:
statement_sha: d1113546f82de748
---

## Statement

Fix $k\ge3$, $e_{\mathrm{sh}}\ge0$, $\delta\in(0,1]$ and integers $n\ge k$, $B\ge1$, and put $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$. If every exact stabilizer decomposition of $\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$ with at most $B$ pieces, in the setting of [[S2880]] at cutoff $e_{\mathrm{sh}}$ and threshold $T_*$, satisfies $h_{\Delta_3(H_{\mathrm{deep}})}(k)\le(1-\delta)\binom nk$, then
$$\chi(D^n_k)\ \ge\ \min\Big\{B+1,\ \frac{\delta\binom nk}{D_k(T_*)}\Big\}.$$

## Description

Corrected form of the refuted [[S3550]]. The root wrote $\min\{n^2,\dots\}=\Omega(n^5/\log^5n)$, which is impossible, and its proof gives only $\chi(D^n_5)>n^2$: a hypothesis capped at $B$ pieces cannot give more than $B+1$. So a cap of $n^2$ cannot reach [[S0045]] or [[S0622]]; a cap of $n^{2+\epsilon}$ can.

Three other changes from the root:
1. The measure is the Hilbert function $h$ of [[S2880]](3), not $|\Lambda_5\cap\,\cdot\,|$. The two differ wildly on off-layer sets, and the count does not feed the slicing inequality (the gap found in [[S3104]] by `attacks/round35-repair/referee-R16.md`).
2. No modification by $O(n^2)$ flats: [[S2880]] keeps the flats and changes only coefficients, so the root's appeal to [[S3548]](1), which has no proof, goes away.
3. The cutoff and the threshold are tied, as [[S2880]] requires. The root combined $e_{\mathrm{cut}}=4$ with $T_*=a_N+12$, the threshold of $e_{\mathrm{sh}}=0$.

[[S3549]] cannot be fed into this card: $H_{\mathrm{deep}}^{\mathrm{pruned}}$ is undefined and its bound is on the count. The uncapped hypothesis is [[S2346]], and the reduction to [[S0622]] with a modification budget is [[S3221]].

## Evidence

Proof in `attacks/round35-repair/succ-13-15-note.md`, section S3743.

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as a successor of S3550.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R04.md`): Minor. Proof needs a rank-attaining decomposition with coefficients in $\mathbb Q(i)^\times$, which the note does not justify. S4170(2) plus minimality gives it in two lines. Rest is S2880(3) with $\lvert L\rvert\le M$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
