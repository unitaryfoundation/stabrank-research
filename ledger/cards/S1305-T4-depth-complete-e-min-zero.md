---
id: S1305
aliases: [S1305]
kind: computation
title: all 225 rank-4 spans and 449 optimal decompositions of T^4 - e_min_pi(t_4) = 0 (121 spans with L_S = L_V), the rest 2; presented depths 0,2,4,6
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0010, S0100, S0101, S1300, S1301]
assumes: []
concludes: []
related: [S0055, S1304, S1309]
proofs: [attacks/round29-depth/35-tstate-depth.md, scripts/r29_35_enum4.py]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, T-state, computation, ground-truth, complete-list]
lean:
statement_sha: 6c80c64b667771e4
---

## Statement

The $225$ four-dimensional stabilizer-spanned subspaces $V$ with $t_4\in V\otimes K$ fall into $9$ orbits (sizes $3,6,16,16,24,32,32,48,48$); $209$ have $4$ rays and $16$ have $8$; they contain $449$ optimal decompositions. With [[S1300]]: $121$ spans (orbits of sizes $3,6,32,32,48$) have $L_V=L_S(V)$ and $e^{\min}_\pi(V,t_4)=0$; $16$ spans have exponents $[0,0,2,2]$, $72$ have $[0,0,0,2]$ with $4$ rays, and the $16$ eight-ray spans have $[0,0,0,2]$, all these with $e^{\min}_\pi(V,t_4)=2$. Hence $e^{\min}_\pi(t_4)=0$. The presented depths of the $449$ decompositions are $0$ ($121$), $2$ ($232$), $4$ ($64$), $6$ ($32$), the last two only in the eight-ray spans. All depths are even.

## Description

Complete ground truth at $n=4$, re-deriving round 10's classification ([[S0010]]) independently (numpy port of `attacks/round10-nonpauli/t4_step1.py`, `t4_complete.py`, `t4_close.py` with a self-generated list of the $36720$ states; the counts $225$, $9$ orbits, $449$ match; completeness rests on the exhaustiveness argument of that projection-lift enumeration, as in S0010) and adding the exact lattice data. The $T$-state depth sequence over complete lists is $e^{\min}_\pi(t_n)=0,0,3,0$ for $n=1,2,3,4$: not monotone, so there is no forced growth at small $n$ (compare [[S1309]]). Completeness of the span list: every $4$-dimensional stabilizer-spanned $V\ni t_4$ has a stabilizer basis, which is an optimal decomposition (a zero coefficient would give rank $3$), so the spans are exactly those of the 449 decompositions of [[S0010]] (refereed); both enumerations (round 10, route 35) are float searches with exact verification of what they find. The exact data were reproduced span by span on all 225 spans by independent code (route 48: `scripts/r29_48_n4.py`, `scripts/r29_48_n4b.py`). The eight-ray spans show the basis-dependence of presented depth ([[S0055]]): one span has bases of depth $2$, $4$ and $6$, while its $e^{\min}$ is $2$ ([[S0101]]).

## Evidence

`uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_35_enum4.py`, log `attacks/round29-depth/logs/r29_35_enum4.log` (103 min, peak 0.21 GiB); route file Computed 2.8. The candidate spans are found in floating point and every span and decomposition is then verified and measured exactly (`scripts/r29_35_lib.py`).

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1305, Commands 5, 6): own stabilizer list, own one-kill lifts ($\Pi_{+X}$ on one qubit, $\Pi_{-XX}$ on two) and the products of the $n=2$ decomposition, closed under $\langle C_i,S_4,S^{\otimes4}\circ\mathrm{conj}\rangle$, recover all 225 spans in the 9 orbits; own exact code (Smith over $\mathcal O_{(\pi)}$, all bases, norm valuations) reproduces every invariant and the distributions $\{0:121,2:232,4:64,6:32\}$, $\{0:121,2:104\}$, $\delta=0$ throughout. Completeness rests on S0010 (refereed), which suffices. Status set to refereed.
