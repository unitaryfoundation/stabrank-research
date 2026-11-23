---
id: S33921
aliases: [S33921]
kind: lemma
title: zero-hyperplane lemma - in a minimal spanning family of a rational subspace U each coefficient functional vanishes on a Q(i)-rational hyperplane H_j with subspace rank <= r - 1; a cheap Pauli-symmetric H_j forces Pi^{-eps}_P U to be a stabilizer line
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33920]
related: [S33460, S33461, S33342, S33922, S33924]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md]
referees: [attacks/round52-first-rungs/48-referee-43.md]
superseded_by:
tags: [pencil, genericity, structure, lower-bound]
lean:
statement_sha: 465b593342c05fe8
---

## Statement

Let $U$ have a basis with entries in $\mathbb Q(i)$ and let $F=\{s_1,\dots,s_r\}$ be stabilizer states whose span $V$ contains $U$, with $r=\chi_{\rm sub}(U)$ (the least possible). Then: (a) $F$ is linearly independent, $u=\sum_jc_j(u)s_j$ with unique linear $c_j\ne0$, and $H_j=\ker c_j$ is a $\mathbb Q(i)$-rational hyperplane of $U$; (b) $\chi_{\rm sub}(H_j)\le r-1$, so $\chi_{\rm sub}(U)\ge1+\min_H\chi_{\rm sub}(H)$ over rational hyperplanes $H$ of $U$; (c) if $\chi_{\rm sub}(H_j)=r-1$ and $PH_j=\varepsilon H_j$ pointwise for a Hermitian Pauli $P$, then $\Pi^{-\varepsilon}_PU\subseteq\mathbb C\,\Pi^{-\varepsilon}_Ps_j$.

## Description

(a) Minimality and Cramer's rule. (c) $F\setminus\{s_j\}$ is a minimal family of $H_j$, so [[S33920]] puts it in the $\varepsilon$-eigenspace of $P$. This separates the two ingredients of [[S33460]]: counting (b), and rigidity at cheap symmetric zeros (c). In [[S33460]], $U=\mathbb C^2\otimes W_b$, the zero is a stabilizer point and $\Pi^-_PU=\mathbb C\varphi^\perp\otimes W_b$ is no stabilizer line. Uses: the $\tau$ step ([[S33922]]) and the zero-point inequality for $\sigma$ ([[S33924]]). Rationality of the zeros is the arithmetic rigidity of [[S33461]].

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Lemma 43.3.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/48-referee-43.md (fixes listed there).
