---
id: S34880
aliases: [S34880]
kind: proposition
title: block-sieve schemes - with every cleaner active on at most K blocks, the cleaners number at least (1/K) sum over B of chi(1_{E_|B|}); the one-block scheme has K = 1 and |T| <= chi(D^n_3) + 4, so sharing says nothing about c*_3
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0309, S34132, S34763]
assumes: []
concludes: []
related: [S34761, S34762, S0351]
proofs: [attacks/round52-first-rungs/73-referee-69.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, cleaning, restricted-class, correction]
lean:
statement_sha: 8db2ee168ada77fa
---

## Statement

For $s\ge1$ let $E_s=\{x\in\mathbb F_2^s:|x|\equiv3\ (\mathrm{mod}\ 4),\ |x|\ge7\}$. Let $\mathcal B$ be a family of subsets of $[n]$, each of size $\ge3$, with pairwise intersections of size $\le2$. Let $H\supseteq\bigcup_{B\in\mathcal B}\binom B3$ be a 3-graph, and let
$$\sum_{Q\in H}|\mathbf 1_Q\rangle=\sum_{B\in\mathcal B}\big(\tfrac12\mathbf 1_{O_B}+\tfrac i2S^{\otimes n}\mathbf 1_{O_B}\big)+\sum_{c\in C}c,$$
with $C$ a finite set of nonzero stabilizer states (with coefficients) and $O_B$ the odd-weight vectors supported in $B$. For $c\in C$ let $K(c)=\#\{B\in\mathcal B:R_Bc\ne0\}$, where $R_B=\bigotimes_{i\notin B}\langle0|_i$.

(i) If $K(c)\le K$ for every $c\in C$, for an integer $K\ge1$, then $|C|\ge\frac1K\sum_{B\in\mathcal B}\chi(\mathbf 1_{E_{|B|}})\ge\frac1K\sum_{B\in\mathcal B}\big(\chi(D^{|B|}_3)-2\big)$.

(ii) For every $n\ge3$ there is such a decomposition of $\sum_{|x|=3}|x\rangle$ with $\mathcal B=\{[n]\}$, $K(c)=1$ for every $c\in C$, and $|\mathcal B|\cdot2+|C|=2+\chi(\mathbf 1_{E_n})\le\chi(D^n_3)+4$.

## Description

Correct form of the reading attached to [[S34763]](b) by line 69. Line 69 claimed that a sub-cubic block-sieve scheme, or a counterexample to [[S0351]] in block-sieve form, needs cleaners active in unboundedly many block subcubes. That claim is false.

(i) is [[S34763]](b) summed. Count the pairs $(c,B)$ with $R_Bc\ne0$. For each $B$ there are at least $\chi(\mathbf 1_{E_{|B|}})$ of them, since the nonzero $R_Bc$ decompose a copy of $-\mathbf 1_{E_{|B|}}$. For each $c$ there are at most $K$. The second inequality is [[S34132]] on $|B|$ qubits. Meaning: a scheme beats separate cleaning of its blocks by at most the factor $K$. The hexad tile [[S34761]] attains (i) with $K=3$: $|C|=2=\frac13\cdot6\cdot\chi(\mathbf 1_{E_7})$.

(ii) The global sieve pair $\mathrm{sv}_{[n]}=\mathbf 1_{\{|x|\equiv3\,(4)\}}=\delta_{n,3}+\mathbf 1_{E_n}$ ([[S34132]]) plus an optimal decomposition of $-\mathbf 1_{E_n}$. Here $R_{[n]}$ is the identity, so $K\equiv1$. So $K=1$ block-sieve schemes exist with $|T|=\chi(D^n_3)+O(1)$. They are sub-cubic iff $c^*_3=0$ ([[S0309]]). A bound on sharing therefore cannot separate counterexamples to [[S0351]] from anything else, and (i) is a statement comparing a scheme with its own blocks, not about $c^*_3$.

## Evidence

`attacks/round52-first-rungs/73-referee-69.md`, Section 4.4.

## History

- 2026-11-22 created in round 52 by referee line 73 (review of line 69).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
