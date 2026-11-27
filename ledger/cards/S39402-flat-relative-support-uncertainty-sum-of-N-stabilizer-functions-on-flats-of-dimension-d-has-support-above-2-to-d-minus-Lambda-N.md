---
id: S39402
aliases: [S39402]
kind: theorem
title: flat-relative support uncertainty - a nonzero combination of N stabilizer functions supported on flats of dimension at least d has support larger than 2^(d - Lambda(N) - 1)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S36660, S39401]
assumes: []
concludes: []
related: [S2303, S39400, S38253]
proofs: [attacks/round60-skeleton-uncertainty/01-formulation.md]
referees: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
superseded_by:
tags: [uncertainty-principle, random-restriction, NORM-BASED, round60]
lean:
statement_sha: c9b8c9265623a56e
---

## Statement

Let $\Lambda$ be the function of [[S36660]]. If $g=\sum_{j=1}^Nc_jg_j\ne0$ on $\mathbb F_2^n$, $N\ge1$, where each $g_j$ is a stabilizer function supported on an affine subspace of dimension at least $d$, then $\log_2|\mathrm{supp}\,g|>d-\Lambda(N)-1$.

## Description

Proof. Put $\ell=\lfloor\mathrm{def}(g)\rfloor$; since $\mathrm{def}<\ell+1$ it suffices to show $G:=d+\ell-n\le\Lambda(N)$. Suppose $G>\Lambda(N)$ ($\ge8$, so $\ell\ge9$). [[S39401]](i) gives an affine $L$ of dimension $\ell$ with $g|_L=c\,\delta_p$, $c\ne0$. Every nonzero $g_j|_L$ is a stabilizer function on $A_j\cap L$, of dimension $\ge d+\ell-n=G$. Identify $L\cong\mathbb F_2^\ell$ with $p=0$ (a Clifford) and take Walsh transforms: $1=\sum_jc_j'\hat g_j$, each $\hat g_j$ a stabilizer function. If $A_j\cap L=a_j+V_j$, then $\{w:\hat g_j(u+w)=\hat g_j(u)\ \forall u\}=\{w\in V_j^\perp:w\cdot a_j=0\}$ has dimension $\le\ell-G$. This is [[S36660]](a) with $C=\mathbb F_2^\ell$, $I$ all coordinates, $\lambda=-1$ and at most $N$ pieces, so $G\le\Lambda(N)$, a contradiction.

Meaning. This is the dual form of [[S36660]] (stated there for $\delta_0$), moved to arbitrary targets: support uncertainty with exponent $\frac12+o(1)$ holds with $N$ the number of stabilizer terms, provided all terms have dimension $\ge d$. It is NORM-BASED through [[S2303]](2) inside S36660. *A-form* (SKETCH, not part of the Statement): S36660's proof uses S2303(2) once, to bound $x$ when $\lambda2^x\delta_0$ is a combination of $s_N$ phases. Replacing that step by $x\le A(s_N)$ ([[S39400]]) gives the Statement with $\Lambda_A(N)=8+\log_2N+A(s_N)$, $s_N=N2^{1+\sqrt{2\log_2(16N)}}$; under an AND bound $A(s)\le Cs^\gamma$ this is $N^{\gamma+o(1)}$.

Limits (S39403). The bound uses the minimum dimension. For $W_m^{\otimes J}$ the pair and product decompositions have terms of dimension $\le J$, so it says nothing about $\chi$. Mixed-dimension families have no support uncertainty at all ($\delta_0$ from $n+1$ nested flats).

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.3.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
