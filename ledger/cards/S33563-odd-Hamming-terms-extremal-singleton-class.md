---
id: S33563
aliases: [S33563]
kind: theorem
title: odd Hamming terms - the singleton-class stabilizer states with the most weight-3 points; full reach, every slice served; chi >= n - 2 in the singleton class
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S2605, S33562]
assumes: []
concludes: []
related: [S33281, S33300, S33286, S33565, S4100]
proofs: [attacks/round52-first-rungs/31-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/36-referee-31.md]
superseded_by:
tags: [Dicke, third-layer, structure, restricted-class, barrier]
lean:
statement_sha: 0b45953f1b57b2fc
---

## Statement

Let $s$ be a stabilizer state on $n$ qubits whose support $A_s$ consists of odd-weight vectors and whose direction space has minimum distance $\ge3$. Then $|A_s\cap\Lambda_3|\le\frac13\binom n2$, with equality iff $n=2^m-1$ and, for some bijection $i\mapsto g_i$ from $[n]$ onto $\mathbb F_2^m\setminus\{0\}$, $A_s=\{x:|x|\text{ odd},\ \sum_ix_ig_i=0\}$. Consequently every decomposition of $\sum_{|x|=3}|x\rangle$ by stabilizer states whose direction spaces have minimum distance $\ge3$ has at least $n-2$ terms.

## Description

The extremal sets are the odd halves $A_H$ of the Hamming codes: dimension $n-m-1$, no points of weight $\le2$, weight-3 points the lines of $PG(m-1,2)$ (an STS), reach and balanced set $[n]$, a perfect matching of target points in every slice $x_i=1$ and exactly one target point in every pair slice. Proof of extremality: odd support gives a functional $\varphi$ equal to $1$ on all column labels $\lambda_i$ and on $\sigma$; equality forces $\sigma\notin\{\lambda_i\}$, and $\{0\}\cup\{\lambda_i+\sigma\}$ is closed under addition. For the bound, $\Pi_{\rm odd}$ keeps the class, then covering. Equality needs $n-2$ relabelled odd Hamming terms whose line systems partition the triples (a large set of projective triple systems) with all junk at odd weights $\ge5$ cancelling; whether this ever happens is open.

Barrier (proved in the route file, Section 1.5). The uniform average of all relabelings of $\mathbf 1_{A_H}$, of total weight $n-2$, covers every triple with weight $1$ and meets every slice $x_J=1$, $|J|\le3$. So the linear program "covering plus slice counts with floors $\le n-2$" has value $\le n-2$; with the proved floors, the reach law [[S33286]] and all slice-incidence counts cannot pass $n-2$ on any class containing these terms. A superlinear proof must charge such terms for their junk. Contrast: at layer 2 a term covers at most $\frac n2K(s)$ target points, so quadratic coverage needs a column class of size $\Theta(n)$ ([[S4100]]); layer 3 is the first layer where class-size-$1$ terms cover $\Theta(n^2)$ target points.

## Evidence

`attacks/round52-first-rungs/31-quadratic-third-layer.md`, Sections 1.3 and 1.5.

## History

- 2026-11-22 created in round 52 by line 31.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/36-referee-31.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
