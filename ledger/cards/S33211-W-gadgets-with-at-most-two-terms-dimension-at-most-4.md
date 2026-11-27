---
id: S33211
aliases: [S33211]
kind: lemma
title: W-gadgets with at most two terms have dimension at most 4; one-term gadgets have a <= 3 and dimension at most 2
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S33001, S33003]
assumes: []
concludes: []
related: [S33000, S33004]
proofs: [attacks/round52-first-rungs/22-referee-09.md]
referees: []
superseded_by:
tags: [W-state, structure, gadget]
lean:
statement_sha: c647c7a8333d022a
---

## Statement

Let $a\ge2$, let $P\subseteq\mathbb F_2^a\setminus E_a$ with $|P|=a-2$, let $\lambda_p\ne0$ for $p\in P$, and let $t$ be a stabilizer state on $a$ qubits with $\mathbf 1_{E_a}+\sum_{p\in P}\lambda_p\delta_p\in\operatorname{span}\{t\}$. Then $a\le3$ and $\dim\operatorname{supp}t\le2$. Consequently every $(a,b,D)$-gadget of [[S33001]] with $\frac{a-b}2\le2$ terms has $D\le4$, and every $(a,b,5)$-gadget has at least three terms.

## Description

Completes the corollary of line 09 that a gadget beating the $5$-gadget of [[S33000]] needs at least three terms. [[S33003]] (Lemma C of line 09) treats two terms only, and the one-term case was not stated. Proof: the target is $ct$ with $c\ne0$. Its support $N$ is then the support of $t$, an affine flat containing the affinely independent set $E_a$, so $\dim N\ge a-1$. Since $P\cap E_a=\emptyset$ and all $\lambda_p\ne0$, $|N|=2a-2$. So $2^{a-1}\le2a-2$, which holds only for $a\in\{2,3\}$. Then $|N|\in\{2,4\}$ and $\dim N\in\{1,2\}$. Both cases occur: $W_2$ is a line, and $\mathbf 1_{E_3}+\delta_{111}=\mathbf 1_{O_3}$ is a $(3,1,2)$-gadget. The consequence combines this with [[S33003]].

## Evidence

`attacks/round52-first-rungs/22-referee-09.md`, Section 4 (referee of line 09).

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 22.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
