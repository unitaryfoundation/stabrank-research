---
id: S4146
aliases: [S4146]
kind: computation
title: Numerical check of layer-hull parity, free-cone vanishing, distance-4 quotient code, sunflower weights, and pivot-pinned outside subflats
status: proved
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S2820, S2821, S2822, S2823, S2824]
assumes: []
concludes: []
related: [S2827, S2569, S4142, S4066]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, scripts/r31_27_layer_hull_check.py, attacks/round36-referee/referee-N11.md]
referees: []
superseded_by:
tags: [round36, computation, dicke, layer-hull, sunflower, successor]
lean:
statement_sha: a0d5a414570dd645
---

## Statement

Executing `scripts/r31_27_layer_hull_check.py` under `scripts/run_capped.py --gib 4 --floor 6` (peak RSS $0.04$ GiB) verifies with zero errors:
1. Across all $k\in\{2,3,5\}$, petal sizes $1\le t_*\le k$, and $m=5$, the exact anchored sunflower Hamming weight formula $|x_0+\sum_{j\in J}v_j|=k+2\lfloor|J|/2\rfloor t_*$ ([[S2822]]) holds for all $2^m=32$ subsets $J\subseteq[m]$.
2. Across $720$ random non-zero polynomials $Q:\mathbb F_2^d\to\mathbb F_2$ of degree $r\in\{1,2,3\}$ on $d\in\{7,8,9\}$ for $k\in\{2,3\}$, pinning a $(k+1)$-subset $I_+\subseteq[d]\setminus S_*$ disjoint from a maximal-degree monomial $S_*$ of $Q$ yields $|\{z\in F_{I_+}:Q(z)=1\}|\ge2^{d-k-1-\deg(Q)}$ ([[S2824]]).
3. Across $899$ non-empty layer sections $A\cap\Lambda_k$ ($299$ at $k=2$, $305$ at $k=3$, $295$ at $k=5$ for $n\in\{8,10,11\}$ and $d^{(k)}(A)\le10$):
   - every $y\in A^{(k)}$ satisfies $|y|\equiv k\pmod2$, $C_0(A^{(k)})=\emptyset$, and $0\notin A^{(k)}$ for odd $k\in\{3,5\}$ ([[S2820]]);
   - $|V_{\mathrm{var}}(A^{(k)})|\le(k-r_1)(d^{(k)}(A)+1)$, and $|A\cap\Lambda_k|\le D_{k-r_1}(d^{(k)}(A))$ for sections with $r_1\ge1$ ([[S2820]]);
   - the hull quotient code $\bar A_0^{(k)}$ is an even-weight code of minimum distance $d_{\min}(\bar A_0^{(k)})\ge4$, $\bar A^{(k)}\cap\Lambda_2$ is a matching of size $\le\min(d_{\mathrm{code}}^{(k)}(A)+1,\lfloor q_{\mathrm{nz}}^{(k)}(A)/2\rfloor)$, $\bar A^{(k)}\cap\Lambda_3$ has maximum vertex degree $\le d_{\mathrm{code}}^{(k)}(A)+1$, and $|A\cap\Lambda_k|\le(1+(\frac{k-1}2+\frac1k)s_{\max}^{(k)}(A))D_{k-1}(d^{(k)}(A))$ ([[S2821]]);
   - $q_{\mathrm{swap}}(A,x_0)\ge\lceil(d_{\mathrm{pair}}^{(k)}(A)-(k-r_1))/2\rceil$ ([[S2823]]);
   - for every $(k+1)$-subset $I_+\in\binom P{k+1}$ of RREF pivots of $A^{(k)}$ ($d^{(k)}(A)\ge k+1$), the subflat $F_{I_+}(A^{(k)})$ has cardinality $2^{d^{(k)}(A)-k-1}$ and lies in $\Lambda_{k+2}\cup\Lambda_{k+4}\cup\cdots$ ([[S2824]]).

## Description

Corrected form of S2827, which is Overclaimed in three small places. Referee N11 read the script and did not run it. Three phrases of the root go:
- "preserves $\deg(Q|_{F_{I_+}})=\deg(Q)$": no line computes that degree; lines 245-246 count ones only;
- $|A\cap\Lambda_k|\le D_{k-r_1}$ at $r_1=0$: lines 95-96 test it only inside `if r1 >= 1`;
- "maximum array shape $(4096,12)$": line 250 prints a literal; the largest array is the $n=11$ grid, $(2048,11)$.

The mathematics of all three is proved elsewhere (S2824(2), S2820(3)). Nothing was lost. The counts $720$ and $899$ match the code and rest on the log in route 27, section 6; they were not rerun.

## Evidence

- Script `scripts/r31_27_layer_hull_check.py`.
- `attacks/round31-argon/27-layer-hull-compression-k2-k3.md`, Section 6 (log).
- `attacks/round36-referee/referee-N11.md`, S2827.

## History

- 2026-10-30 created in round 36 by agent Z7, corrected form of S2827.
- 2026-10-30 attacks/round36-referee/Z7-report.md: corrected form of S2827.
