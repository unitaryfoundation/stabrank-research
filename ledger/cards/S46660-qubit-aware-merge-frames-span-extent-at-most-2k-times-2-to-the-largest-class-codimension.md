---
id: S46660
aliases: [S46660]
kind: theorem
title: qubit-aware merge frames - for a partition of the Lagrangians of k stabilizer states into classes whose cores have pairwise pairing rank at least 3 log2 k + 2, the span lies in a frame of at most k 2^c_max stabilizer states with Gram eigenvalues in [1/2, 3/2], c_max the largest core codimension; greedy merging gives c_Q <= min(n, (m_Q - 1)(tau - 1)), so EXT_lin holds on lists with short merge chains, generic lists included
status: deprecated
priority: normal
date: 2026-12-07
round: attacks/auto-S42216-dual-witnesses
uses: [S0001, S2301, S1710, S44620, S45180]
related: [S42216, S45860, S44180, S44421]
proofs: [attacks/auto-S42216-dual-witnesses/README.md#01-agent-dual]
referees: []
superseded_by: S46663
tags: [extent, rank-extent, conditioning, gram, stabilizer-geometry, NORM-BASED]
lean:
statement_sha: 0b0deb82dbb39640
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its Lagrangian, as in [[S44620]]. For isotropic $K_1,K_2\subseteq\mathbb F_2^{2n}$ let $a(K_1,K_2)$ be the rank of the symplectic pairing $K_1\times K_2\to\mathbb F_2$. Let $s_1,\dots,s_k$ ($k\ge1$) be unit stabilizer states on $n$ qubits, $V$ their span, and $\tau\ge3\log_2k+2$. For a partition $\mathcal Q$ of the set $\{L_{s_1},\dots,L_{s_k}\}$ put $K_Q=\bigcap_{S\in Q}S$ and $c_Q=n-\dim K_Q$, and call $\mathcal Q$ admissible if $a(K_Q,K_{Q'})\ge\tau$ for all distinct classes $Q,Q'$.
1. For every admissible $\mathcal Q$ there is a set $U$ of unit stabilizer states with $V\subseteq\mathrm{span}\,U$, $|U|\le k\,2^{c_{\max}}$ where $c_{\max}=\max_Qc_Q$, and every eigenvalue of the Gram matrix of $U$ in $[\frac12,\frac32]$. Hence $\xi(v)\le2k\,2^{c_{\max}}\|v\|^2$ for every $v\in V$.
2. Starting from singletons and repeatedly merging two classes $Q,Q'$ with $a(K_Q,K_{Q'})<\tau$ ends in an admissible partition with $c_Q\le\min(n,(m_Q-1)(\tau-1))$ for every class, $m_Q$ the number of Lagrangians in $Q$.
3. Let $\theta'>0$ and $\tau=\lceil3\log_2k\rceil+2$. If the greedy partition of part 2 has every class of at most $1+(\theta'n-\log_2(2k))/(\tau-1)$ Lagrangians, or if $\mathrm{codim}\bigcap_iL_{s_i}\le\theta'n-\log_2(2k)$, then $\xi(v)\le2^{\theta'n}\|v\|^2$ for every $v\in V$.
4. If $s_1,\dots,s_k$ are independent uniform stabilizer states and $j=n-\tau+1\ge1$, then with probability at least $1-k^22^{-j(j-1)/2}$ all classes of the greedy partition are singletons and $\xi(v)\le2k\|v\|^2$ on $V$.

## Description

**Relation to [[S45180]].** The same merge scheme and the same sector lemma ($\|\Pi_1\Pi_2\|^2\in\{0,2^{-a}\}$, $\dim(K_1+K_2)\le n+a$), with two changes of bookkeeping. The threshold $3\log_2k+2$ does not depend on the number $L$ of Lagrangians, and the bound is per class and capped by $n$. So the frame size depends only on the largest merged class: lists with any number of Lagrangians but short greedy chains, about $\theta'n/(3(2+\epsilon)\log_2n)$ Lagrangians per class at $k\le n^{2+\epsilon}$, satisfy the conclusion of [[S42216]]. A refinement, not a new method.

**What a counterexample to [[S42216]] must look like** (proof file, Proposition 4). A span of $k$ stabilizer states containing $v$ with $\xi(v)>2^{cn}\|v\|^2$ needs:
- $k\log_2(2k)>c^2n^2/144$, by [[S2301]](3);
- a greedy class of more than $1+(cn-\log_2(2k))/(\tau-1)$ Lagrangians, whose core has codimension above $cn-\log_2(2k)$, by part 1;
- for every partition into blocks of bounded size, a term of block entanglement about $cn/2$ ([[S44180]]).

Inside a merged class, merging again at a smaller threshold does not help, because the distances are unchanged in the quotient $K_Q^\perp/K_Q$.

**Proof** (`README.md#01-agent-dual`, sections P2 to P4; NORM-BASED).
- The sector lemma (P2).
- A class frame from a Lagrangian $M_Q\supseteq K_Q$ (P3).
- Cross blocks of norm at most $\sqrt{s_Qs_{Q'}}2^{-\tau/2}$, block Schur test with $|\mathcal Q|\le k$ (P3).
- Greedy codimension $c_{Q\cup Q'}\le c_Q+c_{Q'}+a$ (P3).
- Random lists: $\Pr[\dim(S\cap L_t)\ge j]\le2^{-j(j-1)/2}$ (P4).

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42216, run 96, PR 197, ids S46660-S46699); awaiting a referee.
- 2026-12-07 fresh-context referee `02-referee-S46660`: Wrong. Part 2 is false for non-integer $\tau$: merging at $a<\tau$ gives only $a\le\lceil\tau\rceil-1$ (counterexample $k=2$, $\tau=5.5$, $n=5$, $|0^5\rangle$ and $|+^5\rangle$, where $c_Q=5>4.5$), and part 4 is proved only for integer $j$. Everything else was confirmed, at integer $\tau$. Deprecated; superseded by [[S46663]], which takes $\tau$ an integer.
