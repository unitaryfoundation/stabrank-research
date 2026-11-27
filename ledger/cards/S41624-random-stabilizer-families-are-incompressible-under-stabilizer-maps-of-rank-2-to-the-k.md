---
id: S41624
aliases: [S41624]
kind: theorem
title: barrier - random families of at most 2^(k/2) stabilizer states are incompressible - any set of N stabilizer maps to k qubits kills t of them with probability at most N binom(r,t) 2^(-(k+1)t) and merges two with probability at most N binom(r,2) 2^(-k(k+3)/2)
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S41620]
related: [S41580, S41581, S41627, S41583, S0023, S2305]
proofs: [attacks/round64-spectral-point/11-rank-reducing-instruments.md]
referees: [attacks/round64-spectral-point/32-referee-lines-10-11.md]
superseded_by:
tags: [T-state, distillation, instrument, random-stabilizer-states, approximate-rank, barrier, round64]
lean:
statement_sha: d3b1a5a8a602b6c0
---

## Statement

Let $\mathcal L_{n,k}$ be the set of linear maps $\lambda\,U\langle0^{n-k}|V$ from $n$ to $k$ qubits with $U,V$ Clifford unitaries and $\lambda\ne0$. Let $\mathcal F\subseteq\mathcal L_{n,k}$ be a set of $N$ maps and $s_1,\dots,s_r$ independent uniformly random stabilizer states on $n$ qubits. Then for every $t\ge1$:
$$\Pr\bigl[\exists L\in\mathcal F:\ \#\{i:Ls_i=0\}\ge t\bigr]\le N\binom rt2^{-(k+1)t},\qquad\Pr\bigl[\exists L\in\mathcal F,\ i\ne j:\ Ls_i\propto Ls_j\ne0\bigr]\le N\binom r2\,2^{-k(k+3)/2}.$$
Consequently, for $n=15k$ and $r\le2^{k/2}$:

1. if $k\ge420$, then with probability above $\frac12$, for every map $L=K_W^{\otimes k}C^{x_0}\pi$ of the orbit of [[S41620]] ($x_0\in\mathbb F_2^n$, $\pi$ a permutation of the qubits), at most $30\log_2n+32$ of the vectors $Ls_i$ vanish and no two nonzero $Ls_i$ are proportional;
2. if $k\ge4$, then with probability above $\frac12$ no map in $\mathcal L_{n,k}$ annihilates more than $256k+48<18n$ of the $s_i$.

## Description

What it says. A stabilizer map of rank $2^k$ cannot reduce the number of terms of a generic family of stabilizer states by killing them or by merging their images: not in any branch of the 15-qubit distillation instrument, and for kills not under any stabilizer map at all.

Proof. For uniform $s$ and $L\in\mathcal L_{n,k}$: $\Pr[Ls=0]<2^{-k-1}$, and given $Ls\ne0$ the ray of $Ls$ is uniform among the stabilizer states on $k$ qubits, of which there are at least $2^{k(k+3)/2}$ (Proposition 3.3 of the pointer: $Ls=0$ iff $-g$ stabilizes $s$ for one of $2^{n-k}-1$ Paulis, each with probability $\frac1{2(2^n+1)}$). Then independence and union bounds. Item 1: the orbit has $N\le n!\,2^n$ members; take $t=\lceil(2n\log_2n+2n+4)/k\rceil$ and check $k(k+3)/2\ge n\log_2n+n+k+1$ ($88830\ge86234$ at $k=420$). Item 2: a map is determined up to a scalar by its Choi vector, a stabilizer state on $16k$ qubits, so $N\le2^{128k^2+24k+2}$.

Scope (as fixed by the referee).

- The statements are about independent uniformly random families of at most $2^{k/2}=2^{n/30}$ stabilizer states. Such a family is not a decomposition of anything near $T^{\otimes n}$: its span captures about $r\,2^{-n}$ of $T^{\otimes n}$. No barrier on actual decompositions of $T^{\otimes n}$ is exhibited.
- Corollary 4.7 of the pointer restores the relation to $T^{\otimes n}$ only through a non-minimal decomposition: for an approximant $v_0$ and random $u_1,\dots,u_{r_1}$, $v=v_0+\frac\eta{r_1}\sum_ju_j$ is within $\delta+\eta$ of $T^{\otimes n}$ and its listed decomposition keeps at least $r_1-30\log_2n-32$ distinct nonzero image rays in every branch. The padded terms carry total coefficient weight $\eta$ and can be dropped at cost $\eta$. So this refutes the literal counting target (for every listed decomposition some branch leaves at most $r/g$ surviving directions) and nothing more. It does not touch arguments that weigh terms by coefficients ([[S41627]]), nor minimal decompositions.
- What is ruled out: an argument whose only inputs are that the terms are stabilizer states, that the family is minimal, and that the maps are stabilizer maps (from a set of at most $2^{k^2/2-2\log_2r-2}$ members for merging, any stabilizer maps for kills beyond $18n$). A term-counting proof of a gain $\chi_\delta(T^{\otimes15k})\ge g\,\chi_{\delta'}(T^{\otimes k})$, $g>1$, must use the relation $\sum_ic_is_i\approx T^{\otimes n}$ itself. The remark on minimality uses that a random family is linearly independent, which holds with probability above $1-2^{-14k+2}$ since $\mathbb E\sum_{i\ne j}|\langle s_i|s_j\rangle|^2=r(r-1)2^{-n}$ (referee's supplement), and that a linearly independent family is the minimal decomposition of a generic vector of its span.
- Item 2 is non-trivial only when $2^{k/2}>256k+48$, that is $k\ge26$. No statement about merging at that generality: $N$ exceeds the number of stabilizer states on $k$ qubits. Pigeonhole on the at most $2.4\cdot2^{k(k+3)/2}$ image directions is weaker than the dimension bound $2^k$ and gives nothing.
- In item 1 the images are pairwise non-proportional; whether they are linearly independent is open in the pointer. The pointer's sentence that a decomposition keeping a constant fraction of its terms in every branch would have rank $O(2^{n/15})$ is true for linearly independent images, not for distinct rays.

Also in the pointer (4.3, not a refereed claim; its two steps reappear in the proof of [[S41627]]): for an approximant $v$ of $T^{\otimes n}$ and fixed $\pi$, three quarters of the branches have $\mathrm{rank}(K_\sigma v)\ge\frac12\chi_{\delta_1}(T^{\otimes k})$, $\delta_1=2\delta/(1-\sqrt2\delta)$.

## Evidence

`attacks/round64-spectral-point/11-rank-reducing-instruments.md`, Sections 3 and 4 (Lemma 1.3, Proposition 3.3, Theorem 4.4, Corollaries 4.5 to 4.7, "Scope of this barrier").

## History

- 2026-11-26 created from `attacks/round64-spectral-point/11-rank-reducing-instruments.md` (round 64, wave 2; Theorem 4.4 with Corollaries 4.5 to 4.7 in one card under the proposed id S41624, covering the proposed S41625 and S41626). Referee `attacks/round64-spectral-point/32-referee-lines-10-11.md`, claim B3: Correct, all arithmetic redone. Applied here from the referee's notes B3.6 and B3.7: item 2 requires $k\ge4$; $86233$ corrected to $86234$; the scope paragraph says which notion of "keeps the terms" is meant; the one-line supplement on linear independence. Novelty unchecked.
