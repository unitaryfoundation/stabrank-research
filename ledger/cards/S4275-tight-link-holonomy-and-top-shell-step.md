---
id: S4275
aliases: [S4275]
kind: theorem
title: Trivial holonomy on tight links and an effective step for every top-shell component of a phantom-collapsible decomposition
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S2204, S2342, S2500, S3726, S4274]
assumes: []
concludes: []
related: [S3525, S3520, S3085, S3086, S0925, S4276]
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md, attacks/round36-referee/referee-N74.md, attacks/round36-referee/Y11-note.md#n2]
referees: [attacks/round36-referee/referee-N118.md]
superseded_by:
tags: [2-3-forest, cycle-holonomy, phantom-collapsible, 01-depth, round36]
lean:
statement_sha: 7b6dc19657d608ee
---

## Statement

Let $t=\sum_{l=1}^Mc_ls_l\in\{0,1\}^{2^n}$ with $s_l=\tau_l\mathbf 1_{A_l}$ stabilizer states, $e_l=-v_\varpi(c_l)$, $H_{=e}=\{l:e_l=e\}$. For $e_l\ge1$ let $u_l\in\mu_4$ be the unit with $\varpi^{e_l}c_l\equiv u_l\pmod{\varpi^3R}$, and $d_l=\varpi^{-e_l}u_l$.

1. **(Tight links.)** Fix $e\ge3$. Call $\{a,b\}\subseteq H_{=e}$ a tight link on a realised cell $\Omega_T$, $a,b\in T$, if $c_as_a+c_bs_b\in\varpi^{-(e-3)}R$ on $\Omega_T$. This covers 2-cells, pairs $\{a,b\}$ with $c_as_a+c_bs_b=0$ on $\Omega_T$, and top pairs of 3-cells whose third piece has depth at most $e-3$. Then $u_as_a+u_bs_b=0$ on $\Omega_T$, that is, $s_b=\omega_{a,b}s_a$ there with $\omega_{a,b}=-u_a/u_b$. Consequently every cycle $(l_1,\dots,l_r,l_1)$ of tight links has $\prod_{j=1}^r(-\omega_{l_j,l_{j+1}}^{-1})=1$.

2. **(Top-shell step.)** Suppose moreover that $(s_1,\dots,s_M)$ is $K$-linearly independent, that $(B,t)$ is phantom-collapsible above shell $2$ (`S4274`), and that $E:=\max_le_l\ge3$. Fix on every realised cell with $|T|\ge4$ meeting $H_{=E}$ a terminal reduction with at most $3$ terms of depth $>2$ in $T^*$. Let $\Gamma$ be the graph on $H_{=E}$ with $a\sim b$ if $\{a,b\}$ is a realised 2-cell, the top pair of a realised 3-cell, or a pair deleted by (E) or collapsed by (G) in one of the fixed reductions. Then every connected component $\mathcal C$ of $\Gamma$ has an **effective step**: a realised cell $T$ meeting $\mathcal C$ such that either $|T|=3$, the top pair of $T$ lies in $\mathcal C$, and the third piece has depth $E-1$ or $E-2$; or $|T|\ge4$, the family $T^*$ has exactly two terms of depth $E$, at least one of them in $\mathcal C$, and its next shell is $E-1$ or $E-2$.

## Description

Successor of [[S3525]], which round 36 refuted (referee N74). The definition went to [[S4274]]. What was wrong:

- Clause 2 of the root fails on a rigid 30-piece product of the chain $L=1$ with a 5-piece span: the top-shell component $\{u\otimes g\}$ of the graph of 2-cells and 3-cells lies only in $\ge4$-cells that reduce to nothing, so it has no effective step, and coordinates are unique, so no shift exists.
- Its "because" clause does not stand: an unpinned mode cannot be shifted; it would vanish identically, against independence.
- Clause 1 of the root fails on 2-cell plus 3-cell loops: in the chain, $u,u'$ have a 2-cell of ratio $-1$ and a 3-cell of ratio $+1$, of holonomy $-1$ (S2505(2a)), and that chord is the step.

What changed. Clause 1 is restricted to tight links. Clause 2 enlarges the link set by the pairs of the reductions, so the top-shell piece of the example is linked to its partners, and an effective step may survive inside a $\ge4$-cell. Exchange-minimality and the shift are gone; neither is used. Independence is used in clause 2 only. In the example each $u\otimes g$ is linked to $u\otimes f_j$, and the component steps across a 3-cell of depths $(4,4,2)$ at $b_j$.

Proof of clause 1. Multiply by $\varpi^e$: since $\varpi^ec_l\equiv u_l$ mod $\varpi^3R$ ([[S2342]](1)) and $s_l$ has values in $\mu_4$, $u_as_a+u_bs_b\in\varpi^3R$ on $\Omega_T$. A sum of two elements of $\mu_4$ has valuation at most $2$ or is $0$. The product telescopes: $-\omega_{a,b}^{-1}=u_b/u_a$. The holonomy is that of [[S2204]].

Proof of clause 2: `attacks/round36-referee/Y11-note.md`, N2, after note 7 of referee N74. If $\mathcal C$ had no step, then $\sum_{l\in\mathcal C}d_ls_l$ would vanish on every realised cell.

`uses` against the root: S2505, S2507, S3085, S3086, S3520, S3720, S3721 are dropped, and S2204, S2342, S2500, S4274 added. The proof is direct; S3520 is its model, not a step.

## Evidence

- `attacks/round36-referee/referee-N74.md`, S3525: counterexample, notes 1 to 7, "Clauses that stand".
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.7(1).
- `attacks/round36-referee/Y11-note.md`, N2.

## History

- 2026-10-31 created in round 36 by agent Y11 as the successor of S3525.
- 2026-10-31 Created by Y11 as the successor of S3525. attacks/round36-referee/Y11-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N118.md`): Correct. Clause 1: multiply by $\varpi^e$, two units sum to $0$ or valuation at most $2$. Clause 2: Y11 N2 rechecked cell by cell; every depth-$E$ term is original and its partner has depth $E$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
