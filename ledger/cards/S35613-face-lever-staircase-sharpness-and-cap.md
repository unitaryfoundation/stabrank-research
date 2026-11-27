---
id: S35613
aliases: [S35613]
kind: proposition
title: cap of the uncertainty face lever - sparse traces cost one dimension each (staircase, sharp), and O(n log n) staircase flats plus the S35505 copies of Odd satisfy every face inequality
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35611]
assumes: []
concludes: []
related: [S35505, S35503, S33281, S35616, S2303, S34730, S34253]
proofs: [attacks/round53-pg/12-uncertainty-giant-webs.md]
referees: [attacks/round53-pg/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, uncertainty-principle, faces, barrier, cap]
lean:
statement_sha: f7cdc383e9ba14ee
---

## Statement

(a) For $\tau=\{1,2,3\}$, an ordering $a_1,\dots,a_{n-3}$ of $[n]\setminus\tau$, $A=\{x:x_\tau=1,\ |x|\text{ odd}\}$ and $L_j=\{x\in A:x_{a_i}=0\ (i<j),\ x_{a_j}=1\}$, one has $|\mathbf 1_\tau\rangle=\mathbf 1_A-\sum_{j=1}^{n-4}\mathbf 1_{L_j}$; here the face of $\mathbf 1_\tau$ is $A$, of dimension $n-4$, met by exactly $n-4$ other terms, so the bound $\dim W\le N+3(k-1)$ of [[S35611]](b) holds with equality ($k=1$).
(b) Let $r=\lceil128\ln n\rceil$ and $\Pi$ a family of $r$ orderings of $[n]$ in which, for every triple $\tau$ and every $a\notin\tau$, $a$ precedes all of $\tau$ in at least $r/8$ orderings (such $\Pi$ exists). For an ordering $\pi=(a_1,\dots,a_n)$ let $L^\pi_j=\{x:|x|\text{ odd},\ x_{a_i}=0\ (i<j),\ x_{a_j}=1\}$. The multiset $\Sigma^*$ of $\max(\chi(D^{n-1}_2),\lceil n/2\rceil)$ copies of the odd-weight hyperplane and all $L^\pi_j$ ($\pi\in\Pi$, $j\le n$) satisfies, with each flat in the role of a support: the inequalities of [[S35611]](a),(b),(c) at every triple, every admissible flat $W$ and every split $X,Q,Y$, and every inequality of [[S35505]].

## Description

The face lever of [[S35611]] is strictly stronger than the flat-and-junk counts of [[S35505]] (it forces $\Omega(n^2/\log n)$ copies of the odd hyperplane, and the same with the $n$ coordinate hyperplanes added), but its inequalities involve only flats, and (b) shows they cannot prove more than $\max(\chi(D^{n-1}_2),O(n\log n))$ for $\chi(D^n_3)$: in $\Sigma^*$ every triple lies in one staircase flat per ordering, and these co-covering flats cut its atom face down to the point. At any larger flat $W$ through the triple they meet $W$ in total codimension $\ge\frac r8\dim W$ and so cost $\ge2^{\dim W/8}$ phases in S2303. (a) shows that the other half of the obstacle, traces avoiding the triple, costs exactly one dimension each, so no bound below the number of sparse traces is possible; the junk of the staircase equals the junk of the face, so junk budgets do not limit it either.

So the obstacle the wave-3 brief names (terms meeting the face in proper sub-flats) consists of sparse traces avoiding the triple and co-covering terms of high codimension, and neither is controlled by the term dimensions, the number of terms or the junk. An argument beyond this cap must use the values on the traces (for instance the aligned-cancellation alternative of [[S34253]](b) on traces containing no triple).

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Sections 2.4 and 2.5 (Proposition 2.5).

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
