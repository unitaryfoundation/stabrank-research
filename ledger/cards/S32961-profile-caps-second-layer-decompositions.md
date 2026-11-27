---
id: S32961
aliases: [S32961]
kind: lemma
title: profile caps for decompositions of delta_{n,2} - constant coordinates, a fixed X-type Pauli symmetry, C-local X-symmetries for a fixed 3-set, edge covering
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0030, S0311, S0326, S0363, S4100, S32861, S32862]
related: [S32863, S0367, S32872]
proofs: [attacks/round52-first-rungs/03-d2-slope.md, attacks/round52-first-rungs/07-referee-03.md]
referees: []
superseded_by:
tags: [Dicke, second-layer, structure, averaging]
lean:
statement_sha: 7c15e439951929f7
---

## Statement

Let $n\ge6$ and let $T$ be a set of $r$ stabilizer states with $\sum_{|x|=2}|x\rangle\in\operatorname{span}T$. For $s\in T$ let $A_s$ be its support.
1. For every coordinate $i$: at most $r-\lceil\frac{n-1}2\rceil$ elements $s$ have $x_i=0$ on all of $A_s$, and at most $r-\lceil\frac{n-2}2\rceil$ have $x_i=1$ on all of $A_s$.
2. For every Hermitian Pauli $P$ with nonzero $X$-part and every sign $\epsilon$, at most $r-\lceil\frac{n-4}2\rceil$ elements satisfy $Ps=\epsilon s$.
3. For every $3$-set $C\subseteq[n]$, with $\Pi_C=\frac14(1-Z^C)(1-Z^{[n]\setminus C})$, at most $24\big(r-\lceil\frac{n-3}2\rceil\big)$ elements $s$ have $\Pi_Cs\ne0$ and $P\Pi_Cs=\pm\Pi_Cs$ for some Pauli $P$ supported on $C$ with nonzero $X$-part.
4. $\sum_{s\in T}\big(1+d_s+\binom{d_s}2\big)\ge\binom n2$, where $d_s=\dim A_s$.

## Description

Items (D1), (D3), (D4) of Theorem D of the route file, plus the per-$C$ bullet of its "Reading", stated with exactly the quantifiers that are proved. Proof: [[S32861]] with point masses. (1) uses the restrictions of [[S32862]](a), with ranks from [[S0030]] and [[S0311]]. (2) uses [[S32862]](c); the sign is chosen so that $\frac12(1-\epsilon P)$ kills $s$. (3) A Pauli on $C$ fixing a nonzero vector with $Z^C$-eigenvalue $-1$ commutes with $Z^C$, so its $X$-part $u$ has even weight; there are $12$ classes modulo $Z^C$. For each class representative $P$ and sign there is one map $\frac12(1\pm P)\Pi_C$, $24$ maps in all. Each maps $\delta_{n,2}$ to $\frac12(1\pm P)\psi_{C,\bar C}$. Restricting the two coordinates of $\operatorname{supp}u$ to $0$ leaves $\frac12\psi_{1,n-3}$, of rank $\lceil\frac{n-3}2\rceil$, as in [[S0363]] at $a=3$. (4) every edge lies in some $A_s$, and $|A_s\cap\Lambda_2|\le1+d_s+\binom{d_s}2$ ([[S4100]]).

Warning: these caps are per fixed coordinate, per fixed Pauli, and per fixed $3$-set. They do not imply that most terms lack local $X$-symmetries. With $\Theta(n^2)$ distinct $2$-local $X$-type Paulis, every term may carry one without violating item 2. The route file's sentence "almost no local $X$-symmetries" is not proved.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.4 (Theorem D); referee check `attacks/round52-first-rungs/07-referee-03.md`, Section 1.7.

## History

- 2026-11-21 created in round 52 by referee line 07 from Theorem D of line 03 (prover: line 03; item 3 re-proved by line 07 without the REPORT).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
