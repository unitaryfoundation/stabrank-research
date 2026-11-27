---
id: S35655
aliases: [S35655]
kind: proposition
title: staircase lift - a stabilizer state equals its lift to any larger flat minus r aligned restrictions; local UD fails for independent and near-optimal decompositions
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0030]
assumes: []
concludes: []
related: [S35650, S35651, S35660, S34552, S33280]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: [attacks/round53-pg/16-referee-13.md]
superseded_by:
tags: [Dicke, third-layer, dimension, adversary, staircase]
lean:
statement_sha: 66c6c20f5f951e85
---

## Statement

(a) Let $s$ be a stabilizer state with support flat $A$, $\dim A=d$, and $F\supseteq A$ a flat of dimension $d+r$. There are a stabilizer state $\tilde s$ with support $F$ and $\tilde s|_A=s$, and flats $F'_1,\dots,F'_r$ partitioning $F\setminus A$ with $\dim F'_j=d+j-1$, such that $s=\tilde s-\sum_{j=1}^r\tilde s\mathbf 1_{F'_j}$, and these $r+1$ stabilizer states are linearly independent.
(b) For $n\ge4$ and $|\tau|=3$, $|\mathbf 1_\tau\rangle$ is a combination of $n$ linearly independent stabilizer states of which exactly one, $\mathbf 1_{\mathrm{Odd}}$ (dimension $n-1$), contains $\mathbf 1_\tau$.
(c) For $r\ge2$, $n=3r$ and disjoint triples $\tau_1,\dots,\tau_r$, $g_r=\sum_i|\mathbf 1_{\tau_i}\rangle$ has $\lceil r/2\rceil\le\chi(g_r)\le r$ and a decomposition into $4r-1\le8\chi(g_r)$ linearly independent stabilizer states containing a state of support dimension $3r-1$ that contains every $\mathbf 1_{\tau_i}$.

## Description

(a) Extend the phase of $s$ along a linear projection $F\to A$ and telescope $\mathbf 1_F=\mathbf 1_A+\sum_j\mathbf 1_{F'_j}$ along a chain $A=F_0\subset\dots\subset F_r=F$. (b) is (a) for a point and $F=\mathrm{Odd}$. (c): CNOTs and $\langle00|$ on each block map $g_r$ to $W_r$ (weighted W law [[S0030]]); independence by evaluating at $\mathbf 1_{\tau_1}$ and using that each $F'_j$, $j\ge2$, is invariant under $+w_1$, $w_1=e_a+e_b$, $a,b\in\tau_1$.

So the face-dimension target UD [[S35651]] fails for combinations vanishing on $E$, single $E$-components, independent decompositions and decompositions within a factor $8$ of optimal, with covering dimension $\Theta(K)$. The mechanism is a big term whose junk is cancelled by its own phase-aligned restrictions, one term per dimension. The staircase of (b) is E-simple, consistent with [[S34552]](d). For $\delta_{n,3}$ itself covering dimension $O(K)$ is automatic ($\chi\ge\lceil n/2\rceil$, [[S33280]]).

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.2 (Lemma 1.3, Proposition 1.4).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/16-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
