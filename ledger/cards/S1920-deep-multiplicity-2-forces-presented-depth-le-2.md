---
id: S1920
aliases: [S1920]
kind: lemma
title: deep multiplicity two forces presented depth at most 2 - closed exact 2-covers of independent deep pieces have valuations at least -2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0041, S0100, S0144]
related: [S0442, S0146, S0764, S0562, S0666, S1921, S1723]
proofs: [attacks/round30-structure/16-layer-multiplicity.md]
referees: [attacks/round30-structure/20-referee-16.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [exact, 2-adic, multiplicity, exchange, round30]
statement_sha: 0d210ba559ce36f5
---

## Statement

Let $t$ be integral and $t=\sum_lb_ls_l$ with $b_l\in\mathbb Q(i)$ and unit-entry stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$; let $W=\{l:v(b_l)<0\}$ ($v=v_\varpi$, $\varpi=1+i$) and suppose the $s_l$, $l\in W$, are linearly independent. If $C\subseteq W$ is such that every point of $\bigcup_{l\in C}A_l$ lies in exactly two of the $A_l$, $l\in W$, and both of them are in $C$, then $v(b_l)\ge-2$ for every $l\in C$. In particular, if every point lies in at most two $A_l$ with $l\in W$, then $v(b_l)\ge-2$ for all $l$.

## Description

Self-contained re-proof, in local form, of S0442(5) (whose card is proved but unrefereed). Proof: $t_W=t-\sum_{l\notin W}b_ls_l$ is integral, so no point lies in exactly one deep piece and the two deep pieces through a point have equal valuation; valuations are constant ($-e_C$) on connected components of the cover graph of $C$. If $e_C\ge3$, the units $u_l=\varpi^{e_C}b_l$ satisfy $u_l\tau_l+u_{l'}\tau_{l'}\equiv0\pmod{\varpi^3}$ on $A_l\cap A_{l'}$; propagating along a spanning tree gives $\omega_l\in\mu_4$ with $u_l\equiv u_r\omega_l\pmod{\varpi^3}$, so $\omega_l\tau_l+\omega_{l'}\tau_{l'}\equiv0\pmod{\varpi^3}$ on every intersection, hence $=0$ exactly (a sum of two fourth roots of unity is $0$ or has valuation $1$ or $2$). Then $\sum_{l}\omega_ls_l=0$ over the component: a dependence. Reading: valuations $\le-3$ live in components of the deep cover graph containing a point of deep multiplicity $\ge3$ (sign chains, S0562; multiplicity-3 spans with any depth, S0666). Independence is necessary (dependent same-flat families can carry any coefficients).

Lattice form: if a stabilizer basis $B$ of $V$ has multiplicity $\le2$ then $\varpi^2L_V\subseteq L_B$, so $a_{\max}(V)\le2$ (apply the statement to the coordinates in $B$ of each integral vector of $V$). This was route 15's S1900, refereed by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 1) and merged here.

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Lemma 1.1 and Remark 4.2. Consistency check: no optimal decomposition in route 08's complete lists of unions of layers at $n=5,6,7$ (19 370 decompositions) or its 285 witnesses has deep multiplicity $\le2$ and presented depth $\ge3$; the 24 per level with presented depth $3$ or $4$ have deep multiplicity $3$ (`uv run --with numpy python scripts/r30_16_mu.py pkl attacks/round30-structure/logs/r30_08_M_6.pkl 6 all`, likewise for $5$, $7$).

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 1): integrality of $t_W$, equal valuations on meeting pieces, $\mu_4$ as representatives of $(R/\varpi^3)^*$, the spanning-tree propagation and its validity on non-tree edges, "two fourth roots summing to $0$ mod $\varpi^3$ cancel exactly", and the dependence $\sum_{C'}\omega_ls_l=0$ re-derived; only independence of the deep pieces is used. Consistency check re-run with identical counts (19 370 decompositions, 24 per level with deep multiplicity $3$ and presented depth $3$ or $4$). Status set to refereed.
- 2026-10-12 coordinator (ledger review): lattice form added to the Description, absorbing route 15's duplicate S1900.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Correct. Integrality, equal valuations, spanning-tree propagation and exact cancellation mod $\varpi^3$ re-derived; the local hypothesis is what the proof uses. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
