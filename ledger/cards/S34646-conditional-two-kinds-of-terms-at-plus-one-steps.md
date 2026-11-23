---
id: S34646
aliases: [S34646]
kind: proposition
title: if DP_l holds at a +1 step of tau_3, every term is Schmidt rank 2 on {e_a, e_b} or Schmidt rank 4 on {e_a, e_b, e_c, e_abc}, and each used plane carries at least 3 terms
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33920, S34430, S34431, S34435, S34643]
related: [S34641, S34645, S34647, S34642, S34640, S34072]
proofs: [attacks/round52-first-rungs/65-tau3-four.md]
referees: []
superseded_by: S34850
tags: [pencil, W-state, structure, conditional]
lean:
statement_sha: 68686a46ad8d0f8b
---

## Statement

Let $\ell\ge4$ with $\tau_3(\ell)=\tau_3(\ell-1)+1$, and assume that for every Hermitian Pauli $Q=X^vZ^w$ on $P$ with $|v|\ge4$ and $\phi\in\{|0\rangle+2|1\rangle,|0\rangle+(-1+i)|1\rangle\}$ one has $\chi_{\rm sub}(\phi\otimes\Pi^\pm_Q\mathbb C^\ell_{(1)})-\ell\ge\tau_3(\ell-1)-(\ell-1)$. Then every element $s$ of every minimal family of $W_3\otimes\mathbb C^\ell_{(1)}$ either has Schmidt rank $2$ across $L|P$ with $P$-support $\{e_a,e_b\}$, or Schmidt rank $4$ with $P$-support $\{e_a,e_b,e_c,e_a+e_b+e_c\}$; and if some term has the latter support, at least three terms do.

## Description

The hypothesis is the open [[S34645]] (proved at $\ell=4$ in [[S34640]], where this is [[S34641]]). Proof: the hypothesis and [[S34435]](b) forbid killers $\Pi_Q$ and $\Pi_R\Pi_Q$ ($R$ on $L$ of nonzero $X$-part, sign chosen so $\Pi_RW_3$ is magic); with the drop-1 maps of [[S34431]] this leaves only weight-2 vectors in the direction space of every support, i.e. lines $\{y,y+e_a+e_b\}$ and planes with directions $e_a+e_b,e_b+e_c,e_a+e_c$; the restrictions $x_k=0$ pin $y$. The weight-3 point $e_{abc}$ is covered only by the plane terms on it, and [[S34643]] then forces at least three. What is missing for the $+2$ step at $\ell\ge5$ is a collinearity statement: three terms on one plane dependent mod the pencil (then [[S34072]] applies); at $\ell=4$ this came for free from [[S34643]](b) at the fourth weight-one string.

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, 65.7 (G3).

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34850 (referee).
