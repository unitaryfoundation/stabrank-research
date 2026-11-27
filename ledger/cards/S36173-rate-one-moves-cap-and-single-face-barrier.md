---
id: S36173
aliases: [S36173]
kind: proposition
title: where the R5-move method stops - moves of rate at most one cap any induction at a + b, and no single vanishing face forces a group move of rate above one
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S35970, S36240]
assumes: []
concludes: []
related: [S36170, S36171, S35823, S35824, S1125]
proofs: [attacks/round54-second-layer/12-past-three-quarters.md]
referees: [attacks/round54-second-layer/14-referee-12.md, attacks/round54-second-layer/15-referee-12b.md]
superseded_by:
tags: [barrier, second-layer, W-state, alignment, technique]
lean:
statement_sha: 9fbc736ddf8627f5
---

## Statement

(a) Let $E\ge0$ and let $L:\mathbb Z_{\ge1}^2\to\mathbb R\cup\{-\infty\}$ satisfy $L(a,b)\le\lceil\max(a,b)/2\rceil$ whenever $\min(a,b)\le E$, and otherwise $L(a,b)\le\max_\mu\big(r_\mu+L(a_\mu,b_\mu)\big)$, the maximum over a (possibly empty) set of moves $\mu$, each of which lowers one of $a,b$ by an integer $p_\mu\ge\max(r_\mu,1)$ to give $(a_\mu,b_\mu)\in\mathbb Z_{\ge1}^2$. Then $L(a,b)\le a+b+1$ for all $a,b$.

(b) Let $D\ge3$, write points of $\mathbb F_2^{2D}$ as $(x,y)$, and let $t=\mathbf 1_{y=0}$, $u_1=\mathbf 1_{x_1=0}$, $u_2=\mathbf 1_{x_1=1}(-1)^{x\cdot y}$, so that $t-u_1-u_2$ vanishes on the support of $t$, of dimension $D$. Let $H$ be an abelian group of Hermitian Pauli operators on $2D$ qubits with $-I\notin H$, $\varepsilon:H\to\{\pm1\}$ a homomorphism, and $P$ a set of coordinates such that every $Q\in H\setminus\{I\}$ has $X$-part with at least two ones in $P$. Then at most $|P|$ of the states $t,u_1,u_2$ are eigenvectors of some $Q\in H$ with eigenvalue $-\varepsilon(Q)$.

## Description

Barrier for the method of [[S35823]] and [[S36171]] (round 54). (a) Moves that kill $r$ terms while removing $p\ge r$ coordinates (rate $\le1$; one R5 pair on two coordinates is rate $1$), combined with the W law as base, prove no lower bound above $a+b+1$ for $\gamma(a,b)$, whatever potential is used: along any chain of moves the gains are at most the coordinates removed, and the base adds $\lceil\max(a_0,b_0)/2\rceil\le a_0+b_0+1$. So [[S36171]] (slope $1$ for $\chi(D^n_2)$, $2$ for $\gamma(m,m)$) is the limit of rate-one moves; more needs group moves ([[S36172]]) with more dying terms than $|P|$. (b) shows that such moves cannot be certified from one vanishing face, however large: in the lifted triple of [[S35970]] ($K=3$, exact cancellation on all of $A_t$) every group move has rate $\le1$. Proof of (b): if $\mathrm{rank}\,H\ge2$ then $|P|\ge3$ ([[S36172]]); if $H=\{I,Q\}$ the dying states are eigenvectors of $Q$ with one eigenvalue, and the computation of [[S35970]] ($Q=\pm X^{(a,0)}Z^{(0,b)}$ when $t$ is an eigenvector; $u_1$ needs $a_1=0,b=0$; $u_2$ needs $a_1=0,b=a$) shows all three force $X(Q)=0$. The plain padding $|+\rangle^{\otimes D}=\mathbf 1_{x_1=0}+\mathbf 1_{x_1=1}$ has a rate-$\frac32$ move, so the lifted triple is needed. Consequence: an argument past slope $1$ must use several faces, the target or optimality (dependent alignment; round-54 line 12, Section 2, question Q12).

## Evidence

`attacks/round54-second-layer/12-past-three-quarters.md`, Sections 1.5-1.6 and 2.

## History

- 2026-11-22 created in round 54 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/14-referee-12.md, attacks/round54-second-layer/15-referee-12b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
