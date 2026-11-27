---
id: S35221
aliases: [S35221]
kind: lemma
title: random-phase shadows - a rank-K vector on the weight-2 layer has at most 8K vertices; on the weight-3 layer at most 32K vertices, pair shadow at most 8 S_2(2K), links at most S_2(K), codegrees at most 2K
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S33171]
assumes: []
concludes: []
related: [S35222, S35223]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: [attacks/round53-pg/05-referee-01.md]
superseded_by:
tags: [support-rank, ladder, third-layer, second-layer]
lean:
statement_sha: 6d1b2cc76d27e3ac
---

## Statement

For a vector $g$ on $n$ qubits supported on $\Lambda_k=\{x:|x|=k\}$, let $H(g)=\{\sigma\subseteq[n]:|\sigma|=k,\ g(\mathbf 1_\sigma)\ne0\}$, $V(g)=\bigcup H(g)$, $H_i=\{\sigma\setminus\{i\}:i\in\sigma\in H(g)\}$ and $\partial_2H=\{\rho:|\rho|=2,\ \rho\subseteq\sigma\in H(g)\}$. Let $S_j(K)$ be the largest $|H(h)|$ over nonzero vectors $h$ supported on $\Lambda_j$ (any $n$) with $\chi(h)\le K$. If $\chi(g)\le K$, then $|H_i|\le S_{k-1}(K)$ for every $i$. For $k=2$, $|V(g)|\le4S_1(K)$. For $k=3$, $|V(g)|\le8S_1(2K)$, $|\partial_2H|\le8S_2(2K)$, and every pair lies in at most $S_1(K)$ triples of $H(g)$.

## Description

Links come from $\langle1|_i$. For vertices and shadows: put each qubit in $L$ with probability $\frac12$, otherwise in $R$ with a uniform phase $\omega_j\in\{\pm1,\pm i\}$. Apply $\bigotimes_{j\in R}(\langle0|+\omega_j\langle1|)$, then project onto $L$-weight exactly $j$ with Pauli and mod-4 projectors: $\frac12(1-Z^{\otimes L})$; $\frac12(1-iS^{\otimes L})$ on odd; $\frac12(1-S^{\otimes L})$ on even. The rank grows by at most a factor $2$. The value at $\mathbf 1_\rho$ is a nonzero multilinear polynomial of degree $k-j$ in variables that take each value with probability $\le\frac12$, so it is nonzero with probability $\ge2^{-(k-j)}$. With $\Pr[\rho\subseteq L]=2^{-j}$, every $\rho$ in the $j$-shadow survives with probability $\ge2^{-k}$. Combined with $S_1(K)=2K$ ([[S35220]]): $|V|\le8K$ at layer 2 and $|V|\le32K$ at layer 3.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.3, Lemma 1.4.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
