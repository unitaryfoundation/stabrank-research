---
id: S34735
aliases: [S34735]
kind: lemma
title: weight-3-free flats are sum-free labelings - an affine flat meeting the odd vectors avoids weight 3 iff its coordinate labels Le_i + b have sum-free nonzero values, with at most two zero labels and then injective labels
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: []
assumes: []
concludes: []
related: [S34734, S34738, S34671, S34557]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, flats, additive-combinatorics]
lean:
statement_sha: 1445969ab73dba45
---

## Statement

Let $L:\mathbb F_2^n\to\mathbb F_2^c$ be linear, $b\in\mathbb F_2^c$, $F=\{x\in\mathbb F_2^n:Lx=b\}$, and $\ell(i)=Le_i+b$ for $i\in[n]$. For every $x$ of odd weight, $x\in F$ iff $\sum_{i\in x}\ell(i)=0$. Moreover, $F$ contains no vector of weight $3$ iff both of the following hold:
(1) the set $V=\ell([n])\setminus\{0\}$ contains no three distinct elements with sum $0$;
(2) either $\ell(i)\ne0$ for all $i$, or $|\ell^{-1}(0)|\le2$ and $\ell$ is injective on $[n]\setminus\ell^{-1}(0)$.

## Description

For odd $|x|$, $Lx+b=\sum_{i\in x}(Le_i+b)$. A 3-set has label sum $0$ in exactly three ways: three distinct labels in $V$ summing to $0$; two equal nonzero labels plus a zero label; or three zero labels. (Three distinct labels including $0$ cannot sum to $0$.) Conditions (1) and (2) exclude exactly these. In case (2) with a zero label, $2^c\ge n-1$.

Examples. The five-block flat of [[S34671]] has labels $e_j+\mathbf 1\in\mathbb F_2^5$, all of weight 4. The first-four-ones cells of [[S34734]] have labels $b$ and $b+e_i$ with $|b|=4$.

Use. The star problem $P(n)$ of [[S34734]] / [[S34738]] becomes an additive-combinatorics question: find the least number of labelings $\ell_j:[n]\to\mathbb F_2^{c_j}$ of this type such that every $x$ with $|x|\equiv3\ (4)$, $|x|\ge7$, has zero label sum under exactly one $\ell_j$.

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.5, Lemma 1.6.

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
