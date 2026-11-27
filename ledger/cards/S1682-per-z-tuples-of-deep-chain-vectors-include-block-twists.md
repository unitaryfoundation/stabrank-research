---
id: S1682
aliases: [S1682]
kind: computation
title: per-z tuples of deep L=1 two-strand chain vectors - the solutions of sum x_l o_l = c mod 2 are 128 to 416 tuples, only 64 of them common twists; block twists and zero slices occur
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0662, S0663, S1541, S1680]
assumes: []
concludes: []
related: [S1683, S1546, S1681]
proofs: [attacks/round30-structure/04-mixed-lifts.md, scripts/r30_04_struct.py, scripts/r30_04_fast.py]
referees: [attacks/round30-structure/19-referee-04.md]
superseded_by:
tags: [computation, chain, lift, contraction, round30]
statement_sha: def66b231891174c
---

## Statement

For the two non-degenerate two-strand chain spans $V$ with $L=1$ ($n=5$, $M=6$) built by `r29_03_halving.build(4, 1, Random(1), rand)` (trials $1,2$) and every $c\in L_V$ with $e^{\min}(V,c)=4$ occurring in $V\cap\{0,\dots,4\}^{\rm atoms}$, the set of tuples $(o_l)_{l\le6}$, $o_l\in\{0\}\cup\{\mu Pr_l:\mu\in\mu_4,\ P\ \text{Pauli}\}$ ($129$ options each), with $\sum_lx_l(c)o_l\in c+2\mathbb Z[i]^{32}$ has $128$, $256$, $320$ or $416$ elements; exactly $64$ of them are common twists $o_l=\mu Qr_l$; the others include tuples with different twists on the two strands and tuples with a zero option.

## Description

These are the candidates for one Walsh slice $b_z$ of a lift in $V$ ([[S1680]]). The congruence class depends only on $c\bmod2L_B$ ($128$ real deep classes per chain). The group $G_c$ of common twists with $gc\equiv c\pmod 2$ has order $64$ and acts freely-enough to cut the search (used by `r30_04_par.py`). The outcome refutes the hope ("Conjecture R" of the route file) that every slice of a lift of a deep vector is a common twist of $c$, which together with [[S1683]] would have proved [[S1546]] for every number of ancillas when $\varphi=\mathbf 1$. Without the congruence the route file reports more than $2\cdot10^6$ integral solutions for one vector of chain 1 (an aborted run, not logged; moved out of the Statement by the referee). Example groupings (pieces $u^0,u'^0,B_1,B_2,u'_1,u'_2$): $\{u^0,u'^0,B_1,u'_1\},\{B_2,u'_2\}$; $\{u^0,u'^0,u'_2\},\{B_2\},\{u'_1\}$ with $o_{B_1}=0$; $64$ tuples each.

## Evidence

- `uv run --with numpy python scripts/r30_04_struct.py 1 1 4`, `scripts/r30_04_rigid.py`, `scripts/r30_04_fast.py` logs in `attacks/round30-structure/logs/` (class lines); the fast routine `scripts/r30_04_par.py` reproduces the sets exactly (`scripts/r30_04_parcheck.py 1 1 phi:0,0,1,3 6`: $6$ of $6$ complex classes equal).

## History

- 2026-10-10 created in round 30 by route 04.
- 2026-10-10 refereed Correct after fix by round 30 route 19 (`attacks/round30-structure/19-referee-04.md` Section 7): independent plain meet in the middle (`scripts/r30_19_mitm.py`, `r30_19_lift.py`, no $G_c$ reduction) on all deep classes of both chains: $64$ classes up to $\mu_4$ each, $|T|\in\{128,256,320,416\}$, exactly $64$ common twists in every class; tuples with a zero option in the $320$- and $416$-classes ($64$ and $160$). Statement fixed before first build: the sentence "Without the congruence (integrality only) there are more than $2\cdot10^6$ solutions." removed (one vector, unlogged run) and moved to the Description. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
