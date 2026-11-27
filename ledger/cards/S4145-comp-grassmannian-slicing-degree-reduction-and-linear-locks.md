---
id: S4145
aliases: [S4145]
kind: computation
title: Computational check of point-anchored Grassmannian slicing, relative-phase degree bounds, linear top-pair locks, and threshold tables
status: proved
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2780, S2781, S2782, S4141]
assumes: []
concludes: []
related: [S2785, S4140, S0338, S0351, S2149]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, scripts/r31_25_local_sl_kraft_slicing_verify.py, attacks/round36-referee/referee-N10.md]
referees: []
superseded_by:
tags: [round36, computation, verification, grassmannian, 3-cells, successor]
lean:
statement_sha: 206fc614385af7ae
---

## Statement

The capped verification suite `scripts/r31_25_local_sl_kraft_slicing_verify.py` (reported in route 25, section 6, with exit code $0$ under `scripts/run_capped.py`) computationally verifies:
1. For all $d\in\{3,4,5\}$, $1\le d_0<d$ and $1\le c_l\le d$, exact enumeration of the Grassmannian $\mathrm{Gr}(d_0,d)$ over $\mathbb F_2$ confirms $\mathbb E_{U\in\mathrm{Gr}(d_0,d)}[|(x_0+U)\cap B_l|]=2^{d-c_l}(2^{d_0}-1)/(2^d-1)<2^{d_0-c_l}$ and $\Pr_U[(x_0+U)\cap B_l\ne\emptyset]\le\mathbb E_U[|(x_0+U)\cap B_l|]<2^{d_0-c_l}$ ([[S2780]]).
2. Across $600$ random $\mathbb Z_4$-quadratic phase combinations on $\mathbb F_2^6$ for $m=|T|\in\{1,2,3,4\}$, exact fast Moebius ANF transformation confirms $\deg_{\mathbb F_2}(P_T^{\ne0})\le3(m-1)$ and $\deg_{\mathbb F_2}(P_T^{\mathrm{bad}})\le3(m-1)$, vacuously at $m=3,4$ since $d=6$, and confirms $|\mathrm{supp}(g_{\{l_1,l_2\}})|\ge2^{d-2}$ whenever $g_{\{l_1,l_2\}}$ takes both $0$ and a non-zero value ([[S2781]]).
3. For $\varpi^3$-normalized $c_i=\varpi^{-e_i}(1+\varpi^3r_i)$ with each $r_i$ over five values, $e_1=e_2>e_3$ and $e_1-e_3\in\{1,2,3,4\}$, the script confirms the linear locks of [[S4141]](2): $\zeta_{12}\in\{i,-i\}$ at gap $1$ and $\zeta_{12}\in\{1,-1\}$ at gaps $2,3,4$. At gap $1$ each $\zeta_{13}\in\mu_4$ matches exactly one $\zeta_{12}$ with valuation at least $3$. At gaps $3,4$, $\zeta_{12}=-1$ is the only phase with $v_\varpi(1+\zeta_{12}+\varpi^{e_1-e_3}\zeta_{13})\ge3$.
4. Exact tabulation of the hybrid thresholds $d_{\mathrm{SL-RM}}(m,k)$ and $d^+_{\mathrm{SL-RM}}(m,k)$ gives $(d_{\mathrm{SL-RM}},d^+_{\mathrm{SL-RM}})=(3,6),(7,9),(13,14)$ for $m=1,2,3$ at $k=2$; $(4,8),(10,11),(16,17)$ for $m=1,2,3$ at $k=3$; and $(6,12),(14,16),(21,23)$ for $m=1,2,3$ at $k=5$ ([[S2782]]).

## Description

Corrected form of S2785, which is Overclaimed in clause 3. The script never asserts the gap-2 lock $\zeta_{12}=+1$, and at gap $1$ it asserts only that one $\zeta_{12}$ matches each $\zeta_{13}$, never which one. It also runs $r_i$ over five values, so "exhaustive" was loose, though harmless modulo $\varpi^3$.

The two claims the script does not reach are proved by hand in S4141(2). Nothing was lost.

The referee read the script and did not run it. No log is in the repository, so the sealed "peak RSS $<0.01$ GiB and zero assertion failures" is replaced by what route 25 section 6 records. Clause 4 is checked by hand in `attacks/round36-referee/referee-N10.md` (note on S2782). Route 25's table calls $m=116$ the crossover; the true crossover is $m=131$; that table is not sealed here.

`uses` names the subjects of the checks, as in the root.

## Evidence

- Script `scripts/r31_25_local_sl_kraft_slicing_verify.py`, function `test_deep_3cell_top_pair_phase_locking`.
- `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md`, Section 6.
- `attacks/round36-referee/referee-N10.md`, S2785.

## History

- 2026-10-30 created in round 36 by agent Z7, corrected form of S2785.
- 2026-10-30 attacks/round36-referee/Z7-report.md: corrected form of S2785.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
