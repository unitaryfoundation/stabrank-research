---
id: S0726
aliases: [S0726]
kind: computation
title: lattice depth of every known Dicke witness span for n <= 10 - a_max <= 2, e_min(V,t) in {0,2}, no extra rays
status: proved
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0185, S0329, S0370, S0371, S4201]
related: [S0110, S0125, S0182, S0205, S0346, S0347, S0720, S0721, S0722, S0723, S0724, S0725]
proofs: [attacks/round29-depth/06-layer-depth.md, scripts/r29_06_layer.py]
referees: []
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, computation, ground-truth]
lean:
statement_sha: 00e1fbcb827fff00
---

## Statement

Let $V$ be the span of the terms of one of these decompositions of $t=\mathbf 1_{\Lambda_k}$: the Lean witnesses at $(n,k)=(4,2)$, $(5,2)$, $(6,2)$, $(6,3)$, $(7,3)$, $(8,4)$ (rank $\chi$); at $(7,2)$, $(8,2)$, $(8,3)$ (six terms); the seven-term witness at $(8,2)$; the $W_n$ witnesses for $4\le n\le8$; and the records with $8$ terms at $(9,2)$ and $9$ terms at $(10,2)$. Then $a_{\max}(V)\le2$ and $e^{\min}(V,t)\in\{0,2\}$, equal to the presented depth of the witness, which is lattice-maximal. Moreover $\lvert\Sigma(V)\rvert=\dim V$ except at $(4,2)$ ($3$ rays) and the seven-term $(8,2)$ witness ($11$ rays). The exponent profile is $[0^{M-1},2]$ at all cells with $k\ge2$ and $n\le8$ except $(4,2)$ ($[0,0]$), and $[0^{M-2},2,2]$ at $(9,2)$ and $(10,2)$. $e^{\min}(V,t)=0$ exactly for $(4,2)$ and the $W$ pair decompositions.

## Description

Ground truth on the real target, round 29 route 06. Every witness is checked exactly to reproduce $t$. In every span with $n\le9$, each exponent $2$ is carried by a same-flat real sign pair $\{\mathbf 1_E,\pm(-1)^q\mathbf 1_E\}$ with coefficients $\pm\frac12$, two rays and exponents $[0,2]$ (so $q$ is non-affine; an affine $q$ would give a Pauli pair with six rays, [[S0205]]). This is the sieve pair of [[S0110]]/[[S0125]], and the other terms are small flats. At $(10,2)$ only one of the two exponent-$2$ divisors has such a pair. The chi-in-{5,6} cells are witness spans only: rank-attaining only if $\chi=6$.

## Evidence

Route file Sections 1 to 8 (tables in Sections 2, 4, 6, 7); script `scripts/r29_06_layer.py` (imports `scripts/r26_04_amax.py`); log `attacks/round29-depth/logs/r29_06_layer.log`, `r29_06_layer_groups.log`. Commands in route file Section 0.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-10 round 29 route 08 (referee route 21): at $(10,2)$ the second exponent-$2$ divisor is carried by a six-piece exact real $2$-cover web, not by a same-flat pair ([[S0765]], mechanism [[S0764]]); the span is rigid, so the profile is intrinsic.
- 2026-10-30 Round 36: the $W_n$ row and rank $\chi$ at the six cells have $k\le n/2$, so S4201 holds them; it keeps Note 6h's matchings in its Description. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
