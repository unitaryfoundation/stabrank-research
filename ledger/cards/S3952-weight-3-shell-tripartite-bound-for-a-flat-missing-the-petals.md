---
id: S3952
aliases: [S3952]
kind: lemma
title: A flat missing all petals meets the weight-3 shell of a sunflower subflat in at most max abc points
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3360, S3951]
assumes: []
concludes: []
related: [S3121, S3124, S3364]
proofs: [attacks/round35-repair/W2-I-note.md#sec-1]
referees: [attacks/round36-referee/referee-N45.md]
superseded_by:
tags: [round35, Dicke, sunflower-subflat, tripartite-bound, weight-3-shell]
lean:
statement_sha: f1816b1ab99465d9
---

## Statement

In the setting of `S3951`, let $Y_3 := \iota(\Lambda_3(\mathbb{F}_2^p))$. Then
$$|A \cap Y_3| \le \max_{\substack{a + b + c = p \\ a, b, c \in \mathbb{Z}_{\ge 0}}} abc \le \Big(\frac{p}{3}\Big)^3,$$
and $(p/3)^3 < \binom{p}{3}$ for $p \ge 4$.

## Description

Replaces the second bullet of S3121(3). The bound is true, but the route's proof ("merging classes by a projection", "as verified in the script") is not a proof: a projection kills triples. The note holds the proof sketched by referee R16: compress to the case where the support of the class sizes is a whole projective space, then split on the largest class, using $(t - 1)(t + \frac13)^2 \le 0$ on Fourier coefficients when it is small and first-order optimality when it is large.

The sealed strict inequality $(p/3)^3 < \binom{p}{3}$ fails at $p = 3$, where both are 1. S3121 allows $p = 3$; this card asks for $p \ge 4$.

The first bullet of S3121(3) (at most one $F_p^{\{i_1, i_2\}}$ lies in $A$ for $p \ge 4$) is a one-line consequence of S3951 and has no user, so it gets no card.

## Evidence

`attacks/round35-repair/W2-I-note.md`, section 1. Referee: `attacks/round35-repair/referee-R16.md`, S3121.

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3121(3), second bullet.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N45.md`): Correct. Compression, Fourier case and exchange case of W2-I section 1 all recomputed; identities (1.1), (1.2) and both final polynomial inequalities hold. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
