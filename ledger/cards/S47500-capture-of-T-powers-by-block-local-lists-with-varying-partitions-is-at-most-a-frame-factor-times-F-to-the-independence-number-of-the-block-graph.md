---
id: S47500
aliases: [S47500]
kind: theorem
title: block-local lists with varying partitions - a span of k stabilizer states, each a product over its own partition into blocks of at most b qubits, captures at most min(2^|R|, (|R|+1)^((2^(b'+1)+2) ln k)) F^|R| of T^n for every R on which the block graph has components of at most b' qubits; in particular (alpha+1)^(6 ln k) F^alpha with alpha the independence number, so LOWCAP holds when alpha >= cn
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S44260-two-local-lists
uses: [S0001, S0040, S4550, S43860]
assumes: []
concludes: []
related: [S44260, S43861, S41800, S44061]
proofs: [attacks/auto-S44260-two-local-lists/README.md#03-proof-independent-set]
referees: [attacks/auto-S44260-two-local-lists/referees.md#04-referee-s47500]
superseded_by:
tags: [T-state, capture, lower-bound, restricted-model, block-product, approximate-rank, NORM-BASED]
lean:
statement_sha: 982c57bee40722c2
---

## Statement

Let $n,b,b'\ge1$, $k\ge1$ and $F=\cos^2(\pi/8)$. For $l=1,\dots,k$ let $\mathfrak B_l$ be a partition of $[n]$ into nonempty blocks of at most $b$ qubits, and $\phi_l=\bigotimes_{B\in\mathfrak B_l}w^{(l)}_B$ with each $w^{(l)}_B$ a stabilizer state on the qubits of $B$; the partitions may differ from term to term. Let $G$ be the graph on $[n]$ with an edge $\{i,j\}$, $i\ne j$, whenever $i$ and $j$ lie in a common block of some $\mathfrak B_l$, and let $R\subseteq[n]$ be a set such that every connected component of the induced graph $G[R]$ has at most $b'$ vertices. Then $V=\mathrm{span}\{\phi_1,\dots,\phi_k\}$ satisfies
$$\|P_VT^{\otimes n}\|^2\ \le\ \min\big(2^{|R|},\,(|R|+1)^{(2^{b'+1}+2)\ln k}\big)\,F^{|R|}.$$
In particular, with $\alpha(G)$ the independence number of $G$, $\|P_VT^{\otimes n}\|^2\le(\alpha(G)+1)^{6\ln k}F^{\alpha(G)}$.

## Description

[[S43860]] and [[S43861]] need one partition shared by all terms. Their Limits name the case of different partitions as open: "a union of two block-local lists with different partitions has no common block". This card handles it by measuring every qubit outside $R$ in the computational basis.
- Measuring loses nothing: the outcomes have weight $2^{-|J|}$ each, so the capture is at most the largest capture over the outcomes.
- After measuring, every term splits along the components of $G[R]$, so [[S43860]] applies on $R$ with blocks of at most $b'$ qubits.
- The fidelity $F^{|R|}$ of $T^{\otimes|R|}$ ([[S4550]]) finishes the proof.

Consequences:
- **LOWCAP for this class.** If $\alpha(G)\ge cn$ and $k\le n^A$, the capture is at most $2^{6A\ln n\log_2(n+1)}F^{cn}$, which is below $2^{-\eta n}$ for every $\eta<c\log_2(4-2\sqrt2)$ once $n$ is large. This is [[S44260]] for these lists at every polynomial length. Capture $1-\delta^2$ needs $\ln k=\Omega(\alpha(G)/\log n)$.
- **Few distinct partitions.** If the list uses at most $r$ distinct partitions, then $\Delta(G)\le r(b-1)$ and $\alpha(G)\ge n/(r(b-1)+1)$, so LOWCAP holds for constant $r$ and $b$. With one shared partition into pairs ($r=1$, $b=2$), $\alpha(G)\ge n/2$; [[S43861]] gives the stronger factor $F^n$ there.

Limits:
- The bound is useless when $G$ is dense, for example for $k$ random pairings, where $\alpha(G)=O(n\log k/k)$. Lists that mix many partitions remain open.
- The measurement wastes the qubits of $J$: it gains nothing from blocks that lie inside $J$, nor from the fidelity loss of entangled blocks. An entangled two-qubit stabilizer state has fidelity at most $\frac12<F^2$ with $T^{\otimes2}$.

## Evidence

Proof in `attacks/auto-S44260-two-local-lists/README.md#03-proof-independent-set`. It has three steps: the measurement split (orthogonal syndrome projectors, weights $2^{-|J|}$), the block-product structure on $R$ (cliques meet $R$ inside one component), and [[S43860]] with [[S4550]]. NORM-BASED.

## History

- 2026-12-09 stated and proved by agent E (run 141, claim PR 220).
- 2026-12-09 refereed Correct by a fresh-context referee (`04-referee-S47500.md`): measurement step, contraction of stabilizer states, cliques meeting $R$ in one component, the use of [[S43860]] (including $k'\le k$ and $k'=0$), the fidelity from [[S4550]], and the edge cases. Its two optional remarks were applied to the proof: the residual factor after contraction is a stabilizer state, and normalising does not change $V_\sigma$. Statement unchanged.
