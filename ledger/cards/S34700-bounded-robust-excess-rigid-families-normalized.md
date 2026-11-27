---
id: S34700
aliases: [S34700]
kind: proposition
title: if D(b) = D(b-2), optimal 2-robust families of W_b are rigid - restatement of S34466 with the unimodular normalization in the overlap clause
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33002, S33530, S34460, S34461]
related: [S34466, S34468, S33065, S33532]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md, attacks/round52-first-rungs/67-referee-59.md]
referees: []
superseded_by:
tags: [W-state, robust-rank, structure, stability]
lean:
statement_sha: 86d2026c4b83fff5
---

## Statement

Let $b\ge3$ with $D(b)=D(b-2)$, where $D(b)=\chi^{(2)}(W_b)-\lceil b/2\rceil$, and let $M$ be a $2$-admissible family for $W_b$ of size $\chi^{(2)}(W_b)$ with all members supported on odd strings. Write each member as $t=\omega_t\mathbf 1_{A_t}i^{q_t}$ with $|\omega_t|=1$, $A_t$ an affine flat of dimension $d_t$, $q_t$ a $\mathbb Z_4$-valued quadratic function, and $L_t$ its Lagrangian. Then:
- (a) every Pauli projector with nonzero $X$-part, and every two-coordinate fold of [[S33002]], kills at most one member of $M$; in particular at most one member is supported in any $\{x:x_i\ne x_{i'}\}$;
- (b) for members $t\ne t'$ with $\langle t,t'\rangle\ne0$, $L_t\cap L_{t'}$ consists of $Z$-type elements and $|\langle t,t'\rangle|=|A_t\cap A_{t'}|^{1/2}$; hence $|\langle t,t'\rangle|\le2^{-\max(d_t,d_{t'})/2}\|t\|\|t'\|$;
- (c) every circuit $C\subseteq M$ contains a member $t$ with $d_t\le2\log_2(|C|-1)$ and at least $2^{d_t/2}$ members $t'\in C\setminus t$ with $\langle t,t'\rangle\ne0$.

If $D$ is bounded, the hypothesis $D(b)=D(b-2)$ holds for all large $b$ of each parity.

## Description

Same content as [[S34466]] (line 59, Proposition 13), with the scaling of the members fixed as in [[S33530]]; without it the equality in (b) is not scale invariant and fails. Proof: (a) is the robust peel of [[S34460]] at zero gain, and the folds are Pauli projectors followed by restrictions (line 09, Lemma F (1)). (b) follows because non-orthogonal states have equal signs on $L_t\cap L_{t'}$, (a) removes elements with $X$-part, and then $|\langle t,t'\rangle|^2=|A_t|\,|A_{t'}|\,|L_t\cap L_{t'}|/2^b=|A_t\cap A_{t'}|$. (c) pairs the circuit relation with the member of largest normalized coefficient.

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Section 1.7; referee check in `attacks/round52-first-rungs/67-referee-59.md`, Section 5.1.

## History

- 2026-11-22 created in round 52 by referee line 67 as the fix of S34466 (normalization missing from Statement (b)); S34466 to be marked `superseded_by: S34700`.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
