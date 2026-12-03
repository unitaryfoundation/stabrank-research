---
id: S45022
aliases: [S45022]
kind: theorem
title: EXPFLOOR holds - every linearly independent list of k unit stabilizer states, on any number of qubits, has Gram det >= pi^k/(4^k k!) and lambda_min >= pi^k/(e 4^k k!) >= e^(-1) (pi/(4k))^k, by Minkowski on the Barnes-Wall lattice
status: refereed
date: 2026-12-03
round: attacks/auto-S44780-product-gram-floor
uses: [S0001]
assumes: []
concludes: []
related: [S44780, S44621, S44580, S44782, S44783, S44781, S45021, S43822]
proofs: [attacks/auto-S44780-product-gram-floor/README.md#04-barnes-wall-floor]
referees: [attacks/auto-S44780-product-gram-floor/referees.md#05-referee-s45022]
superseded_by:
tags: [conditioning]
lean:
statement_sha: 22c580ce8b4b4529
---

## Statement

Let $s_1,\dots,s_k$ ($k\ge1$) be linearly independent unit stabilizer states on $n$ qubits ([[S0001]]), for any $n\ge1$, and let $G=(\langle s_j|s_l\rangle)_{j,l}$ be their Gram matrix. Then
$$\det G\ge\frac{\pi^k}{4^k\,k!}\qquad\text{and}\qquad\lambda_{\min}(G)\ge\frac{\pi^k}{e\,4^k\,k!}\ge e^{-1}\Big(\frac{\pi}{4k}\Big)^k\ge2^{-3k^2}.$$
In particular, the conjecture EXPFLOOR ([[S44780]]) holds with $A=3$ and $C=2$.

## Description

**Proof** (NORM-BASED).
1. Let $\varphi=1+i$. The lattices $L_0=\mathbb Z[i]$ and $L_{n+1}=\{2^{-1/2}(u,u+\varphi v):u,v\in L_n\}$, split at the first qubit, are $\mathbb Z[i]$-modules with minimum norm 1. Up to scaling, they are the complex Barnes-Wall lattices.
2. Every Pauli $P$ preserves $L_n$ and satisfies $(P-I)L_n\subseteq\varphi L_n$. By induction on the first-qubit splitting of a stabilizer state, every unit stabilizer state lies in $L_n$ after multiplication by a unit scalar.
3. The phase-corrected $s_j$ and $is_j$ generate a rank-$2k$ sublattice with minimum at least 1. Its covolume is $\det G$, since the realification doubles every eigenvalue. Minkowski's convex body theorem gives $\det G\ge V_{2k}/4^k$, and AM-GM on the eigenvalues, which sum to $k$, gives $\lambda_{\min}\ge\det G/e$.

**Literature.** This is not new against the literature. Kalra and Sinha (arXiv:2503.04101, Theorem 1; accepted in Quantum, 2026) bound $\|c\|_1\le\sqrt e(2k)^{(2k+1)/2}$ for unit vectors $\sum_jc_js_j$, which gives $\lambda_{\min}\ge e^{-1}(2k)^{-(2k+1)}$ by the same Minkowski mechanism. They import the description of the Barnes-Wall minimal vectors from Kliuchnikov and Schönnenbeck (2024). The proof here is self-contained and has a better constant. Mehraban and Tahmasbi (arXiv:2410.24202, Lemma 4.1) prove only $\lambda_k^*>0$, by compactness. Their conjecture $\delta_k\ge2^{-k}/C$ concerns the stabilizer fidelity of rank-$k$ states, not $\lambda_k^*$. [[S2305]] (Sinha and Lovitz) resolves it.

**Where it leaves the neighbours.**
- It replaces the doubly exponential floor of [[S44621]]. Its consequences in S44621(2) hold with $c(k)=\pi^k/(e4^kk!)$.
- The code route [[S44781]], [[S44783]] is no longer needed for EXPFLOOR. CODE remains an open question of its own.
- On product lists, [[S45021]] gives $e^{-1}2^{-(k-1)^2}$. That is better only for $k\le2$; from $k=3$ on, this card's bound is the stronger one.
- With [[S44580]], $\log_2(1/\Lambda(k))$ lies between $\log_2(2^k-1)$ and $k\log_2k+0.35k+1.45$. Whether it is linear is open.
- The floor is exponential, so it does not give the polynomial conditioning that [[S43822]] asks for.

## Evidence

`attacks/auto-S44780-product-gram-floor/README.md#04-barnes-wall-floor` (Lemma A, Theorem B).

## History

- 2026-12-03 proved by agent D (claim PR #156, ids S45020-S45059).
- 2026-12-03 Description corrected. The conjecture of Mehraban and Tahmasbi is on the fidelity $\delta_k$, not on $\lambda_k^*$, and [[S2305]] resolves it. The Statement is unchanged.
- 2026-12-03 refereed: fresh-context referee, verdict Correct, no fixes required. It redid the Pauli generators, every case of the stabilizer containment, and the hand tests on $|0\rangle$, $|+\rangle$, $|{+}i\rangle$, a 2-qubit graph state and $(|00\rangle+i|11\rangle)/\sqrt2$. It also checked the Minkowski covolume and the full constant chain.
