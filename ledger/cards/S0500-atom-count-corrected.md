---
id: S0500
aliases: [S0500]
kind: proposition
title: "atom count (corrected): a coherent family with as many atoms as pieces spans rho Q(i)^atoms; rays are twisted flat unions of atoms; L_V/L_B is the cokernel of the atom-value matrix"
status: refereed
priority: normal
date: 2026-10-07
round: attacks/round28-amax
uses: [S0001, S0100, S0101, S0120]
assumes: []
concludes: []
related: [S0128, S0129, S0501, S0420, S0544]
proofs: [attacks/round28-amax/04-referee-r25-02.md#s0128]
referees: [attacks/round29-depth/17-referee-r28-01.md, attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [exact, rigid, structure]
lean:
statement_sha: dfbbb626673d9876
---

## Statement

For a family $B$ of unnormalised Clifford pieces let the *atoms* $\mathcal A(B)$ be the classes of $x\sim x'$ iff $s(x')=\zeta s(x)$ for all $s\in B$ and some $\zeta\in\mu_4$; call $B$ *coherent* if there is a $\mu_4$-valued $\rho$ on $\bigcup_sA_s$ with every $s\in B$ equal to $\rho$ times an atom-constant function. Let $B$ be coherent and independent with $|\mathcal A(B)|=|B|=M$, $V=\mathrm{span}B$, and $N\in(\mu_4\cup\{0\})^{\mathcal A\times B}$ the atom-value matrix $N_{a,s}=(\bar\rho s)|_a$. Then: (a) $V=\rho\cdot\mathbb Q(i)^{\mathcal A}$ and $L_V=\rho R^{\mathcal A}$; (b) $\Sigma(V)=\{\rho\phi\mathbf 1_F:\ F$ a union of atoms that is a flat, $\phi$ a $\mu_4$-valued atom-constant function on $F$ such that $\rho\phi|_F$ is a Clifford phase$\}$ (one representative per ray); (c) every atom that is a flat, in particular every nonempty $A_s\cap A_{s'}$ that is a single atom, is the support of a ray $\rho\mathbf 1_a\in\Sigma(V)$; (d) $L_V/L_B\cong R^{\mathcal A}/NR^{B}$, so $a_{\max}(V)\le$ the largest elementary-divisor exponent of $N$ over $R$, with equality if $B$ is lattice-rigid ([[S0120]], in particular if $V$ is rigid).

## Description

Corrects [[S0128]], whose description of $\Sigma(V)$ omitted the atom-constant twist $\phi$ (it even excluded basis elements: for $B=\{\mathbf 1_A,(-1)^q\mathbf 1_A\}$ it returned only $\mathbf 1_A$), called $N$ a $0/1$ matrix (its entries are in $\mu_4\cup\{0\}$), and equated $a_{\max}(V)$ with the Smith exponent of $N$ without the lattice-rigidity hypothesis ($B=\{\mathbf 1,(-1)^{x_1}\}$ on one qubit: Smith exponent $2$, $a_{\max}=0$). Proof: (a) $B$ is independent inside the $M$-dimensional space $\rho\,\mathbb Q(i)^{\mathcal A}$ and $\rho$ is unimodular; (b) a stabilizer state in $V$ is $\rho f$ with $f$ atom-constant, flat support $F$ and values in $c\mu_4$ on $F$, i.e. $c\rho\phi\mathbf 1_F$, and it is Clifford iff $\rho\phi|_F$ is; (c) on an atom $a\subseteq A_s$, $\rho|_a\propto\tau_s|_a$, the restriction of a Clifford phase to a sub-flat; (d) $L_B=\rho NR^B$ inside $L_V=\rho R^{\mathcal A}$, and $a_{\max}(V)$ is the exponent of the quotient $L_V/L_S(V)$ of $L_V/L_B$. Clauses (a) and (c) are what [[S0129]]/[[S0501]] and [[S0544]] use.

## Evidence

`attacks/round28-amax/04-referee-r25-02.md` (section S0128); `scripts/r28_04_chain_atoms.py` (one-qubit counterexample: 6 rays, $a_{\max}=0$, Smith exponent 2; four-qubit chain span with 8 rays as predicted by (b)).

## History

- 2026-10-07 created in round 28 route 04 (referee of round 25 route 02) as the corrected form of S0128.
