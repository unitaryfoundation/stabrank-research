---
id: S4511
aliases: [S4511]
kind: theorem
title: On a down-set the Cayley flattening of i^|x| dominates the Smith length of every element of the phase lattice
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S4510]
assumes: []
concludes: []
related: [S4512, S4514]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T13.md]
superseded_by:
tags: [full-support, flattening, smith-form, barrier, round39]
lean:
statement_sha: 66ffd6c6e24c7749
---

## Statement

With $R,\varpi,L_n$ as in S4510, for a matrix $N$ over $R$ with Smith exponents $e_i$ put $\ell_m(N)=\sum_i(m-e_i)_+$. Let $A\subseteq\{0,1\}^n$ be closed under passing to subvectors, $\mathcal T_A=\{\mathrm{supp}\,a:a\in A\}$, and for $g:\mathbb F_2^n\to\mathbb Q(i)$ let $M_g=[g(a\oplus b)]_{a,b\in A}$. Let $\phi^*(x)=i^{|x|}$. The Smith exponents of $M_{\phi^*}$ are $\{2|T|:T\in\mathcal T_A\}$, and for every $g\in L_n$ and $m\ge0$,
$$\ell_m(M_g)\le\ell_m(M_{\phi^*})=\sum_{T\in\mathcal T_A}(m-2|T|)_+.$$

## Description

A barrier. If $t$ has a decomposition of depth $D$, then $\varpi^Dt\in L_n$ by S4510, so the Smith-length subadditivity $\ell_m(\varpi^DM_t)\le\sum_j\ell_m(M_{\phi_j})$ is already satisfied by the one phase $\phi^*$, for all $m$: on a down-set, or an affine image of one, the test proves only $s\ge1$. This covers balls, subcubes, subspaces and the whole cube, and it is the Croot-Lev-Pach mechanism run over $R$.

Proof: $g(a\oplus b)\in L_{2n}$ as a function of $(a,b)$, so $M_g=Z\Pi C\Pi Z^T$ with $Z$ the unimodular zeta matrix, $\Pi=\mathrm{diag}(\varpi^{|T|})$, $C$ over $R$. Cauchy-Binet gives $e_1+\dots+e_k\ge2(\tau_1+\dots+\tau_k)$ for the sorted sizes $\tau_i$. Then $\ell_m\le\sum_{i\le k}(m-2\tau_i)$ with $k=\#\{e_i<m\}$. For $\phi^*$, $(-1)^{a\cdot b}=\sum_T(-2)^{|T|}a^Tb^T$.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Lemmas 1.2, 1.3, Theorem 1.4, Corollary 1.5.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T13.md`): Correct. $G=g(a\oplus b)\in L_{2n}$, $M_g=Z\Pi C\Pi Z^T$, minors give $e_1+\dots+e_k\ge2(\tau_1+\dots+\tau_k)$, then $\ell_m$ follows. Exponents of $M_{\phi^*}$ rechecked by hand on $A=\{00,10,01\}$: $\{0,2,2\}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
