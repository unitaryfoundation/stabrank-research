---
id: S46581
aliases: [S46581]
kind: theorem
title: barrier - random rotation walks of k steps on m qubits have no Pauli fixing more than 3(m + ceil(log2(k+1)) + 3) states, are geodesic on segments of length m - O(log k), and need (l_0+1)/(2(2d+1)) centres to be thickened at radius d, yet are well-conditioned; so heavy-or-thick node dichotomies for MESO are false
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42125-qubit-budget-frames
uses: [S0001, S44620, S46060, S45420, S45940]
related: [S42125, S45860, S42821]
proofs: [attacks/auto-S42125-qubit-budget-frames/README.md#01-agent-qubit-budget]
referees: [attacks/auto-S42125-qubit-budget-frames/referees.md#03-referee-s46581]
superseded_by:
tags: [extent, rank-extent, conditioning, barrier, NORM-BASED]
lean:
statement_sha: 0bf29b01992b127f
---

## Statement

Let $k\ge1$ and $m\ge\max\{2\lceil\log_2(k+1)\rceil+24,\ 3\log_2(k+1)+3\}$, and put $\ell_0=m-\lceil\log_2(k+1)\rceil-3$. Let $\psi_0,\dots,\psi_k$ be a rotation walk on $m$ qubits ([[S46060]]) from a fixed stabilizer state $\psi_0$, with independent uniformly random signed Paulis $P_0,\dots,P_{k-1}$, and let $L_t$ be the Lagrangian of $\psi_t$. With probability at least $\frac12$, all of the following hold.
1. Every eigenvalue of the Gram matrix of $(\psi_0,\dots,\psi_k)$ lies in $[\frac1{10},6]$.
2. Every Hermitian Pauli other than $\pm I$ has at most $3(m+\lceil\log_2(k+1)\rceil+3)$ of the $\psi_t$ as $\pm1$ eigenvectors.
3. $D(L_s,L_t)=|s-t|$ whenever $|s-t|\le\ell_0$.
4. If $k\ge\ell_0$, then for every $d\ge0$, every set $\mathcal S$ of Lagrangians with $\min_{\Lambda\in\mathcal S}D(L_t,\Lambda)\le d$ for all $t$ has $|\mathcal S|\ge(\ell_0+1)/(2(2d+1))$.

## Description

**What it rules out.** In the regime of [[S42125]], $k=m^{2-\epsilon}$, take $m$ large. Then:
- no Pauli fixes more than $3m+O(\log m)$ of the states, which is a fraction $(3+o(1))m^{-1+\epsilon}$ of the list and fewer than $m^{1+\delta}$ for every $\delta>0$;
- thickening at radius $m^{1-\epsilon}$ needs at least $(1-o(1))m^\epsilon/4$ centres, where the size bound of [[S45420]](2) exceeds $2^{\Omega(m)}$;
- yet the list is its own well-conditioned frame (item 1).

So a splitting proof of MESO cannot use a node dichotomy of the form "a heavy Pauli, or a thickening around few centres". It needs a leaf certified by Gram structure.

**What is new.** The psi-chain of [[S42821]] already gives a well-conditioned list in the MESO regime with no heavy Pauli. The new content is item 4: random walks are also far from every family of few centres. This extends [[S45940]] (the heavy count of [[S45860]] is sharp, on lists near one Lagrangian) in the same direction. Item 1 is [[S46060]](3). Item 4 bounds the input to the method of [[S45420]], not the size of every frame.

**Proof** (`README.md#01-agent-qubit-budget`, Theorem 3; NORM-BASED).
- A rotation acts on Lagrangians by the transvection $v\mapsto v+\langle v,q\rangle q$.
- A fixed $p\ne0$ stays in $L_{t+1}$ with conditional probability $\frac12$ and enters with probability at most $2^{-m}$. Union bounds over runs and triples of entry times give item 2.
- Item 3 follows from the geodesic criterion of [[S46060]](1) and a union bound over subsets.
- Item 4 follows from the triangle inequality on geodesic segments.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42125, run 94, PR 195).
- 2026-12-07 refereed by a fresh-context referee (`03-referee-S46581.md`): Correct. The referee re-derived every step; the failure probabilities sum to $\frac13$. Required fixes, none in the Statement, all applied:
  - credit [[S42821]] in the Description, so that item 4 is the new content;
  - drop S46542 (open PR 194) from `related`, since novelty against it was not checked here;
  - the entry probability is "at most $2^{-m}$", in the Description and in the proof file.

  Status refereed.
