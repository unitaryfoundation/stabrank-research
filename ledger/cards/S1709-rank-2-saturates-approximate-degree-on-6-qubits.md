---
id: S1709
aliases: [S1709]
kind: computation
title: on 6 qubits rank-2 targets already attain the maximum of deg_1/8 and deg_1/16 over all 0/1 functions; compositions on <= 6 qubits do not exceed it
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0180]
related: [S1487, S1707, S1425, S1429]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md]
superseded_by:
tags: [computation, approximate-degree, composition, exact, round30]
statement_sha: 549ca9a52da707b4
---

## Statement

Let $\deg_\epsilon(f)$ be the least degree of $p\in\mathbb F_2[x_0,\dots,x_5]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$, $x$ uniform on $\mathbb F_2^6$. Every $f:\mathbb F_2^6\to\{0,1\}$ has $\deg_{1/8}(f)\le3$ and $\deg_{1/16}(f)\le4$, and both bounds are attained by $0/1$ vectors of stabilizer rank $2$, namely $\mathbf 1_{\{x_0=0,\ x_1x_2+x_3x_4=0\}}$ ($\deg_{1/8}=3$) and $\mathbf 1_{\{x_0=x_1=0,\ x_2x_3+x_4x_5=1\}}$ ($\deg_{1/16}=4$). Over the $32$ block compositions $F\circ g$ with $g\in\{\mathrm{AND}_2,\mathrm{OR}_2,W_3,\mathrm{maj}_3\}$, $F\in\{\mathrm{XOR},\mathrm{AND},\mathrm{OR},\mathbf 1_{\{|z|\equiv0(3)\}},\mathbf 1_{\{|z|\equiv1(3)\}},\mathrm{maj}_3\}$ on $k\in\{2,3\}$ blocks with $km\le6$ (padded to $6$ qubits), the maxima of $(\deg_{1/4},\deg_{1/8},\deg_{1/16})$ are $(2,3,4)$.

## Description

Exact: distances to $RM(d,6)$ by brute force ($d\le2$, all $2^{22}$ codewords of $RM(2,6)$) and by syndromes ($d=3$: coset minimum weights up to $4$ by enumeration, $5$ to $12$ by Walsh-Hadamard sumsets over the $2^{22}$ syndromes; the run finds covering radius $8$ for $RM(3,6)$, which gives the first sentence together with covering radius $2$ of $RM(4,6)$, the extended Hamming code); $\chi\le2$ by route 44's exact test of the [[S0180]] shapes. All AGL normal forms of the two shapes Q (quadric level set inside a flat) and N (flat minus subflat) were run: max $(2,3,4)$ for $\chi=2$, $(1,2,3)$ for flats. Among the compositions $W_3\otimes W_3$ (the sieve target at $m=3$, squared) has $\chi\ge3$ and degrees $(0,2,4)$. As [[S1487]] found at $n\le5$: at bounded $n$ the approximate degree saturates at rank $2$, so small cases cannot test [[S1425]] or the composition question; the data only certify the tools.

The two examples have rank exactly $2$ by the explicit decompositions $\frac12\mathbf 1_A(1\pm(-1)^q)$ and non-flat supports ($20$ and $6$ points), so the Statement does not rest on the rank-2 test.

## Evidence

Independent check (referee): `uv run --with numpy python scripts/r30_11_check.py` (covering radius $8$ of $RM(3,6)$ from scratch, $13888$ cosets of weight $8$; $\mathrm{dist}(f_1,RM(2,6))=12$, $\mathrm{dist}(f_2,RM(3,6))=6$). Literature: covering radius of $RM(m-3,m)$ is $m+2$ for even $m$ (McLoughlin 1979), $8$ at $m=6$.

`uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_05_small.py` (log `attacks/round30-structure/logs/r30_05_small.log`, peak 0.29 GiB); libraries `scripts/r30_05_rm6.py`, `scripts/r29_44_rank2.py`. Route file Section 3.3.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct after fixes by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 8): `r30_05_small.py` re-run (identical output), covering radius and both examples checked by independent code. Statement (unbuilt) amended: old "Over the $28$ block compositions", new "Over the $32$ block compositions" (the family described has $11+11+5+5=32$ members, all listed in the log; the maxima are unchanged); and old "$p\in\mathbb F_2[x_1,\dots,x_6]$", new "$p\in\mathbb F_2[x_0,\dots,x_5]$" (the examples index coordinates from $0$). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
