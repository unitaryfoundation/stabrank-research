---
id: S0128
aliases: [S0128]
kind: proposition
title: atom count: a coherent family with as many atoms as pieces spans rho Q(i)^atoms and has every flat atom as a ray
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100, S0120]
related: [S0129, S0135, S0107]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: []
superseded_by: S0500
tags: [exact, rigid, structure]
statement_sha: 08714d72e4dc0b00
---

## Statement

For a family $B$ of unnormalised Clifford pieces let the *atoms* $\mathcal A(B)$ be the classes of $x\sim x'$ iff $s(x')=\zeta s(x)$ for all $s\in B$ and some $\zeta\in\mu_4$; call $B$ *coherent* if there is a $\mu_4$-valued $\rho$ with every $s\in B$ equal to $\rho$ times an atom-constant function. If $B$ is coherent and independent with $|\mathcal A(B)|=|B|=M$, then $V=\mathrm{span}B=\rho\cdot\mathbb Q(i)^{\mathcal A}$, $L_V=\rho R^{\mathcal A}$, $\Sigma(V)=\{\rho\mathbf 1_F:F$ a union of atoms that is a flat with $\rho|_F$ Clifford$\}$, every atom that is a flat (in particular every nonempty $A_s\cap A_{s'}$ that is a single atom) is a ray, $V$ is rigid iff the only such $F$ are the supports of $B$, and $a_{\max}(V)$ is the largest elementary divisor exponent of the square $0/1$ incidence matrix atoms $\times$ pieces.

## Description

The structural reason why the deep chain [[S0055]] and all its variants contain their block indicators: the pieces are independent inside the $M$-dimensional space of atom-constant functions times $\rho$, hence span it. Used in [[S0129]] to show that halving-type webs are never rigid, and in [[S0135]] for single-flat families (always coherent).

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Def 4.3, Prop 4.4.

Counterexample to the $\Sigma(V)$ and $a_{\max}$ clauses (round 28 route 04, `scripts/r28_04_chain_atoms.py`): $B=\{\mathbf 1,(-1)^{x_1}\}$ on one qubit is coherent ($\rho=1$) with atoms $\{0\},\{1\}$, $|\mathcal A|=|B|=2$; $\Sigma(V)$ has six rays ($\delta_0,\delta_1,\mathbf 1,(-1)^{x_1},i^{\pm x_1}$) while $\{\rho\mathbf 1_F\}$ gives three and omits the basis element $(-1)^{x_1}$; the atom-value matrix $\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ is not $0/1$ and has Smith exponent $2$ while $a_{\max}(V)=0$. Clauses (a) ($V$, $L_V$) and (c) (flat atoms are rays) are correct and kept in S0500.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Wrong, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`): the $\Sigma(V)$ formula drops the atom-constant $\mu_4$ twist, the matrix is $\mu_4\cup\{0\}$-valued, and the Smith exponent bounds $a_{\max}$ only (equality needs lattice-rigidity). Deprecated, superseded by S0500.
