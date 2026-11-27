---
id: S4410
aliases: [S4410]
kind: proposition
title: a cluster whose sum is constant on the cells of a flat is replaced by 1 + d states, and by 1 state when the corrections merge into bridge pieces
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0001, S0100, S3721]
assumes: []
concludes: []
related: [S3527, S4273, S4272]
proofs: [attacks/round38-prove/P10-note.md]
referees: [attacks/round38-prove/referee-Q19.md]
superseded_by:
tags: [cut-ideal, rank-deficit, phantom-clusters, round38]
lean:
statement_sha: 6401dd10152bd371
---

## Statement

Let $t=\sum_{l\in[M]}c_ls_l$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)$ and $s_l$ stabilizer states (`S0100`). Let $C\subseteq[M]$, $r=|C|$, let $A$ be an affine flat containing $\mathrm{supp}\,s_l$ for all $l\in C$, let $F_1,\dots,F_d$ ($d\ge0$) be pairwise disjoint non-empty affine subflats of $A$, $N=A\setminus\bigsqcup_bF_b$, and $h=\sum_{l\in C}c_ls_l$. Suppose $h\equiv n$ on $N$ and $h\equiv h_b$ on $F_b$ for constants $n,h_b$. Then:

1. $h=n\mathbf 1_A+\sum_b(h_b-n)\mathbf 1_{F_b}$ and $\chi(t)\le M-r+1+d$.
2. If $l_1,\dots,l_d\in[M]\setminus C$ are distinct and each $E_b=(h_b-n)\mathbf 1_{F_b}+c_{l_b}s_{l_b}$ has $\chi(E_b)\le1$, then $\chi(t)\le M-(r-1)$.
3. The constancy of $h$ holds if $t\equiv n$ on $N$ and $\sum_{l\notin C}c_ls_l=0$ on $N$, and if on each $F_b$ the function $t$ is constant, $s_{l_b}$ is constant, and the other pieces outside $C$ active on $F_b$ form pairwise disjoint subsets with zero sum on $F_b$.

## Description

Successor of [[S3527]], which is refuted: its examples have $t$ non-constant on $N_p$, and rank-attaining decompositions with $d_p=1$, $d_p=2$ break the bound $M-(r_p-1)$. What survives is the fusion of a cluster when its sum is constant on the cells of its flat, with exact local phantoms deleted by [[S3721]]. The saving $r-1$ needs each bridge correction to merge into its bridge piece, which the root assumed through "edge-gluing". The global version without phantoms, on order ideals, is [[S4273]](3); for bridge forests, [[S4272]].

If $s_{l_b}=\alpha\mathbf 1_{F_b}+\gamma\mathbf 1_{B_b}$ with $F_b\sqcup B_b$ a flat and $g_b=t|_{F_b}$, then $E_b=(g_b-n)\mathbf 1_{F_b}+c_{l_b}\gamma\mathbf 1_{B_b}$, so $\chi(E_b)\le1$ when $g_b=n$ or $c_{l_b}\gamma/(g_b-n)\in\mu_4$.

## Evidence

`attacks/round38-prove/P10-note.md`, section S4410. Needs a referee.

## History

- 2026-10-31 created in round 38 by agent P10 as the successor of S3527.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q19.md`): Correct. Both sides of clause 1 checked on $N$, each $F_b$ and off $A$; term counts $1+d+M-r$ and $M-r+1$ exact; clause 3 is a subtraction by S3721. $d=0$, $r=0$, $N=\emptyset$ pass. |
- 2026-10-31 Created in round 38 as successor of S3527: fusion of a cluster constant on the cells of its flat, with local phantoms deleted; see attacks/round38-prove/P10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
