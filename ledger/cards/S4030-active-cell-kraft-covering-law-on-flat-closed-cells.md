---
id: S4030
aliases: [S4030]
kind: theorem
title: Active-cell Kraft covering law and low-codimension partner on flat-closed cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2621]
assumes: []
concludes: []
related: [S2622, S3163]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md#thm-31, attacks/round35-repair/referee-X4.md]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [kraft-sum-rule, active-cell, flat-closed, successor]
lean:
statement_sha: fb2202c933cb2e1d
---

## Statement

In the setting of [[S2621]], let $T\subseteq H$ be flat-closed, that is $T=\overline T^H:=\{l\in H:A_l\supseteq A_T\}$, with $|T|=m\ge1$ and $g_T^H\not\equiv0$ on $A_T$ (in particular, any $T$ with $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$). Put $d:=\dim A_T$, and read $\lceil\log_2(4|L|)\rceil=0$ if $L=\emptyset$. If $d\ge T_*+3(m-1)+\lceil\log_2(4|L|)\rceil$ and $2^{d-3(m-1)-2}>D_k(d)$, then
$$|U_T^H|>\tfrac12\,2^{d-3(m-1)},\qquad\sum_{l\in H\setminus T}2^{-\mathrm{codim}_{A_T}(A_T\cap A_l)}>2^{-3(m-1)-1},$$
and there is $l\in H\setminus T$ such that $T'_l:=\overline{T\cup\{l\}}^H\supsetneq T$ has $A_{T'_l}=A_T\cap A_l$ and
$$1\le\mathrm{codim}_{A_T}(A_{T'_l})\le3(m-1)+\lceil\log_2|H\setminus T|\rceil+1\le3m+\lceil\log_2M\rceil-2.$$

## Description

Clause 1 of S2622, which is correct: referee X4 checked it, and the only false words of S2622 are the closed form in clause 2. This card cites S2621 only, so it no longer passes through S2344.

Proof (route 17, Theorem 3.1, part 1). The two hypotheses give $D_k(d)<\frac14 2^{d-3(m-1)}$ and $|A_T\cap U_{\le T_*}|\le|L|2^{T_*}\le\frac14 2^{d-3(m-1)}$. Subtract both from S2621(2), which gives the bound on $|U_T^H|$. A union bound on $U_T^H$ gives the sum, and averaging over $H\setminus T$ gives the partner. Since $T$ is flat-closed, no $A_l$ with $l\in H\setminus T$ contains $A_T$, so each codimension that is finite is at least $1$.

Route 44 Theorem 4.1(3) (S3163) repeats this proof with $\psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T))$ in place of $3(m-1)$.

## Evidence

`attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md`, Theorem 3.1 part 1. `attacks/round35-repair/referee-X4.md`, section S2622.

## History

- 2026-10-30 created in round 35 by agent W3-A as successor of clause 1 of S2622.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. S2621(2) minus two quarter-terms; union bound; averaging; flat-closure gives codim $\ge1$. Case $L=\emptyset$ checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
