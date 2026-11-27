---
id: S1325
aliases: [S1325]
kind: computation
title: one-ancilla 0/1 lifts of the rigid span V4 - depth 4 survives only for 0/1 vectors (rank <= 3); depth-3 lifts are 1_A + i 1_B
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0940, S1860, S1320, S1329]
assumes: []
concludes: []
related: [S1321, S1322, S0588, S0585]
proofs: [attacks/round29-depth/36-unit-tower-growth.md, scripts/r29_36_lift.py]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [computation, contraction, lift, 0/1-target, round29]
lean:
statement_sha: 90600a95812c7b41
---

## Statement

Let $V_4$ be the rigid span of [[S0940]] (4 qubits, cells $C_{00},C_{01},C_{10},C_{11}$) and $\varphi=(1,\varphi_1)$, $\varphi_1\in\mu_4$. Among the vectors $c\in V_4$ with values in $\{0,1,\varphi_1,1+\varphi_1\}$ (these are all contractions $\Phi_\varphi\tilde t$ of $0/1$ vectors $\tilde t$ on $5$ qubits that lie in $V_4$) and $e^{\min}(V_4,c)\ge3$, those that are $\Phi_\varphi\tilde t$ for some $\tilde t=\sum_{l\le4}(\beta_l/\sigma_l)\tilde s_l\in\{0,1\}^{32}$ with $\Phi\tilde s_l=\sigma_ls_l$ ($c=\sum\beta_ls_l$) are exactly: the $0/1$ vectors and their $\mu_4$-multiples (depth $4$, trivial lifts), and, for $\varphi_1=\pm i$, the vectors $\mathbf 1_A+\varphi_1\mathbf 1_B$ for certain cell sets $A,B$ (depth $3$; each has a product lift $\tilde s_l=f_l\otimes s_l$). The trivial ones have $\chi(c)\le3$ ([[S0589]]) and each of their lifts is a Clifford image $\tilde t(x,y)=c_0(x)[y=h(x)]$ of $|0\rangle c_0$ ($c_0$ a $0/1$ vector, $h$ affine or constant), so $\chi(\tilde t)=\chi(c)\le3<4$ and no lifted span is rank-attaining; $\chi(\mathbf 1_{C_{10}}+i\mathbf 1_{C_{11}})\le3$.

## Description

The smallest deep span ($a_{\max}=4$ at $M=4$) admits no lossless one-ancilla $0/1$ lift that keeps its full depth: the only vectors whose values exceed $\{0,1\}$ and that lift at all have depth $3$, and they arise from pairs of $0/1$ cell vectors whose coefficient vectors have equal absolute values. No vector with a cell value $2$ ($\varphi_1=1$) lifts. Method: every piece is full-support, so its lift options are the $65$ of [[S1329]] (cases 1 to 3); all $65^4$ combinations were tested by meet in the middle with exact dyadic arithmetic. The rank of the other depth-3 liftable vectors (e.g. cell values $(1,i,1+i,1+i)$; the rank-3 search `logs/r29_36_rank_1i.log` stopped at $8000$ of $36720$ choices of $r_1$ without a hit, so $\chi\in\{3,4\}$ is open) is not decided here; a lossless one would give a depth-3 rank-attaining span of a $0/1$ target of rank $4$ on $5$ qubits, and $A_{01}(4)\ge3$ only if all rank-attaining spans of $c$ are deep. Losslessness is sufficient, not necessary, for the lifted span to be rank-attaining: for the depth-3 lifts (none of graph form) $\chi(\tilde t)$ itself is undecided, and $\chi(\tilde t)=4$ would already give a rank-attaining span of depth $\ge3$ ([[S1320]](2)) of a $0/1$ target on $5$ qubits.

## Evidence

- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_36_lift.py 3` (log `attacks/round29-depth/logs/r29_36_lift.log`).
- `uv run --with numpy python scripts/r29_36_rank.py 0 0 1 i 200`: $c=(1-i)\delta_{0100}+i\,r-r'$ for two stabilizer states $r,r'$ (floating residual $10^{-15}$ with Gaussian-integer coefficients and $\mu_4$-valued rays, hence exact).
- Route file Computed 3.1 to 3.3.
- Independent re-check (route 46): `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_46_v4lift.py 3` (log `attacks/round29-depth/logs/r29_46_v4lift.log`): menus found by brute force over all $5$-qubit stabilizer rays with support dimension $\ge4$ ($65$ per piece, $v(\sigma)$ histogram $\{0:32,1:32,2:1\}$), exact Gaussian-integer meet in the middle; tried/liftable $40/8$, $192/48$, $40/16$, $192/48$ for $\varphi_1=1,i,-1,-i$ and every per-vector 4-tuple count agree with route 36; every depth-4 lift is of graph form; every depth-3 liftable vector has a product lift.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct after fixes by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 6): enumeration re-implemented independently, all counts reproduced. Statement fixed before first build. Old: "(depth $3$; the first lift found is always a product lift by $(|0\rangle\pm|1\rangle)\otimes s_l$). The trivial ones have $\chi\le3$ ([[S0589]]), so none is lossless;". New: "(depth $3$; each has a product lift $\tilde s_l=f_l\otimes s_l$). The trivial ones have $\chi(c)\le3$ ([[S0589]]) and each of their lifts is a Clifford image ... so $\chi(\tilde t)=\chi(c)\le3<4$ and no lifted span is rank-attaining;" (the trivial lifts are lossless in the sense of [[S1321]]; what fails is rank attainment of the lifted span, which route 46 checked). Description: rank log status and the sufficiency remark added. Status set to refereed.
- 2026-10-14 uses updated from S0589 to its replacement [[S1860]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
