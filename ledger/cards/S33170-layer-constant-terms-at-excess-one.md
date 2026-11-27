---
id: S33170
aliases: [S33170]
kind: lemma
title: two-row peel, sharp form - at even b a term of a decomposition of phi tensor W_b with two unequal nonzero layer columns forces at least ceil(b/2) + 2 terms; excess-one decompositions are layer-constant
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0031, S0373, S33120, S33129, S33171]
related: [S0030, S32892, S33126]
proofs: [attacks/round52-first-rungs/20-referee-13.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, magic-qubit, structure]
lean:
statement_sha: 696790c42361085d
---

## Statement

Let $\phi$ be a qubit state that is not a stabilizer state, $b\ge2$ even, and $T$ a finite family of stabilizer states on qubits $\{0\}\cup[b]$ with $\phi\otimes W_b\in\operatorname{span}T$. For $s\in T$ and $y\in\mathbb F_2^b$ let $s(\cdot,y)=(\mathbb 1\otimes\langle y|)s\in\mathbb C^2$, and let $f_1,\dots,f_b$ be the weight-one strings. If some $s\in T$ and some $k\ne n$ satisfy $s(\cdot,f_k)\ne0$, $s(\cdot,f_n)\ne0$ and $s(\cdot,f_k)\ne s(\cdot,f_n)$, then $|T|\ge\frac b2+2$. In particular, if $|T|=\frac b2+1$ then every $s\in T$ has a single vector $\tau_s\in\mathbb C^2$ with $s(\cdot,f_j)=\tau_s$ for every $j$ with $s(\cdot,f_j)\ne0$.

## Description

Referee line 20 of round 52, sharpening [[S33129]] (line 13, Proposition 8), whose hypothesis is "not equal up to sign". Kill $s$ by $\Pi_{\epsilon\sigma_q}$ with $q\in L_s$ of $X$-part $(a_0,f_k+f_n)$ and restrict $y_n=0$. Column $n$ merges into column $k$ as $\frac12(\mathbb 1+\epsilon\theta Q_0)\phi$, and the column relation of $s$ gives $\epsilon\theta Q_0\,s(\cdot,f_n)=-s(\cdot,f_k)$. The merged column is non-stabilizer, so the step is good (lands in the class of [[S33120]] on $b-1$ coordinates), iff $\theta=\pm i$, or $Q_0=\mathbb 1$ and $\epsilon\theta=1$.
- Columns $\pm i$-proportional or orthogonal: an odd $\theta$ exists ([[S33129]]).
- Columns opposite ($c_k=-c_n$): a $q$ with $Q_0=\mathbb 1$ exists and then $\epsilon\theta=1$, so the merged column is $\phi$ itself.
- Equal columns: no such step is good.

Example ($b=2$): $|0\rangle\otimes(|10\rangle-|01\rangle)$ is killed by $\Pi_{+X_1X_2}$, which fixes $\phi\otimes W_2$, so it cannot occur in a two-term decomposition. The block decomposition of [[S32892]] is layer-constant. A slope bound by this route still needs good steps at a positive fraction of the even stages of some peel; that is not proved.

## Evidence

`attacks/round52-first-rungs/20-referee-13.md`, Section 1.6 (complete criterion, items 1 to 4) and Section 1.8; the cases with odd $\theta$ are in `attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.7, proof of (c).

## History

- 2026-11-21 created in round 52 by referee line 20 (check of line 13).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
