---
id: S34105
aliases: [S34105]
kind: proposition
title: the scaled odd-Hamming barrier survives the anchored and odd-parity constraints - weight 0 on every X-weight-2 class and on every Z^S class with 1 <= |S| <= 5
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33563, S33805, S33951]
assumes: []
concludes: []
related: [S34100, S34101, S34104, S33565]
proofs: [attacks/round52-first-rungs/46-skip-states-and-TD.md]
referees: [attacks/round52-first-rungs/51-referee-46.md]
superseded_by:
tags: [Dicke, third-layer, barrier, Hamming-code]
lean:
statement_sha: 0346f0a32fb3c156
---

## Statement

Let $n=2^k-1\ge15$, $W\ge n-2$, and let $\bar T_W$ be the uniform system of total weight $W$ on the distinct coordinate relabelings $\pi(s_H)$ of the odd Hamming term $s_H$ of [[S33563]]. For every Hermitian Pauli $Q$ of $X$-weight $2$, every $S\subseteq[n]$ with $1\le|S|\le5$, and each $\lambda\in\{\pm1\}$, the total weight of the relabelings with $Q\pi(s_H)=\lambda\pi(s_H)$, and of those with $Z^S\pi(s_H)=\lambda\pi(s_H)$, is $0$.

## Description

Extends [[S33951]] to the constraints added by line 46: the anchored sharing bound of [[S34100]] and the odd-parity bound of [[S34101]](b). Proof: a Pauli with $X$-support $S$ stabilizes $\pi(s_H)$ only if $\mathbf 1_S$ lies in the relabelled even Hamming subcode, of minimum distance $4$; and $Z^S$ fixes $\pi(s_H)$ up to sign only if $\mathbf 1_S$ lies in the relabelled dual, the simplex code plus $\mathbf 1$, of minimum weight $\frac{n-1}2\ge7>5$ ([[S33805]]). Together with [[S33951]] (covering, every restriction floor up to $W$, sharing weight $\le\frac{2W}{n+1}$ at $X$-weight $\ge4$, every copy surviving every restriction of codimension $\le\frac{n-3}2$), the system at $W=\chi(D^{n-1}_3)$ satisfies every linear constraint used to attack [[S34104]], in the same smooth scenarios as S33951. So [[S34104]] and its window form cannot be proved from covering, slice and sharing constraints even after [[S34100]]; a junk-cancellation argument is needed.

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Section 1.4 (barrier status).

## History

- 2026-11-22 created in round 52 by line 46.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/51-referee-46.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
