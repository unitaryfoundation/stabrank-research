---
id: S41573
aliases: [S41573]
kind: proposition
title: the spectral rank bound S41568 is vacuous on symmetric states - tripartite rank at most (n/3+1)^2 and binom(k+2,2) for D^n_k, so the bound is below 1 for n >= 18
status: refereed
priority: archived
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0004, S0300, S41561, S41568, S41572]
related: [S41574, S0622]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md]
referees: [attacks/auto-S41572-referee-spectral-barriers/referees.md#02-referee-s41573]
superseded_by:
tags: [Dicke, barrier, asymptotic-spectrum, tensor, symmetric, round64]
lean:
statement_sha: 864fc4fcf6e6540f
---

## Statement

Let $\psi\in\mathrm{Sym}_n$ be a symmetric vector on $n$ qubits ([[S0300]]), split into registers of $n_A\le n_B\le n_C$ qubits. Then the tensor rank of $\psi$ over $A,B,C$ is at most $(n_A+1)(n_B+1)\le(n/3+1)^2$, and that of $D^n_k$ is at most $\binom{k+2}2$. Hence, for $n\ge18$ and every spectral point $\phi$ as in [[S41568]], $2^{-n/3}\phi(\psi)\le2^{-n/3}(n/3+1)^2<1$, and likewise $2^{-nN/3}\phi(\psi^{\otimes N})<1$ for every $N\ge1$ and every way of splitting each copy into registers: the bound of [[S41568]] is vacuous on symmetric states on at least $18$ qubits, in particular on Dicke states. On $T^{\otimes n}$, a product vector, $\phi=1$ for every $n$.

## Description

Proof. $\delta_{n,k}=\sum_{a+b+c=k}\delta_{n_A,a}\otimes\delta_{n_B,b}\otimes\delta_{n_C,c}$, a sum of at most $\binom{k+2}2$ product vectors. For $\psi=\sum_kx_k\delta_{n,k}$ group by $(a,b)$: $\psi=\sum_{a,b}\delta_{n_A,a}\otimes\delta_{n_B,b}\otimes\big(\sum_cx_{a+b+c}\delta_{n_C,c}\big)$, at most $(n_A+1)(n_B+1)$ terms. The two smallest registers hold at most $2n/3$ qubits and $(x+1)(y+1)\le((x+y)/2+1)^2$. Then $\phi\le$ rank by subadditivity ([[S41572]]), $(t+1)^2<2^t$ for real $t\ge6$, and $\phi$ is multiplicative over the copies of $\psi^{\otimes N}$.

Reading. The Liu–Zhou bound never touches a Dicke state, and never touches $T^{\otimes n}$ directly either (a product vector, $\phi=1$). Its force for $T$ comes only from the exact conversion of [[S41569]], whose source is an unknown, non-symmetric, highly entangled witness. A fixed Dicke layer cannot be the source of such a conversion because $\chi(D^n_k)\le\binom nk$ is polynomial. So the method gives no route to the fixed-layer questions ([[S0622]] and the layer constants); what the theorem would give for Dicke states comes through [[S41574]].

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 6.

## History

- 2026-11-26 created; the carding agent's own observation, not refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 agent B (pull request 71): fresh-context referee (`attacks/auto-S41572-referee-spectral-barriers/referees.md#02-referee-s41573`), given the Statement, Section 6 of the proof file and the cards used: Correct. The rank bounds hold for every split (terms with $a>n_A$ vanish; grouping by the two smallest registers, which hold at most $2n/3$ qubits, then AM-GM); $\phi\le$ rank follows from the axioms of [[S41561]] alone; [[S41568]] allows arbitrary splits with normalisation $2^{-n/3}$; $(t+1)^2<2^t$ for real $t\ge6$; the tensor-power clause follows since every split of $nN$ qubits splits each copy. Status set to refereed.
