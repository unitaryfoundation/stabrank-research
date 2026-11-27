---
id: S1903
aliases: [S1903]
kind: theorem
title: log law on tensor products of bounded-multiplicity factors - exponent c(mu0) log2 mu_B at dimension M^(3 mu0), uniform in the number of factors, no n
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S1722, S1723, S1920, S1901, S1902]
related: [S1726, S0828, S0743, S1904, S0991]
proofs: [attacks/round30-structure/15-multiplicity-form.md]
referees: [attacks/round30-structure/21-referee-15.md, attacks/round36-referee/referee-N51.md]
superseded_by:
tags: [relaxed, enlargement, multiplicity, tensor, log-law, round30]
statement_sha: c4708ba9a0bae2ce
---

## Statement

Let $V=V_1\otimes\cdots\otimes V_j$ be stabilizer-spanned on disjoint blocks of qubits, $B_i$ a stabilizer basis of $V_i$ of multiplicity $\mu_i\le\mu_0$ ($\mu_0\ge2$), $M=\dim V$ and $\mu_B=\prod_i\mu_i$. Put $c(2)=2$ and $c(\mu_0)=2\mu_0/\log_2\mu_0$ for $\mu_0\ge3$. Then there is a stabilizer-spanned $V'\supseteq V$ with $\dim V'\le M^{3\mu_0}$ and $\varpi^{e}L_V\subseteq L_S(V')$ for some $e\le c(\mu_0)\log_2\mu_B$; if every $\mu_i\le2$ one can take $V'=V$. Moreover $L_V\subseteq L_S(V'_0)$ for a stabilizer-spanned $V'_0$ with $\dim V'_0\le(nM)^{3\mu_0\max(1,\log_2\mu_B)}$, $n$ the number of qubits.

## Description

Factor by factor: $\mu_i=1$ gives $L_{V_i}=L_{B_i}$; $\mu_i=2$ gives exponent $2$ at $V_i$ itself ([[S1920]]); $\mu_i\ge3$ gives exponent $2\mu_i$ at $n$-free dimension $(5(M_i+1))^{\mu_i}\le M_i^{2.73\mu_i}$ ([[S1902]]); then [[S1901]]. Since $e(\mu)/\log_2\mu\le c(\mu_0)$ for $2\le\mu\le\mu_0$ and $\sum\log_2\mu_i=\log_2\mu_B$, the exponent is logarithmic in the product multiplicity however many factors there are. Since $\mu_B\le M$, the log law [[S0828]] holds on this class with $C=3\mu_0$, $C_0=c(\mu_0)$, and the dimension has no factor $n$. The exponent-$0$ clause uses [[S1723]] on each factor with $\mu_i\ge2$; there are at most $\log_2\mu_B$ of them, so the exponent-$0$ dimension exponent is $O(\log\mu_B)$, not $O(\mu_B)$: the $\mu$ in the exponent of [[S1722]] is an artefact on products. With exponent $0$ per factor instead of [[S1902]] the dimension would be $\prod_in_i^{O(1)}$, superpolynomial for $\sqrt n$ blocks of $\sqrt n$ qubits: the factor $n$ forced at exponent $\le1$ ([[S0824]]) is why per-factor laws must be $n$-free to compose. Caveat: the bound is in terms of the product basis multiplicity $\mu_B$; [[S1726]] uses the least multiplicity $\mu(V)$, which can only be smaller, so this proves S1726 on products only where $\mu(V)\ge\mu_B^{\Omega(1)}$ (true for the towers, [[S1904]]).

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Theorem 2.3, Corollary 2.4.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 refereed Correct by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 3): per-factor cases ($\mu_i=1$ private points, $\mu_i=2$ [[S1900]], $\mu_i\ge3$ [[S1902]]) and [[S1901]]; $\max_{2\le\mu\le\mu_0}e(\mu)/\log_2\mu=c(\mu_0)$ ($2\mu/\log_2\mu$ increasing for $\mu\ge3$, value $3.79$ at $3$); $5(M_i+1)\le M_i^{\log_320}$ for $M_i\ge\mu_i\ge3$; $\mu_B\le M$. Exponent-$0$ clause: [[S1722]] per block bounded with the total $n\ge2$ ($(7nM_i)^{\mu_i}\le(nM_i)^{3\mu_i}$; S1723(a) with $n_i$ would need $n_i\ge2$), at most $\log_2\mu_B$ factors with $\mu_i\ge2$, $(n^{j'}M)^{3\mu_0}\le(nM)^{3\mu_0\max(1,j')}$. Status set to refereed.
- 2026-10-12 coordinator (ledger review): S1900 (route 15's multiplicity-2 lemma) dropped before the merge as a duplicate. Its statement $\varpi^2L_V\subseteq L_B$ for a basis $B$ of multiplicity $\le2$ is [[S1920]] applied to the coordinates in $B$ of each integral vector of $V$ (the referee route 21 noted S1900 is S1920's whole-basis case); `uses` and links re-pointed to S1920.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N51.md`): Minor. Exponent, dimension and $V'=V$ clauses check. Corollary 2.4 assumes $n\ge2$, which the card drops, and applies S1723(a) to factors with $n_i=1$; repaired in two lines (note below). |
- 2026-10-31 Per attacks/round36-referee/referee-N51.md, S0710 is never invoked, for the same reason as in S1902; S1722 stays.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
