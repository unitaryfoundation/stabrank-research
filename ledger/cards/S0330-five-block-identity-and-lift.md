---
id: S0330
aliases: [S0330]
kind: theorem
title: five-qubit splitting of Sym: S(5a + q) <= 3^a S(a + q)
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300]
related: []
proofs: [writeup/series/02e_spanning_beyond_13.tex]
referees: [attacks/round36-referee/referee-N121.md]
superseded_by:
tags: [spanning, upper-bound]
statement_sha: 875c957a52907099
lean: partial: Dicke.Lift.Basis.slotFam_linearIndependent, Dicke.Lift.Basis.span_slotFam_eq, Dicke.Lift.FiveBlock.fiveblock, Dicke.Lift.LiftMap.isStabP_blockMap_pauliJ, Dicke.Lift.Lift.symSub_le_span_liftSet, Dicke.Lift.Lift.symSpan_lift (the basis property, the identity, the stabilizer images of A_p J_p, the one-block span statement, and S(5a + q) <= 3^a S(a + q); not the forms 4 H^5 V H and 4 K_5 H^5 V H, whose stabilizer-image property is proved through a different gate decomposition)
---

## Statement

Let $u(x)=|0\rangle+x|1\rangle$ and $D_n(x)=u(x)^{\otimes n}=\sum_kx^k\delta_{n,k}$. On five qubits let $e_1=\delta_{5,0}+\delta_{5,2}+\delta_{5,4}$, $o_1=\delta_{5,1}+\delta_{5,3}+\delta_{5,5}$, $e_2=\delta_{5,0}-\delta_{5,2}+\delta_{5,4}$, $o_2=\delta_{5,1}-\delta_{5,3}+\delta_{5,5}$, $e_3=\delta_{5,0}$, $o_3=\delta_{5,5}$, and $\Omega_p|0\rangle=e_p$, $\Omega_p|1\rangle=o_p$. Then the six vectors are a basis of $\mathrm{Sym}_5$, $D_5(x)=\frac{x(1+x^2)}2\Omega_1Xu(x)+\frac{x(1-x^2)}2\Omega_2XZu(x)+(1-x^4)\Omega_3Zu(x)$, and $\Omega_1=4H^{\otimes5}VH$, $\Omega_2=4K_5H^{\otimes5}VH$, $\Omega_3=V$ with $V|\epsilon\rangle=|\epsilon^5\rangle$ and $K_5$ the product of the ten CZ gates, so $(\Omega_pL\otimes\mathbb 1)s$ is a stabilizer state for every Pauli $L$ and stabilizer state $s$. Consequently, if $s_1,\dots,s_r$ span $\mathrm{Sym}_{a+q}$, the $3^ar$ vectors $(\Omega_pL_p\otimes\mathbb 1)s_i$, $p\in\{1,2,3\}^a$, span $\mathrm{Sym}_{5a+q}$: $S(5a+q)\le3^aS(a+q)$ for all $a,q\ge0$ with $a+q\ge1$.

## Description

Note 2e, Lemmas 1 and 2 and Theorem 3. One qubit of a symmetric vector is replaced by five at the cost of a factor $3$, using the same three species (the $X$, $XZ$, and $Z$ images of the slot) as the Qassim, Pashayan, and Gosset cat-state decomposition; the identity is checked symbolically over $\mathbb Q[x]$. Gives [[S0331]]. Proposition 7 of the note: no block of size $\ge6$ occurs in a block-symmetric spanning set.

## Evidence

`writeup/series/02e_spanning_beyond_13.tex` (Lemmas 1 and 2, Theorem 3, Proposition 7); search and lift code `attacks/dicke-program/proofs/spanning_search/`.

## History

- 2026-10-02 card created from Note 2e of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N121.md`): Minor. Basis, identity and $\Omega_p$ formulas recomputed by hand and true. Sealed text leaves $L_p$ undefined and says span for contained in the span; with $L_1=X,L_2=XZ,L_3=Z$ the lift holds. |
