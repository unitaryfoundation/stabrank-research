---
id: S33890
aliases: [S33890]
kind: lemma
title: junk parity - points covered only by unit terms have multiplicity of the parity of the target, and a tight decomposition of D^n_k has a term of dimension at most 2^b - 1
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33564, S33563, S33565]
proofs: [attacks/round52-first-rungs/42-junk-charge-third-layer.md]
referees: [attacks/round52-first-rungs/50-referee-42.md]
superseded_by:
tags: [lower-bound, technique, junk, parity, Dicke]
lean:
statement_sha: 542df9ee3782bc34
---

## Statement

Let $\psi=\sum_{s\in T}c_ss$ with $T$ a finite set of stabilizer states, all $c_s\ne0$, and $\psi$ taking values in $\{0,1\}$. Call $s$ a unit term if some $x\in A_s$ with $\psi(x)=1$ lies in no other support $A_{s'}$, $s'\in T$, and let $U$ be the union of the supports of the other terms. Then for every $x\notin U$, $|\{s\in T:x\in A_s\}|\equiv\psi(x)\pmod2$. If every term is a unit term and $\psi=\sum_{|x|=k}|x\rangle$ on $n$ qubits with $2^{b-1}\le k<2^b$, then some $s\in T$ has $\dim A_s\le n-\max\{r\le n:\binom rk\text{ odd}\}\le2^b-1$.

## Description

Junk charge by parity. A unit term is pinned by its singly covered target point $x_s$ ($c_ss(x_s)=1$), so $c_ss$ takes values in $\{\pm1,\pm i\}$ on its whole support; a sum of $k$ such values is $a+bi$ with $a+b\equiv k\pmod2$, so it is $0$ only for $k$ even and $1$ only for $k$ odd. Hence, as $\mathbb F_2$-valued functions, $\sum_{\text{unit}}\mathbf 1_{A_s}=\psi$ off $U$, and for a tight decomposition everywhere. Degree: $\mathbf 1_A$ has $\mathbb F_2$-degree $\operatorname{codim}A$, and $\mathbf 1_{\Lambda_k}=\sum_{k\preceq|S|}x^S$ (Möbius inversion plus Lucas), of degree $\max\{r\le n:k\preceq r\}\ge n-2^b+1$. At $k=3$ the bound is $\dim\le3$, at $k=2$ it is $\dim\le2$. Elementary parity, no valuation filtration. It strengthens "junk is never singly covered" to "junk is evenly covered by unit terms". It acts only on tight or near-tight decompositions; fractional families (the counting barriers [[S33563]], [[S33710]]) have no unit normalisation and escape it.

## Evidence

`attacks/round52-first-rungs/42-junk-charge-third-layer.md`, Section 1.1 (Lemma 1.1, Corollary 1.1).

## History

- 2026-11-22 created in round 52 by line 42.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/50-referee-42.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
