---
id: S1681
aliases: [S1681]
kind: computation
title: two ancillas, L = 1 - no 0/1 lift in V of a deep two-strand chain vector with edge bound >= M, for every two-ancilla functional; so no lossless two-ancilla lift into V of a rank-6 deep vector
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0662, S0663, S1320, S1321, S1540, S1541, S1543, S1545, S1680, S0921]
assumes: []
concludes: []
related: [S1546, S1330, S1322, S1682, S1683, S1542, S1544]
proofs: [attacks/round30-structure/04-mixed-lifts.md, scripts/r30_04_fast.py, scripts/r30_04_fast2.py, scripts/r30_04_par.py]
referees: [attacks/round30-structure/19-referee-04.md]
superseded_by:
tags: [computation, chain, lift, contraction, 0/1-target, round30]
statement_sha: 20ba5dd79c234a69
---

## Statement

Let $V$ be either of the two non-degenerate two-strand chain spans with $L=1$ ($n=5$, $M=6$) of `r29_03_halving.build(4, 1, Random(1), rand)`, trials $1$ and $2$, and $\varphi$ any stabilizer state on $2$ ancillas. For every $c\in V\cap D_\varphi^{\rm atoms}$ with $e^{\min}(V,c)\ge3$ and edge-DP bound $\mathrm{UB}(c)\ge6$ ([[S1545]]) there is no $\tilde t\in\{0,1\}^{2^7}$ with $\Phi_\varphi\tilde t=c$ and a decomposition $\tilde t=\sum_{l\le6}\gamma_l\tilde s_l$ into stabilizer states with $\Phi_\varphi\tilde s_l\in\mathbb Q(i)^\times r_l$, $(r_l)$ the pieces of $V$. Consequently, every two-ancilla $0/1$ lift with at most $6$ terms whose contracted decomposition lies in $V$ contracts onto a vector with $e^{\min}(V,c)\le2$ or $\chi(c)\le5$; in particular no lossless lift ([[S1321]]) through two ancillas of a $c\in V$ with $\chi(c)=6$ and $e^{\min}(V,c)\ge3$ has a rank-attaining decomposition whose contraction lies in $V$.

## Description

Answers the smallest case of [[S1546]] (two ancillas, $L=1$) negatively for all lift types at once, including mixed lifts with cancelling fibres and $\sigma_l\ne1$, within the scope "the lifted decomposition contracts onto a basis of $V$" (automatic for a lossless lift when $V$ is the unique rank-attaining span of $c$, [[S1320]](3); at $L=1$ the only rays of $V$ are the pieces, [[S0663]]). Method: the Walsh form [[S1680]] reduces a lift to stabilizer states $s'_l$ with slice $0$ equal to $r_l$; each Walsh slice is one of $129^6$ tuples and must satisfy $\sum_lx_lo_l\equiv c\pmod 2$ (class-level sets, [[S1682]]) and the pointwise sets $B_z(c(x))$; surviving triples are combined with the exact column and stabilizer tests. Full-support $\varphi$ fall into $6$ classes under affine relabelling of the ancillas, $\mu_4$ scaling and conjugation ($\mathbf 1$, $(1,1,1,-1)$, $(1,1,i,i)$, $(1,1,i,-i)$, $(1,1,-1,-1)$, $(1,i,-1,-i)$); $\varphi$ with support $1$ or $2$ reduce to a slice ($c$ is $0/1$, [[S0921]]) or to one ancilla ([[S1543]]), so $\chi(c)\le5$; for them the Statement holds vacuously, since their value sets are $\mu_4$ multiples of $\{0,1,2\}$, $\{0,\pm1\}$, $D_{\pm i}$ and no deep vector of these chains with such values has $\mathrm{UB}\ge6$ (referee route 19, `scripts/r30_19_phis.py`: maximal UB $5$ on trials $1,2,3$). Every vector with $\chi(c)=6$ has $\mathrm{UB}\ge6$, so it is covered. Lifts in $V$ of deep vectors do exist at $\mathrm{UB}\le5$ (e.g. $28$ on chain 1 for $\varphi=\mathbf 1$, $180$ for $(1,1,1,-1)$, with genuinely mixed slice sizes such as $(2,5,7,2)$); they contract onto vectors with $\chi(c)\le5$ (some, such as $c\otimes\delta_0$ for deep $0/1$ $c$, are lossless in the sense of [[S1321]] but of rank $<M$). Scope: the two chains named in the Statement (a third chain, trial $3$, gives the trial-1 histogram); other $L=1$ chains are not covered by the computation. Where the exclusion comes from, for $\varphi=\mathbf 1$: every deep vector with $\mathrm{UB}\ge6$ takes a value in $\{3,4\}$ somewhere (vectors with values in $\{0,1,2\}$ have $\mathrm{UB}\le5$, [[S1545]]), and there the Walsh slices must be small ($|b_z|\le\min(c,4-c)$ for $\varphi=\mathbf 1$), which the parity tuples do not achieve. This mechanism is specific to $k=2$; it does not by itself extend to more ancillas or to $L\ge2$.

## Evidence

- `attacks/round30-structure/04-mixed-lifts.md` Section 2 (per-functional tables). Scripts `scripts/r30_04_fast.py`, `scripts/r30_04_fast2.py` (with `scripts/r30_04_par.py`), cross-checked against the direct search `scripts/r30_04_mixed.py` and against each other; logs in `attacks/round30-structure/logs/` and on the box (`~/stabrank-research/logs/r30_04_h_*.log`; the `r30_04_g_*` logs there are aborted first attempts).
- Referee (route 19, `attacks/round30-structure/19-referee-04.md` Section 7): independent code `scripts/r30_19_lib.py`, `r30_19_mitm.py`, `r30_19_comb.py`, `r30_19_lift.py` (only route 03's builder and route 50's refereed cell code shared) reproduces the $\varphi=\mathbf 1$ tables of both chains exactly; the box logs of the complex functionals were audited (part sums equal the stated totals).

## History

- 2026-10-10 created in round 30 by route 04.
- 2026-10-10 refereed Correct after fix by round 30 route 19 (`attacks/round30-structure/19-referee-04.md` Sections 3, 7): coverage of lossless lifts with contracted span $V$ re-derived (S1320(3), S0663); the $\varphi=\mathbf 1$ tables of both chains reproduced exactly by independent code; the $6$ functional classes and the vacuity for non-full-support $\varphi$ checked (`scripts/r30_19_phis.py`); complex-functional box logs audited. Statement fixed before first build: old final clause "none is lossless in the sense of [[S1321]]", new "in particular no lossless lift ([[S1321]]) through two ancillas of a $c\in V$ with $\chi(c)=6$ and $e^{\min}(V,c)\ge3$ has a rank-attaining decomposition whose contraction lies in $V$" (lifts such as $c\otimes\delta_0$ of deep $0/1$ $c$ are lossless with $\chi(c)\le5$); title likewise; `uses` + S1321; Description corrected (modulus claim only for $\varphi=\mathbf 1$, scope, box logs). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
