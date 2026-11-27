---
id: S3728
aliases: [S3728]
kind: lemma
title: vertical fibres of a cylinder-confined lifted stabilizer state are parallel cosets, and dim U = k + d - h with d <= h <= 2d
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S1320, S4254]
assumes: []
concludes: []
related: [S3530, S1680, S1540]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N72.md]
superseded_by:
tags: [lossless-lifts, walsh-hadamard, vertical-fiber, round35]
lean:
statement_sha: e33c18c88aea3f98
---

## Statement

Let $\varphi\in\mu_4^{2^k}$ be a full-support stabilizer state, $\varphi_z(y)=\varphi(y)(-1)^{z\cdot y}$, and $\tilde s$ a stabilizer state on $\mathbb F_2^n\times\mathbb F_2^k$ with $\Phi_\varphi\tilde s=\sigma r$, where $\sigma\ne0$ and $r$ is a stabilizer state with support flat $A$, and suppose $\mathrm{supp}(\tilde s)\subseteq A\times\mathbb F_2^k$. Let $U=\{z:\Phi_{\varphi_z}\tilde s\ne0\}$ and $h=v_\varpi(\sigma)$. Then the fibres $F(x)=\{y:\tilde s(x,y)\ne0\}$, $x\in A$, are the cosets of one subspace $D\le\mathbb F_2^k$, the map $x\mapsto F(x)$ from $A$ to $\mathbb F_2^k/D$ is affine, and with $d=\dim D$ one has $\dim U=k+d-h$ and $d\le h\le2d$.

## Description

Successor of clause (2) of [[S3530]], which is false. That clause identified the fibre with a coset of $U^\perp$ and its dimension with $k-\dim U$. In truth $U=\mathbb F_2^k$ means $h=d$, not $d=0$: $\tilde s=r(x)(-1)^{y_1y_2}$ with $\varphi=\mathbf 1$, $k=2$ has $d=h=2$; $\tilde s=r\otimes(1,1)$ with $\varphi=(1,i)$ has $d=h=1$. Only $d=0\Rightarrow U=\mathbb F_2^k$ holds. The dimension formula is the Parseval count of the referee note on [[S2180]], whose $\dim\mathrm{supp}(\tilde s)-\dim W$ equals $d$ under the cylinder hypothesis. $h\le2d$ is the triangle inequality; compare the bound $|\sigma|\ge2^{f/2}$ in the Description of [[S1540]].

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 5.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Correct. $\pi(\mathrm{supp}\,\tilde s)=A$; Parseval $\lvert\sigma\rvert^2\lvert U\rvert\lvert A\rvert=2^k\lvert A\rvert2^d$ rederived; $\sigma=\mu_4\varpi^h$; $\dim U\le k$ and triangle inequality give $d\le h\le2d$. |
- 2026-10-31 Uses the Pauli form of active slices and the Parseval count, both sealed in S4254. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
