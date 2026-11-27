---
id: S1541
aliases: [S1541]
kind: lemma
title: in a two-strand chain span L_S = L_B, and a vector of depth at least 2L+1 has no integral coordinate in any ray basis
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0662, S0663]
assumes: []
concludes: []
related: [S1542, S1544, S0923, S0381]
proofs: [attacks/round29-depth/47-lossless-lifts.md]
referees: [attacks/round29-depth/50-referee-47.md]
superseded_by:
tags: [chain, lattice, depth, round29]
lean:
statement_sha: e97a9994c83a6c76
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with $L\ge1$ levels, with pieces $u^0,u'^0,B^{k-1}_a,u'^k_a$ ($1\le k\le L$, $a=1,2$) and the rays $\sigma^k_a=u'^k_a-B^k_a$ ($1\le k\le L-1$) of [[S0663]]. (1) $L_S(V)=L_B$, the lattice of the pieces, so $e^{\min}(V,c)=\max(0,-\min_lv(x_l(c)))$ for the piece coordinates $x_l$. (2) A basis of $V$ consisting of rays contains $u^0,u'^0,B^0_1,B^0_2,u'^L_1,u'^L_2$ and exactly two rays of each triple $\{u'^k_a,B^k_a,\sigma^k_a\}$. (3) If $c\in L_V$ has $e^{\min}(V,c)\ge2L+1$, then every coordinate of $c$ in every ray basis has negative valuation; more precisely $v(x_{B^{k-1}_a})=-\delta_a-2(L-k)$ with $\delta_a\in\{1,2\}$, $v(x_{u'^L_a})=-\delta_a$, $v(x_{u'^k_a})=v(x_{u'^k_a}+x_{B^k_a})=v(x_{B^k_a})-2$ ($k<L$), and $v(x_{u^0}),v(x_{u'^0})\le-3$.

## Description

The valuation skeleton of the deep vectors of [[S0663]], used to show that $0/1$ lifts cannot keep their rank ([[S1542]], [[S1544]]). Integrality of $c$ is needed in (3): $\varpi^{-2L-1}u^0$ has depth $2L+1$ and zero coordinates on the other pieces. In the applications $c=\Phi_\varphi\tilde t$ is integral. Moreover $v(X_1)=v(X_2)$ (their difference is integral), so $\delta_1=\delta_2$. Proof: (1) every ray is a piece or a difference of two pieces, and the piece basis is lattice-maximal, so it attains $e^{\min}(V,c)$ ([[S0100]], [[S0101]]). (2) the triples span independent planes and the other pieces are alone in theirs. (3) Coordinates (route 03 Step 2): $x_{B^{k-1}_a}=\frac12(e^k_a(h^k_a+n^k_a)-x_{B^k_a})$, $x_{u'^k_a}=\frac12(e^k_a(h^k_a-n^k_a)-x_{B^k_a})$, $x_{B^L}:=0$, $x_{B^0_a}=X_a$, $x_{u^0}\pm x_{u'^0}$ from $\alpha_a-X_a$ and $\gamma$. If $x_{B^{L-1}_a}$ is integral for one strand, all strand-$a$ coordinates have $v\ge-2L$, the relation $\alpha_1-X_1=\alpha_2-X_2$ bounds $v(X_b)\ge-2(L-1)$, and descending strand $b$ via $x_{B^k}=e(h+n)-2x_{B^{k-1}}$ all coordinates have $v\ge-2L$, so the depth is $\le2L$. Hence both leaf coordinates are non-integral ($v(h+n)\in\{0,1\}$), and the recursion propagates exact valuations upward; $h-n\equiv h+n\bmod2$ gives the leaf $u'$. In the mixed bases the coordinates are $x_{u'}+x_B,-x_B$ or $x_{u'},x_{u'}+x_B$.

## Evidence

- `attacks/round29-depth/47-lossless-lifts.md` Lemmas 2.1, 2.2. The depth formula of (1) is what `scripts/r29_47_vals.py` uses (function `depth`); its counts match route 36's and route 16's on $0/1$ vectors.

## History

- 2026-10-10 created in round 29 by route 47.
- 2026-10-10 refereed Correct after fixes by round 29 route 50 (`attacks/round29-depth/50-referee-47.md` Section 2): (1) against the ray list of [[S0663]] ($6L$ rays, $M=4L+2$), (2) by the direct-sum count, (3) by the two recursions re-derived; depth formula re-implemented independently and matched route 47's histograms. Statement fixed before first build: old "(3) If $c\in V$ has $e^{\min}(V,c)\ge2L+1$", new "(3) If $c\in L_V$ has $e^{\min}(V,c)\ge2L+1$" (false for non-integral $c$, e.g. $\varpi^{-2L-1}u^0$). `uses` + S0101. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
