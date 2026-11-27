---
id: S4503
aliases: [S4503]
kind: theorem
title: One symmetric matrix B_0 gives chi up to the factor C(n+3,3) - n for every permutation-invariant target
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S2321, S2322, S4260]
assumes: []
concludes: []
related: [S4500, S4502, S0622]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T11.md]
superseded_by:
tags: [walsh-hadamard, full-support, transfer, symmetric-group, round39]
lean:
statement_sha: dc1a3395dbebd6f7
---

## Statement

For $n\ge1$ let $T_n=\binom{n+3}3-n-1$. There is $B_0\in\mathrm{Sym}_n(\mathbb F_2)$ such that every nonzero $\psi:\mathbb F_2^n\to\mathbb C$ invariant under all coordinate permutations satisfies
$$\chi(\psi)\le\chi_{\mathrm{fs}}(H_u^{\otimes n}D_{B_0}\psi)\le(1+T_n)\chi(\psi).$$
A uniformly random $B_0\in\mathrm{Sym}_n(\mathbb F_2)$ satisfies the same with $1+2T_n$ for $1+T_n$ with probability at least $\frac12$.

## Description

Removes the minimum over $B$ at a polynomial price. For $a\ne0$ the type of $(a,b)$ is $(|a\cap b|,|a\setminus b|,|b\setminus a|)$; there are $T_n$ types, and pairs of one type form one $S_n$-orbit. With $X_\theta(B)=\#\{a\ne0:\mathrm{type}(a,Ba)=\theta\}$ and $N_\theta$ the number of pairs of type $\theta$, S2321 gives $\mathbb E_B\sum_\theta X_\theta/N_\theta=T_n2^{-n}$. For $B_0$ with $\max_\theta X_\theta/N_\theta\le\kappa2^{-n}$ and uniform $\pi\in S_n$, $\Pr_\pi[P_\pi B_0P_\pi^{-1}a=b]\le\kappa2^{-n}$ for all $a\ne0$, $b$. So by S2322's count some conjugate has cost at most $(1+\kappa)$ per term. Since $D_{P_\pi B_0P_\pi^{-1}}=P_\pi D_{B_0}P_\pi^{-1}$ and $\psi$ is invariant, all conjugates have the same $\chi_{\mathrm{fs}}$.

Use: $\chi_{\mathrm{fs}}(F_{B_0,k})\ge n^{5+\epsilon}$ for one fixed sequence $B_0$ gives $\chi(D^n_k)\ge n^{2+\epsilon}/O(1)$, hence S0622 at $k$. This needs $k\ge6$. The true order of the loss is unknown; a smaller loss needs a bound on how much of a type class one Lagrangian can contain.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 3 (Lemma 3.1, Theorem 3.2). Check at $n=1$ there.

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T11.md`): Correct. $T_n$ count, orbit uniformity, $D_{B_\pi}=P_\pi D_{B_0}P_\pi^{-1}$, invariance and both Markov constants rechecked; $n=1,2$ checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
