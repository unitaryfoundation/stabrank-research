---
id: S34252
aliases: [S34252]
kind: theorem
title: three-term cancellation - a nonzero combination of three stabilizer states vanishes on at most 3/4 of a common flat, and exact three-term relations are of Pauli-pair type
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0122, S34250, S34251]
assumes: []
concludes: []
related: [S2385, S34253, S34255]
proofs: [attacks/round52-first-rungs/52-cancellation-rigidity.md]
referees: [attacks/round52-first-rungs/60-referee-52.md]
superseded_by:
tags: [structure, junk, rigidity, rank-2]
lean:
statement_sha: 221303a24b81d0e8
---

## Statement

Let $s_1,s_2,s_3$ be stabilizer states, $B$ a flat contained in $A_{s_1}\cap A_{s_2}\cap A_{s_3}$ on which the $s_j$ are pairwise non-proportional, $c_j\ne0$, and $f=\sum_jc_js_j$. (a) If $f$ is not identically $0$ on $B$, it vanishes on at most $\frac34|B|$ points of $B$, and $\frac34$ is attained. (b) If $f\equiv0$ on $B$, there are a nonconstant affine function $g$ on $B$ and a stabilizer state $\phi$ on $B$ with $s_j|_B\in\operatorname{span}(\phi\mathbf 1_{\{g=0\}},\phi\mathbf 1_{\{g=1\}})$ for all $j$; every ratio $s_j/s_{j'}$ is then constant on the two halves, and if $B=A_{s_j}\cap A_{s_{j'}}$ the two states share stabilizers whose $X$-parts form a hyperplane of $V_B$.

## Description

Proof: after dividing by $s_1$, $f$ is $c_1+c_2\psi_2+c_3\psi_3$ with $\mu_4$-valued phase functions $\psi_j$; the value pairs where it vanishes form a set $Z\subseteq\mu_4^2$ with $|Z|\le2$ (two circles), and if $|Z|=2$ one coordinate jumps by $\pm i$, so the two zero fibres sit in the two halves of one affine function. Density $>\frac34$ forces, via the two-term spectrum [[S34251]] on a half, both ratios constant on one half, hence (a quadric constant on a hyperplane is affine on the other half) on both, and then $f\equiv0$. Attained on $\mathbb F_2^3$ by $\psi_2=(-1)^{y_1+y_2y_3}$, $\psi_3=i^{y_1}$, $(c_1,c_2,c_3)=(-\frac{1+i}2,-\frac{1-i}2,1)$, zero set $\{y_2y_3=0\}$.

So three terms are no more flexible than two ($\theta^*_2=\theta^*_3=\frac34$), and exact three-term relations on a common flat live in a Pauli-pair span, the $6$-ray case of [[S0122]], with invariance codimension $1$ for every pair. Compare [[S2385]] (proved, unrefereed), whose general bound gives only $\frac{20}{21}$ at $k=3$.

## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Section 1.3 (Theorem 1.5).

## History

- 2026-11-22 created in round 52 by line 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/60-referee-52.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
