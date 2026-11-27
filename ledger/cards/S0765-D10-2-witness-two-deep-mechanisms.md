---
id: S0765
aliases: [S0765]
kind: computation
title: the 9-term D^10_2 witness span - its two exponent-2 divisors are a sieve pair and a six-piece exact 2-cover web, both rigid
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0760, S0763, S0764]
related: [S0726, S0110, S0184, S0159, S0727]
proofs: [attacks/round29-depth/08-layer-followups.md, scripts/r29_08_web.py]
referees: [attacks/round29-depth/21-referee-08.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, computation]
lean:
statement_sha: 774e9631fe7cae5d
---

## Statement

Let $V$ be the span of the nine terms of the witness of [[S0760]] and $B$ that basis. Then $\Sigma(V)=B$, $L_V/L_S(V)\cong(R/\varpi^2)^2$, and $K_B=\langle J_1,J_2\rangle$ where $J_1$ is a pair of terms on one $5$-flat and $J_2$ is a set of six terms (two parallel $5$-flats and four $6$-flats) covering each point of their union exactly twice. The inclusion-minimal sub-spans with $a_{\max}\ge2$ are exactly $\mathrm{span}(J_1)$ (exps $[0,2]$) and $\mathrm{span}(J_2)$ (exps $[0^5,2]$, rigid), and $t=\mathbf 1_{\Lambda_2}$ equals the point term plus the two integral vectors $q=\sum_{J_1}c_js_j$ and $x=\sum_{J_2}c_js_j$.

## Description

Answers route 06's open point at $(10,2)$. The second divisor is a genuine invariant of $V$, not an artifact of the basis: $V$ has no stabilizer basis other than $B$, the only equal-support pair in $B$ is $J_1$, and by [[S0763]] the two nonzero invariant factors correspond to the two kernel elements. $J_2$ is an exact 2-cover web ([[S0764]]): its intersection multigraph has six vertices of degrees $2,2,4,4,4,4$ and ten edges (cosets of a common $4$-dimensional direction space $U$). Under a split of the coordinates into two $5$-sets $B'\sqcup R$, with $U$ the even-weight vectors on $B'$, $q$ gives the layer points inside $R$ (a $\delta_{5,2}$ sieve) and $x$ is the $0/1$ indicator of the layer points meeting $B'$ plus five junk points that cancel against $q$. $e^{\min}(V,t)=2$, consistent with [[S0159]] and with the depth profile of [[S0726]].

## Evidence

Route file section A, Computed A.0 and Proved A.3: `uv run --with numpy python scripts/r29_08_web.py` and, through the watchdog, `scripts/r29_08_web.py subsets` (log `attacks/round29-depth/logs/r29_08_web.log`; 511 sub-spans, 134 deep; peak RSS 0.19 GiB). Private input: the record named in S0760, read locally only.

## History

- 2026-10-10 created in round 29 by route 08.
- 2026-10-10 refereed by round 29 route 21 (`attacks/round29-depth/21-referee-08.md` (d)): Correct. Recomputed with `scripts/r29_21_verify.py` (no project imports): $\lvert\Sigma(V)\rvert=9$ by complete enumeration on pivot atoms of its own choice, 2-adic Smith exponents $[0^7,1,1]$ (so $[0^7,2,2]$ over $R$), $K_B=\langle\{2,3\},\{0,4,5,6,7,8\}\rangle$, exact 2-cover, 134 deep sub-spans with minimal ones exactly $J_1$, $J_2$, intersection multigraph with 10 edges and degrees $2,2,4,4,4,4$. The $5+5$ coordinate split in the Description was not re-checked. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
