---
id: S48204
aliases: [S48204]
kind: lemma
title: "The entropy of zero blocks pays for the degree seen on a matched edge"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47953, S47954, S47955, S47959]
assumes: []
concludes: []
related: [S48202]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: b5dcb5eebac2e175
---

## Statement

In the history bound of [[S47953]] allow positive fractions $w_D$ of the left edges to come from blocks of different degrees $D$. Write $D_{\max}=\max D$ and $p_D$ for the fraction of degree-$D$ blocks that are zero. Let $p=\sum_D w_D p_D>0$ and $r_D=w_Dp_D/p$. Use strictly interior references $p_D^0$ and the corresponding $p^0,r^0$. The loss per edge on replacing the tangents to the binary entropies by the entropies themselves is at least
$$
 \frac{D_{\rm bin}(p\Vert p^0)+p\mathcal D(r\Vert r^0)}{D_{\max}}.
$$
Thus for $\beta D_{\max}<1$ the conditional label estimate of [[S47959]] on types that include the degree can use a common fraction $\beta D_{\max}$ of each count divergence. It requires only a pooled mean for the fraction of zero neighbors.

## Description

Revealing the zero indicator and then the degree gives the displayed loss by the chain rule. On an edge joining zero blocks, the count law is obtained by conditioning a coin with success probability equal to the fraction of zero neighbors. The relative entropy of the degree in that coin argument is paid by the second term of the loss.

## Evidence

MIXTURE.md, Sections 2–4, especially equations (1), (3) and (5). The mean identity after averaging over the degrees is needed in both the exponential tilt and the estimate of the edge residuals.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
