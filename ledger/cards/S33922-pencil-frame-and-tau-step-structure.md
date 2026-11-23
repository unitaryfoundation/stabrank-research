---
id: S33922
aliases: [S33922]
kind: proposition
title: Gamma(a,b) = subspace rank of W_a (x) span{e_i} unifies tau_3 = Gamma(3,.) and sigma = Gamma(.,2); every hyperplane of the tau-pencil costs tau(l-1); if tau(l) = tau(l-1)+1 no zero hyperplane is a coordinate one, and for l >= 3 these are the only Pauli-symmetric hyperplanes
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0373, S33623, S33920, S33921]
related: [S33342, S33460, S33624, S33923, S0317]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md]
referees: []
superseded_by: S34070
tags: [W-state, pencil, genericity, structure]
lean:
statement_sha: 3817ea391b923518
---

## Statement

Let $\Gamma(a,b)=\chi_{\rm sub}(W_a\otimes\mathrm{span}\{|e_1\rangle,\dots,|e_b\rangle\})$. (a) $\tau_3(\ell)=\Gamma(3,\ell)$, $\sigma(b)=\Gamma(b,2)$, $\Gamma(a,b)\ge\gamma(a,b)$, $\Gamma(1,b)=\Gamma(2,b)=b$, and $\Gamma(a,b)=\chi(W_a\otimes\sum_it_i|e_i\rangle)$ for $t$ linearly independent over $\mathbb Q(i)$. (b) For every hyperplane $H\subset\mathbb C^\ell_{(1)}$, $\chi_{\rm sub}(W_3\otimes H)\ge\tau_3(\ell-1)$. (c) If $\tau_3(\ell)=\tau_3(\ell-1)+1$, then in every minimal family of $W_3\otimes\mathbb C^\ell_{(1)}$ every zero hyperplane ([[S33921]]) is a $\mathbb Q(i)$-rational non-coordinate hyperplane $H$ with $\chi_{\rm sub}(W_3\otimes H)=\tau_3(\ell-1)$. (d) For $\ell\ge3$, the coordinate hyperplanes are the only hyperplanes $H$ with $W_3\otimes H$ inside an eigenspace of a Hermitian Pauli.

## Description

(a) CNOT on the pencil register as in [[S33623]](c); rationality as in [[S33623]](a). (b) Restrict a coordinate where the normal of $H$ is nonzero. (c) A coordinate zero $\{\theta_k=0\}$ is cheap and $Z_k$-symmetric, and [[S33921]](c) would make $\mathbb C\,W_3\otimes|e_k\rangle$ a stabilizer line. (d) $W_3$ is no eigenvector of a nontrivial Pauli on $L$ (after the parity map it is $g=(1,1,1,0)$). A Pauli on the pencil register maps $|e_i\rangle$ to $|e_i+a\rangle$, so $|a|\le2$, and $|a|=2$ allows only a 2-dimensional $H$. Consequence: at $\ell=2$ the cheap symmetric zeros are the four stabilizer points (this reproves $\tau_3(2)=4$). At $\ell\ge3$ the symmetry method is exhausted. The step $\tau_3(\ell)\ge\tau_3(\ell-1)+2$ is equivalent to: no cheap non-coordinate rational hyperplane completes to the whole pencil by one more stabilizer state. Q$\tau$ is [[S33624]].

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Sections 43.1 and 43.3 (Corollary 43.4).

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34070 (referee).
