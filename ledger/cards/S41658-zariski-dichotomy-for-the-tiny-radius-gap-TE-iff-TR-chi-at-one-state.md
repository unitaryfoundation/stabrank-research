---
id: S41658
aliases: [S41658]
kind: theorem
title: Zariski dichotomy at exponentially small radius - sublevel sets of phi^flat and chi~^flat are Zariski closed, so TR_phi is generic or empty in V_j, TR_chi at one state of any kind is equivalent to TE, and TR_phi at one tensor implies TE
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040, S41561, S41640, S41643, S41647]
related: [S41583, S41575, S41565, S41584, S41577, S41650]
proofs: [attacks/round64-spectral-point/12-tiny-radius-spectral.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [T-state, approximate-rank, asymptotic-spectrum, robust-regularisation, zariski, lower-bound, round64]
lean:
statement_sha: 69293d4400158870
---

## Statement

Notation of [[S41640]] ($\phi^\flat$, $\tilde\chi^\flat$, $\mathrm{TR}_\phi$, $\mathrm{TR}_\chi$, $V_j$). Zariski topology of the complex vector space in question (holomorphic polynomials).

1. For every spectral point $\phi$ ([[S41561]]), every format $V$ and every $b\ge1$, the cone $\{0\}\cup\{\Psi\in V:\phi^\flat(\Psi)\le b\}$ is Zariski closed. For every $q\ge1$ and $b\ge1$ the cone $\{0\}\cup\{\Psi:\tilde\chi^\flat(\Psi)\le b\}$ in the space of $q$-qubit vectors is Zariski closed.
2. If $\phi$ has $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, then for each $j$ the set $\{\Psi\in V_j\setminus0:\mathrm{TR}_\phi(\hat\Psi)\}=\{\phi^\flat>2^j\}$ is Zariski open in $V_j$: it is empty, or it is dense and contains a state prepared exactly by a Clifford+$T$ circuit.
3. The following are equivalent: (i) there are $B>0$ and $c'>0$ with $\chi_{2^{-BN}}(T^{\otimes N})\ge2^{c'N}$ for all $N\ge1$; (ii) $\mathrm{TR}_\chi(\hat\Psi)$ holds for at least one nonzero vector $\Psi$ on some number of qubits. If they hold, then for every $q\ge1$ the set of $q$-qubit vectors with $\tilde\chi^\flat>1$ is Zariski open and dense, and for $q=1$ it is the complement of finitely many lines.
4. If $\phi$ is as in item 2 and $\mathrm{TR}_\phi(\Psi)$ holds for one unit vector $\Psi\in V_j$, then (i) holds.

## Description

What it says. (i) is the conjecture TE ([[S41583]]). At exponentially small radius the choice of witness is empty: the tiny-radius gap holds at a generic tensor of $V_j$ or at none, and exponential approximate rank at error $2^{-BN}$ holds for a generic $q$-qubit state for every $q$, including $T$, or for no state at all. A special witness (generic, locally maximally mixed, phase state, Clifford+$T$) changes $B$ and the rate, never the existence. TE is equivalent to: the single-qubit states with $\tilde\chi^\flat=1$ are finitely many up to scalars.

Proof. Item 1 is the closedness argument for spectral points (attributed in the pointer, from memory, to Christandl, Hoeberechts, Nieuwboer, Vrana and Zuiddam), which uses only power-multiplicativity, subadditivity and scale invariance, here supplied by [[S41643]] and [[S41647]]. For a functional $F$ with these properties, $D=\dim V$ and $F(T_0)>b$: if no polynomial of degree $n$ vanishes on the cone and not at $T_0$, then $T_0^{\otimes n}=\sum_{i\le m}c_iS_i^{\otimes n}$ with $F(S_i)\le b$, the $S_i^{\otimes n}$ linearly independent and $m\le\dim\mathrm{Sym}^n=\binom{n+D-1}n$, so $F(T_0)^n\le\binom{n+D-1}nb^n$, which fails for large $n$. Item 2: openness is item 1 and $\mathrm{TR}_\phi\iff\phi^\flat>2^j$; a nonempty Zariski open set is dense, and exact Clifford+$T$ states are dense in the unit sphere up to phase (universality, literature). Item 3: if $\tilde\chi^\flat(\Psi)>1$ the open set $\{\tilde\chi^\flat>1\}$ contains an exact Clifford+$T$ state $\Psi_0$ with some $T$-count $t$, and $\tilde\chi^\flat(T)\ge\tilde\chi^\flat(\Psi_0)^{1/t}>1$ ([[S41647]], items 6 and 1); conversely $\tilde\chi^\flat(T^{\otimes q})=\tilde\chi^\flat(T)^q$. Item 4: $2^{-j}\phi^\flat\le\tilde\chi^\flat$ and item 3.

Why large coefficients do not matter: taking the $M$-th power of $\Psi^{\otimes n}=\sum_ic_iS_i^{\otimes n}$ gives coefficients of size $C_n^M$, which cost a constant in $B$ and nothing in the level, and $m^{1/n}\to1$. At constant radius this fails. So the robust rate of $\Psi$ is at most the supremum of the robust rates on any Zariski dense set of states.

What it is for. To prove TE it is enough to prove $\tilde\chi^\flat(\Psi)>1$ at one state of one's choice on any number of qubits. To refute TE one must approximate $\Psi^{\otimes N}$ with $2^{o(N)}$ stabilizer states to error $2^{-BN}$ for every $\Psi$ and every $B$. Item 4 strengthens the remark in [[S41584]] (tiny-radius gap at an exact Clifford+$T$ witness implies TE) to an arbitrary witness, without the synthesis overhead. In particular [[S41575]] implies TE; that implication was already available through the constant-error bound.

Limits. The constants are not effective: $\rho$ may drop and $B$ may grow by amounts the argument does not control ($t$ depends on how close to the original witness the Clifford+$T$ state has to be). Nothing decides whether the sets are empty. The pointer adds to item 2 that a nonempty set contains a phase state with root-of-unity amplitudes.

## Evidence

`attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Section 2.8 (Theorem 2.11) and Section 4.1 (Proposition 4.1, the degree bound).

Literature input: universality of Clifford+$T$, that is, the group generated by $H$, $T$ and CNOT on $q$ qubits is dense in $U(2^q)$ modulo phases (Boykin, Mor, Pulver, Roychowdhury and Vatan; Nielsen and Chuang, Section 4.5). Used in items 2 and 3 only.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (round 64, wave 2; Theorem 2.11 in one card under the proposed id S41658, covering the proposed S41657). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim B4: Correct; density up to a global phase is what is needed and is standard universality (confirmed by the referee from memory); item 3 gives TE itself, with non-effective constants; the referee tried to break it through the size of the coefficients and found no gap. TE is written out in the Statement so that the open card [[S41583]] is not a dependency. Novelty unchecked.
