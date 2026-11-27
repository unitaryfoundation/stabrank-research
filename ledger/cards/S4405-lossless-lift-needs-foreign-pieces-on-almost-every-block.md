---
id: S4405
aliases: [S4405]
kind: theorem
title: a block of a deep lift with a quiet point in each atom is degenerate, so a lossless lift needs foreign pieces on almost every block
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0662, S1320, S1541, S1680, S3720]
assumes: []
concludes: []
related: [S2283, S1546, S4403, S4404]
proofs: [attacks/round38-prove/P09-note.md]
referees: [attacks/round38-prove/referee-Q18.md]
superseded_by:
tags: [lossless-lifts, two-strand-chain, vertical-fiber, round38]
lean:
statement_sha: 5e39f0cbcace4dc4
---

## Statement

In the setting of [[S4292]], without assuming (S), let $1\le j\le L-2$ and $B=B^{j-1}_a$, $u'=u'^j_a$, $B'=B^j_a$. Call $x\in N^j_a\times j$ quiet if for every $z$ the set of pieces $l$ with $s'_l(x,z)\ne0$ is empty or $\{B,u'\}$, and $x'\in H^j_a\times j$ quiet if for every $z$ this set is empty or $\{B,u',B'\}$. If a quiet $x$ and a quiet $x'$ exist, then $h^j_a,n^j_a\in\{0\}\cup\mu_4\varpi^{v_\varpi(\sigma_B)}$. Consequently, if $\chi(c)=4L+2$, then for all pairs $(j,a)$ with $1\le j\le L-2$, except at most one, $N^j_a\times j$ or $H^j_a\times j$ has no quiet point.

## Description

A local form of [[S4403]]: the sign laws and the fibre argument need only the pieces through the two points, for all $z$, and they allow a whole slice to vanish there. The count: a pair with $h^j_an^j_a=0$ or $n^j_a/h^j_a\in\mu_4$ costs one stabilizer state on its block instead of two, and two such pairs give $\chi(c)\le4L+1$. So a lossless lift needs, on almost every block, pieces from other steps landing on it at some $z$. In [[S4404]] levels $1,2$ are quiet and degenerate, level $3$ is neither. This is the shape of the open case of [[S2283]] and of [[S1546]] for lifts in $V$.

## Evidence

`attacks/round38-prove/P09-note.md`, section S4405.

## History

- 2026-10-31 created in round 38 by agent P09.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q18.md`): Minor. Sign laws, Walsh inversion, S3720 and the block count all check. One repair: $\vert\sigma_B\vert^2=2^{v(\sigma_B)}$ is not in a sealed clause of S1320; Parseval on the fibre gives it in one line. |
- 2026-10-31 Partial result on S2283, attacks/round38-prove/P09-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
