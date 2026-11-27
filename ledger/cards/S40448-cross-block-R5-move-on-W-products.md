---
id: S40448
aliases: [S40448]
kind: lemma
title: cross-block R5 move on W products - a Hermitian Pauli with one X-one in A and one X-one in B fixes T_(Q,lambda) at cost gamma(a-1, b-1)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0301, S0373, S35821]
assumes: []
concludes: []
related: [S0320, S0338, S35821, S37385]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by:
tags: [W-state, product, Pauli-projection, structure, second-layer]
lean:
statement_sha: 1136449f08d73238
---

## Statement

Let $a,b\ge1$ and let $T$ be a finite set of stabilizer states on blocks $A,B$ ($|A|=a$, $|B|=b$) with $W_a\otimes W_b\in\operatorname{span}T$. Let $Q$ be a Hermitian Pauli operator with $X$-part $v=(v_A,v_B)$ and $\lambda\in\{\pm1\}$, $T_{Q,\lambda}=\{t\in T:Qt=\lambda t\}$. If $|v_A|=1$ and $|v_B|=1$, then $|T|\ge|T_{Q,\lambda}|+\gamma(a-1,b-1)$ (where $\gamma(x,y)=0$ whenever $x\le0$ or $y\le0$). Combined with [[S35821]], every Hermitian Pauli operator $Q$ with $|X(Q)|\ge2$ satisfies
$$|T|\ \ge\ |T_{Q,\lambda}|+\min\{\gamma(a-2,b),\,\gamma(a,b-2),\,\gamma(a-1,b-1)\}.$$

## Description

Completes the single-block R5 move [[S35821]] on $W_a\otimes W_b$ to all Hermitian Paulis of $X$-weight $\ge2$, including cross-block weight-$(1,1)$ Paulis $v=e_i+e_j$ ($i\in A$, $j\in B$). Proof (for $a,b\ge2$): on $\{x_i=x_j=0\}$, $Q(W_a\otimes W_b)$ survives only at $x=0^{a+b}$ (a rank-$1$ error), which is killed at zero extra rank cost by the odd-parity projector on $A\setminus\{i\}$. Explicitly, $M=\frac12(I-Z^{A\setminus\{i\}})\langle0|_i\langle0|_j\frac12(I-\lambda Q)$ satisfies $M(Q(W_a\otimes W_b))=0$ (whenever $x_i=0$ and $|x_{A\setminus\{i\}}|$ is odd, $|(x+e_i)_A|\ge2$) and $M(W_a\otimes W_b)=\frac12W_{a-1}\otimes W_{b-1}$, while killing $T_{Q,\lambda}$ and preserving stabilizer states up to scalars. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.7 (Lemma 1.10).

## History

- 2026-11-25 created in round 62 by line 02.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
