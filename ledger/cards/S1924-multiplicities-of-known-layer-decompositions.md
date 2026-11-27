---
id: S1924
aliases: [S1924]
kind: computation
title: multiplicities of every known layer decomposition for n <= 10 - deep multiplicity 0 or 2 on all complete optimal lists, 4 at a few points of the (9,2) and (10,2) witnesses
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S0144, S0371, S0726, S0765, S1761, S1764, S1766]
related: [S1646, S1647, S1920, S1921, S1922, S1925, S0727]
proofs: [attacks/round30-structure/16-layer-multiplicity.md, scripts/r30_16_mu.py]
referees: [attacks/round30-structure/20-referee-16.md]
superseded_by:
tags: [Dicke, computation, ground-truth, multiplicity, round30]
statement_sha: 4e4080062d47ab00
---

## Statement

Write $m(x)$ and $m_W(x)$ for the number of pieces, resp. of pieces with $v_\varpi(b_l)<0$, whose support contains $x$. (1) For each of the 18 witnesses of [[S0726]], $\max_xm_W(x)\in\{0,2\}$ except at $(9,2)$ ($8$ terms) and $(10,2)$ ($9$ terms), where it is $4$, attained at $2$ resp. $10$ points (of weights $0,2$ resp. $0,2,2,6,6,6,6,6,8,8$), including $1$ resp. $2$ layer points; $\max_xm(x)\le5$, and $\max_{x\in\Lambda_k}m(x)\le2$ except at $(9,2)$ ($5$) and $(10,2)$ ($4$). (2) Every optimal decomposition in the complete lists of $D^4_2$ (6), $W_4$ (15), $W_5$ (197), $W_6$ (827), $D^5_2$, $D^6_3$, $D^6_2$, $D^7_3$ (1 each) has $\max_xm_W\in\{0,2\}$, with $0$ exactly at presented depth $0$, $\max_{\Lambda_k}m\le2$ and $\max_xm\le3$. (3) Among the optimal decompositions in the complete lists of all unions of layers on $n=5,6,7$ qubits (2732, 7795, 8843) exactly 24 per level have $\max_xm_W=3$; they have presented depth $3$ or $4$, and all others have $\max_xm_W\in\{0,2\}$ and presented depth $\le2$. For the target $\mathbf 1_{\{|x|\in\{0,1,3,4,5\}\}}$ on $6$ qubits the 15 optimal decompositions (one span) have $\max m_W=2$ in 9 and $3$ in 6.

## Description

Ground truth for the multiplicity hypotheses of route 16. Deep counts are always even where every deep coefficient has valuation $-2$ ([[S0144]]). The $(9,2)$ and $(10,2)$ witnesses consist of two deep mechanisms (two sieve pairs; the sieve pair $J_1$ and the 2-cover $J_2$ of [[S0765]], on complementary $5$-sets) overlapping in a few points, the shape of the packings in [[S1925]]. (3) shows the deep multiplicity is basis-dependent within one rank-attaining span, and confirms [[S1920]] on about 19 000 decompositions (none with deep multiplicity $\le2$ and presented depth $\ge3$). Rank attainment is known only where [[S0371]] or route 08 gives complete lists; the $(7,2)$, $(8,2)$, $(8,3)$, $(9,2)$, $(10,2)$ entries are witnesses.

## Evidence

`uv run --with numpy python scripts/r30_16_mu.py wit` and `... wit D92 D102 D82 D72` (laptop only: reads the private witness files through `scripts/r29_06_layer.py`, re-validates each identity exactly, prints only numbers); `... pkl attacks/round30-structure/logs/r30_08_base4.pkl 4 layers`, `... pkl attacks/round30-structure/logs/r30_08_M_N.pkl N layers` and `... N all` for $N=5,6,7$; `... pkl attacks/round30-structure/logs/r30_08_M_6.pkl 6 S=0,1,3,4,5`. Tables 2.1 to 2.3 of the route file.

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 6). Every command in Evidence re-run with identical output. Independent recomputation with own code, `uv run --with numpy python scripts/r30_20_mu.py pkl attacks/round30-structure/logs/r30_08_M_5.pkl 5 1` ($W_5$), `... M_6.pkl 6 2` ($D^6_2$), `... M_6.pkl 6 1` ($W_6$), `... base4.pkl 4 2` ($D^4_2$), `... M_6.pkl 6 0,1,3,4,5` (one span, rank of the union $3$), and `... r30_20_mu.py wit D92 D102 D72 D82 D83 D82r7 D52 D62` (laptop only). It uses its own stabilizer test, exact identity, independence and valuation, and agrees on every histogram and on deep multiplicity $4$ at exactly $2$ and $10$ points. Frontmatter fix: S1761, S1764, S1766 added to `uses`, since completeness of the lists is route 08's. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
