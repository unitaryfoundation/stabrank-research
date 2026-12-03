---
id: S44421
aliases: [S44421]
kind: theorem
title: heavy-Pauli dichotomies for span extent collapse under padding - a bound on a monotone quantity for lists with no heavy Pauli holds for all lists after a polynomial change of length, so "a Pauli fixes a fraction alpha of the list or the span has polynomial extent" is equivalent to polynomial rank-extent (S42120), and EXT_lin may assume a list with no heavy Pauli
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S42216-heavy-pauli-padding
uses: [S0001, S2301, S44420]
assumes: []
concludes: []
related: [S42120, S42216, S42217, S39565, S43380, S4581, S4555, S43900, S43740, S42121]
proofs: [attacks/auto-S42216-heavy-pauli-padding/README.md#01-padding]
referees: [attacks/auto-S42216-heavy-pauli-padding/referees.md#03-referee-s44421]
superseded_by:
tags: [barrier, heavy-pauli, extent, rank-extent, padding, dichotomy]
lean:
statement_sha: ac584cacb802b253
---

## Statement

Use the notation of [[S44420]]: lists of $n$-qubit stabilizer states, $h(L)$, and $M_{\alpha,c}(t)=\lceil((t+4)/\alpha)^{1/c}\rceil$. Fix $0<\alpha\le1$ and $0<c\le1$, and call a list $L$ $(\alpha,c)$-flat if $h(L)<\alpha|L|^c$. Let $\xi$ be the stabilizer extent of [[S2301]], $S(L)=\sup\{\xi(v)/\|v\|^2:0\ne v\in\mathrm{span}\,L\}$, and $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:n\ge1,\ 0\ne v\in(\mathbb C^2)^{\otimes n},\ \chi(v)\le k\}$.
1. (Monotone quantities.) Let $Q$ assign to every list a value in $[0,\infty]$ with $Q(L')\le Q(L)$ whenever $L'$ is an initial segment of $L$, and let $\Phi(t,n)\in[0,\infty]$ be nondecreasing in $t$. If $Q(L)\le\Phi(|L|,n)$ for every $(\alpha,c)$-flat list $L$ on $n$ qubits, then $Q(L')\le\Phi(t+M_{\alpha,c}(t),n)$ for every list $L'$ of $t\ge1$ states on $n$ qubits with $M_{\alpha,c}(t)\le2^{n/2}$.
2. (Extent.) Let $\Phi:\mathbb N\to[0,\infty]$ be nondecreasing. If $S(L)\le\Phi(|L|)$ for every $(\alpha,c)$-flat list $L$ on any number $n\ge1$ of qubits, then $\mathcal S_{\rm opt}(k)\le\max\bigl(\Phi(k+M_{\alpha,c}(k)),\,M_{\alpha,c}(k)^2\bigr)$ for all $k\ge1$.
3. (The dichotomy HP.) For $A\ge1$ and $B\ge0$ let HP$(\alpha,A,B)$ be the statement: every list $L$ of $t\ge1$ stabilizer states on any number $n\ge1$ of qubits has $h(L)\ge\alpha t$ or $S(L)\le At^B$. If $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k\ge1$, then HP$(\alpha,A,C)$ holds. If HP$(\alpha,A,B)$ holds, then $\mathcal S_{\rm opt}(k)\le\max\bigl(A(7/\alpha)^B,\,36/\alpha^2\bigr)\,k^{\max(B,2)}$ for all $k\ge1$.
4. (EXT_lin.) Let $\theta'>0$ and $\epsilon>0$. If for all sufficiently large $n$ every $(\alpha,1)$-flat list $L$ of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits has $S(L)\le2^{\theta'n}$, then for every $\epsilon'\in(0,\epsilon)$ and all sufficiently large $n$, every nonzero $n$-qubit vector $v$ with $\chi(v)\le n^{2+\epsilon'}$ has $\xi(v)\le2^{\theta'n}\|v\|^2$.

## Description

What it says. Several attempts on the rank-extent cards stop at lists in which no Pauli fixes a constant fraction of the members ([[S42216]], [[S39565]], [[S4581]]; the induction on the number of qubits closes when such a Pauli exists). The chain-card audit (`attacks/audit-2026-12-03-chain-cards/README.md`) proposed to make that a conjecture, HP: a heavy Pauli, or polynomial span extent. Part 3 shows HP is not weaker than a positive answer to [[S42120]]: the two are equivalent, with a polynomial change of constants. The reason is [[S44420]]. Enlarging a list by $O(t/\alpha)$ generic stabilizer states cannot lower the span extent and leaves no heavy Pauli, so the second branch of HP already has to cover every list. HP is therefore not carded as a conjecture.

Part 1 is the general form: any dichotomy "a Pauli fixes at least $\alpha t^c$ members, or $Q(L)\le\Phi$" with $Q$ monotone under enlarging the list has an empty Pauli branch after padding. The span extent and the captured mass $\|P_{\mathrm{span}\,L}w\|^2$ of a fixed vector are monotone. Part 4 is the positive reading for [[S42216]]: EXT_lin may assume that no Pauli fixes a fraction $\alpha$ of the list, for any fixed $\alpha$, at the cost of a smaller $\epsilon$.

Proof (`01-padding.md`, Corollaries 4 to 7). Part 1 is [[S44420]](2) and monotonicity. Part 2: if $M_{\alpha,c}(t)>2^{n/2}$ use $\xi(v)\le2^n\|v\|^2$ from the computational basis, otherwise part 1 with $Q=S$. Part 3: $S(L)\le\mathcal S_{\rm opt}(|L|)$ gives one direction; the other is part 2 with $\Phi(t)=At^B$, $M_{\alpha,1}(k)\le6k/\alpha$ and $k+M_{\alpha,1}(k)\le7k/\alpha$. Part 4 is part 1 with $\Phi(t,n)=2^{\theta'n}$ for $t\le n^{2+\epsilon}$.

Not covered. A dichotomy whose second branch is not monotone under enlarging the list. A dichotomy about the rank-attaining decompositions of one vector (padding changes the vector). Thresholds below every power of $t$. Hereditary classes that padding leaves, such as bounded block entanglement ([[S43900]]). A related collapse for Conjecture MC ([[S43380]]), found by a different argument, is in pull request 134, which is not merged at the time of writing.

## Evidence

`attacks/auto-S42216-heavy-pauli-padding/README.md#01-padding`.

## History

- 2026-12-03 created in the owner's session (claim S42216, pull request 138; ids S44420 to S44459), status proved.
- 2026-12-03 refereed by a fresh-context referee (`attacks/auto-S42216-heavy-pauli-padding/referees.md#03-referee-s44421`): Correct, no required fixes. The referee recomputed the constants $6k/\alpha$, $7k/\alpha$, $\max(A(7/\alpha)^B,36/\alpha^2)$, the exponent $\max(B,2)$ and the thresholds of part 4, and checked the edge cases $B=0$, $\alpha=1$, $k=1$, $\Phi=\infty$. Its optional wording changes to the proof were applied (Corollary 4 with "initial segment" and for each $n$ separately; $t=\chi(v)\ge1$ in Corollary 5). It did not check the Description's references to other cards and to pull request 134, and checked the remark on thresholds $\alpha t^c$ only to the order of growth. Status refereed.
