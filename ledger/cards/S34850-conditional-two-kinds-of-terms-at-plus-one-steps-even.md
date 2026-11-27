---
id: S34850
aliases: [S34850]
kind: proposition
title: if DP_l (S34645, even X-weight >= 4) holds at a +1 step of tau_3, every term is Schmidt rank 2 on {e_a, e_b} or Schmidt rank 4 on {e_a, e_b, e_c, e_abc}, and each used plane carries at least 3 terms
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33622, S33920, S34430, S34431, S34435, S34640, S34643]
related: [S34646, S34645, S34641, S34647, S34642, S34072]
proofs: [attacks/round52-first-rungs/65-tau3-four.md, attacks/round52-first-rungs/72-referee-65.md]
referees: []
superseded_by:
tags: [pencil, W-state, structure, conditional]
lean:
statement_sha: c86fd240056ef38d
---

## Statement

Let $\ell\ge4$ with $\tau_3(\ell)=\tau_3(\ell-1)+1$. Assume that for every Hermitian Pauli $Q=X^vZ^w$ on the $\ell$ pencil qubits $P$ with $|v|\ge4$ and $|v|$ even, for both signs, and for both $\phi\in\{|0\rangle+2|1\rangle,\ |0\rangle+(-1+i)|1\rangle\}$, one has $\chi_{\rm sub}\big(\phi\otimes\Pi^\pm_Q\mathbb C^\ell_{(1)}\big)-\ell\ge\tau_3(\ell-1)-(\ell-1)$. Then every element $s$ of every minimal family of $W_3\otimes\mathbb C^\ell_{(1)}$ either has Schmidt rank $2$ across $L|P$ and $P$-support $\{e_a,e_b\}$ for some $a\ne b$, or has Schmidt rank $4$ and $P$-support $\{e_a,e_b,e_c,e_a+e_b+e_c\}$ for some distinct $a,b,c$; and for each such triple, the number of terms with $P$-support $\{e_a,e_b,e_c,e_a+e_b+e_c\}$ is $0$ or at least $3$.

## Description

Successor of [[S34646]]. The only change is in the hypothesis: S34646 quantified over all $|v|\ge4$, odd weights included, which is strictly stronger than the open question [[S34645]] (DP$_\ell$, even $|v|$) at $\ell\ge5$, so a yes to S34645 did not formally discharge it. The proof only meets even $|v|$, because every stabilizer element of a $P$-odd term commutes with $-Z^{\mathbf 1}_P$. Wording of the last clause also made precise ("that same support").

Proof (line 65, (G3), rechecked by referee line 72). [[S34435]](b) forbids killers of excess $\ge\tau_3(\ell)-\ell$. $P$-local stabilizers are $Z$-type: weight-2 $X$-parts give drop-1 killers ([[S34431]]), and weight $\ge4$ gives $\Pi_Q$, whose image has excess $\ge\tau_3(\ell-1)-(\ell-1)$ by the hypothesis and monotonicity ([[S34430]](a), through $\Pi^+_{XX}$ on the $W_3$ register). Composites $\Pi^\varepsilon_R\Pi^\delta_Q$ with $R$ of nonzero $X$-part on the reduced $W_3$ register (rule N1 of [[S34641]]) are excluded the same way. So every direction of the $P$-support has weight $2$; the restrictions $x_k=0$ pin the support to $\{e_a,e_b\}$ or $\{e_a,e_b,e_c,e_{abc}\}$; the column $e_{abc}$ is nonzero only on the terms of that plane, and [[S34643]](b) gives at least three of them. At $\ell=4$ the hypothesis is [[S34640]] and the conclusion is [[S34641]].

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, 65.7 (G3); `attacks/round52-first-rungs/72-referee-65.md`, Section 1.5.

## History

- 2026-11-22 created in round 52 by referee line 72 (check of line 65), as successor of S34646.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
