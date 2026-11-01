---
id: S4544
aliases: [S4544]
kind: theorem
title: Heavy-letter recursion - a block-product list of s stabilizer states with at most A letters per block has log2 xi = O(A log^2 s), beating the square root for A <= s^(1/2 - eps)
status: refereed
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S2301, S4391]
assumes: []
concludes: []
related: [S2300, S4464, S4465, S4452, S4451, S4498, S4541, S4545, S4546]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U02.md]
superseded_by:
tags: [extent, block-elimination, tensor-grid, product-states, subclass, sauer-shelah, round40]
lean:
statement_sha: f312de6079843597
---

## Statement

Partition the qubits into blocks $Y_1,\dots,Y_N$. A *string* is a product $\phi_w=\bigotimes_jw_j$ of stabilizer states $w_j$ on $Y_j$, the *letters*, taken up to scalars. Let $S$ be a set of $s\ge2$ strings, $A_j(S)$ the number of distinct letters at block $j$, $A\ge2$, $m=\lfloor\log_{A/(A-1)}s\rfloor\le A\ln s$.

(a) If $A_j(S)\le A$ for all $j$, and $r_0=\lceil2\log_2(2s)\rceil$, $N_0=(r_0-1)\binom s2$, then every $v\in\mathrm{span}(S)$ has
$$\xi(v)\le2s\,(1+2N_0)^m\,\|v\|^2.$$

(b) If $[N]=J\sqcup R$, $A_j(S)\le A$ for $j\in J$, and the strings of $S$ have $s_R$ distinct restrictions to the blocks of $R$, then every $v\in\mathrm{span}(S)$ has
$$\xi(v)\le(1+2|J|)^m\,2^{2\sqrt2\sqrt{s_R\log_2(2s_R)}}\,\|v\|^2.$$

## Description

(a) gives $\log_2(\xi(v)/\|v\|^2)=O(A\log^2s)$, for any block sizes, any set of strings in the grid, with no down-set hypothesis. It beats S4391 once $A\le s^{1/2-\epsilon}$. For $A=O(1)$ it is quasipolynomial, $\log_2\xi=O(\log^2s)$. It bears on subsets of tensor grids, the subject of the conjecture on principal submatrices of Kronecker powers in round 23 route 36, Section 5, but it bounds the extent and not $\lambda_{\min}$, and does not decide that conjecture. By S4541, $\lambda_{\min}$ itself can be exponentially small when the local letters are dependent.

Proof. A letter $\ell$ at block $j$ occurs in at least a fraction $1/A$ of the list. With $P=|\ell\rangle\langle\ell|$ on block $j$ and $H$ its stabilizer group, $v=Pv+2\mathbb E_{g\in H}Q_gv$, as in S2301(1). $Pv=\ell\otimes v_0$ has one block fewer, and $Q_gv$ has lost a fraction $1/A$ of the strings. This gives $b(t,k)\le b(t,k-1)+2b(\lfloor(1-\frac1A)t\rfloor,k)$, whence $b\le(1+2k)^{m}$ times the base. The shape is that of Sauer-Shelah: on any path only $A\ln s$ removals occur, and the number of blocks enters through a logarithm. In S2301 a step removes an additive number $r$ of terms, here a fraction. For (a), only $N_0$ blocks matter: greedily collect the blocks where a pair of strings differs in fewer than $r_0$ places outside the blocks collected so far. After these, pairs of strings are equal or have overlap at most $1/(2s)$, and Gershgorin gives the base $2s$. For (b) the base is S4391.

The statement holds for Clifford images of block lists. At $N=1$, $A=s$ it is empty, as it should be. Stabilizer capture: as in S2305(1), a block list capturing $1-\delta^2$ of $|\phi\rangle^{\otimes n}$, $\phi$ a fixed non-stabilizer qubit state, has $A\log^2s\ge c_{\phi,\delta}n$. So for $A=O(1)$, $s\ge2^{\Omega(\sqrt n)}$, robustly.

Limit. The same proof works with a Pauli stabilizing a fraction $h$ of the list, hereditarily, and then needs $h\ge s^{-1/2+\epsilon}$. On a rank-two chain in general position on $n$ bits, of length $L\approx n^2$, every Pauli stabilizes at most $n/2$ phases of the chain, which is $h\approx\frac12s^{-1/2}$. So heaviness alone stops at $\sqrt s$. See Section 6 of the note.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 5 (Theorem 5.1) and Section 6.

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U02.md`): Correct. Step 1, the recursion for $h$, the $P$ and $Q_g$ branches, Jensen and both bases rechecked. The size bound on $J$, $h(a,k)\le(1+2k)^a$, $a(\lfloor\rho t\rfloor)\le a-1$, $m\le A\ln s$ all hold, with $R=\emptyset$ and $s_
- 2026-10-31 Its Description's Limit paragraph uses a chain hypothesis stronger than GP of S4567; see `attacks/round40-conditioning/referee-U02.md`.
