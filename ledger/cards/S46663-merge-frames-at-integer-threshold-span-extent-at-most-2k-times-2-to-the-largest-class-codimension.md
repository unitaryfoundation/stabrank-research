---
id: S46663
aliases: [S46663]
kind: theorem
title: merge frames at an integer threshold - for a partition of the Lagrangians of k stabilizer states into classes whose cores have pairwise pairing rank at least an integer tau >= 3 log2 k + 2, the span lies in a frame of at most k 2^c_max stabilizer states with Gram eigenvalues in [1/2, 3/2]; greedy merging gives c_Q <= min(n, (m_Q - 1)(tau - 1)), so EXT_lin holds on lists with short merge chains, generic lists included
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42216-dual-witnesses
uses: [S0001, S2301, S1710, S44620, S45180]
related: [S42216, S46660, S45300, S45860, S44180, S44421]
proofs: [attacks/auto-S42216-dual-witnesses/README.md#01-agent-dual]
referees: [attacks/auto-S42216-dual-witnesses/referees.md#05-referee-s46663]
superseded_by:
tags: [extent, rank-extent, conditioning, gram, stabilizer-geometry, NORM-BASED]
lean:
statement_sha: fabb1480ebc79a76
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its Lagrangian, as in [[S44620]]. For isotropic $K_1,K_2\subseteq\mathbb F_2^{2n}$ let $a(K_1,K_2)$ be the rank of the symplectic pairing $K_1\times K_2\to\mathbb F_2$. Let $s_1,\dots,s_k$ ($k\ge1$) be unit stabilizer states on $n$ qubits, $V$ their span, and $\tau$ an integer with $\tau\ge3\log_2k+2$. For a partition $\mathcal Q$ of the set $\{L_{s_1},\dots,L_{s_k}\}$ put $K_Q=\bigcap_{S\in Q}S$ and $c_Q=n-\dim K_Q$, and call $\mathcal Q$ admissible if $a(K_Q,K_{Q'})\ge\tau$ for all distinct classes $Q,Q'$.
1. For every admissible $\mathcal Q$ there is a set $U$ of unit stabilizer states with $V\subseteq\mathrm{span}\,U$, $|U|\le k\,2^{c_{\max}}$ where $c_{\max}=\max_Qc_Q$, and every eigenvalue of the Gram matrix of $U$ in $[\frac12,\frac32]$. Hence $\xi(v)\le2k\,2^{c_{\max}}\|v\|^2$ for every $v\in V$.
2. Starting from singletons and repeatedly merging two classes $Q,Q'$ with $a(K_Q,K_{Q'})<\tau$ ends in an admissible partition with $c_Q\le\min(n,(m_Q-1)(\tau-1))$ for every class, $m_Q$ the number of Lagrangians in $Q$.
3. Let $\theta'>0$ and $\tau=\lceil3\log_2k\rceil+2$. If the greedy partition of part 2 has every class of at most $1+(\theta'n-\log_2(2k))/(\tau-1)$ Lagrangians, or if $\mathrm{codim}\bigcap_iL_{s_i}\le\theta'n-\log_2(2k)$, then $\xi(v)\le2^{\theta'n}\|v\|^2$ for every $v\in V$.
4. If $s_1,\dots,s_k$ are independent uniform stabilizer states, $\tau$ is as in part 2, and $j=n-\tau+1\ge1$, then with probability at least $1-\frac{k^2}22^{-j(j-1)/2}$ all classes of the greedy partition of part 2 are singletons, and $\xi(v)\le2k\|v\|^2$ on $V$.

## Description

Successor of [[S46660]], whose part 2 fails for non-integer $\tau$: merging at $a<\tau$ gives only $a\le\lceil\tau\rceil-1$.

**Relation to other cards.** The merge scheme, the sector lemma ($\|\Pi_1\Pi_2\|^2\in\{0,2^{-a}\}$, $\dim(K_1+K_2)\le n+a$) and the per-class codimension invariant are those of [[S45180]] (its proof keeps invariant I3, $c\le(m-1)\tau$ per class, though its card states only the worst case) and of [[S45860]] (Lemma 2 of its proof file). Gluing far classes is Lemma 3 of [[S45300]], at threshold $\log_2(64k^5)$; at a general threshold it is Lemma 4 of the [[S45860]] proof file, and part 1 is its instance $\beta=1$, $T=\tau$. New here:
- the saving of $\tau-1$ (not $\tau$) per merge at integer $\tau$;
- the form for an arbitrary admissible partition, with the cap $c_Q\le n$;
- parts 3 and 4.

So lists with any number of Lagrangians but short greedy chains, about $\theta'n/(3(2+\epsilon)\log_2n)$ Lagrangians per class at $k\le n^{2+\epsilon}$, satisfy the conclusion of [[S42216]]. A refinement, not a new method.

**What a counterexample to [[S42216]] must look like** (proof file, Proposition 4). Let $\tau=\lceil3\log_2k\rceil+2$. A span of $k$ stabilizer states containing $v$ with $\xi(v)>2^{cn}\|v\|^2$ needs:
- $k\log_2(2k)>c^2n^2/144$, by [[S2301]](3);
- by parts 1 and 2, a greedy class of more than $1+(cn-\log_2(2k))/(\tau-1)$ Lagrangians, whose core has codimension above $cn-\log_2(2k)$;
- at fixed block size $\ell$ and $k\le n^3$, for every partition into blocks of at most $\ell$ qubits, a term of block entanglement about $cn/2$ ([[S44180]]).

Heuristic, not a theorem: inside a merged class, merging again at a smaller threshold does not help, because the distances are unchanged in the quotient $K_Q^\perp/K_Q$.

**Proof** (`README.md#01-agent-dual`, sections P2 to P4, with the integer-threshold corrections; NORM-BASED).
- The sector lemma (P2).
- A class frame from a Lagrangian $M_Q\supseteq K_Q$ (P3).
- Cross blocks of norm at most $\sqrt{s_Qs_{Q'}}2^{-\tau/2}$, block Schur test with $|\mathcal Q|\le k$ (P3).
- Greedy codimension $c_{Q\cup Q'}\le c_Q+c_{Q'}+\tau-1$ (P3).
- Random lists: $\Pr[\dim(S\cap L_t)\ge j]\le2^{-j(j-1)/2}$ and a union bound over $\binom k2$ pairs (P4).

## Evidence

Proof file above.

## History

- 2026-12-07 written by agent B (claim S42216, run 96, PR 197) as the successor of [[S46660]] after referee `02-referee-S46660` (Wrong at non-integer $\tau$); its required fixes 1 to 5 are applied here and in the proof file. Awaiting a referee.
- 2026-12-07 fresh-context referee `05-referee-S46663`: Correct with fixes; the Statement is true as written. It re-derived the sector lemma, the class frames, the Schur test (equality at $k=8$, $\tau=11$), the greedy recursion, and parts 3 and 4 (hand check $n=2$, $j=1$). Required fix applied in the Description: part 1 is the instance $\beta=1$, $T=\tau$ of Lemma 4 of the [[S45860]] proof file, and its Lemma 2 is credited with the per-class invariant. Optional fixes 1 to 4 applied (the $\frac{k^2}2$ in the proof file, the I3 remark, the block-size qualifier, the heuristic label). Status refereed.
