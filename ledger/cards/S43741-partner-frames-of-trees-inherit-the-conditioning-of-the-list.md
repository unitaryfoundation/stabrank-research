---
id: S43741
aliases: [S43741]
kind: proposition
title: partner frames of trees inherit conditioning - for a tree of unit vectors joined at overlap 2^(-1/2), the orthogonal partners have lambda_min at most (1+sqrt2)(sqrt2+Delta) times lambda_min of any list of its nodes, and stabilizer edges have stabilizer partners
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-ill-conditioned-cluster
uses: [S0001]
assumes: []
concludes: []
related: [S42216, S42820, S43740, S43742, S42821]
proofs: [attacks/auto-S42216-ill-conditioned-cluster/README.md#02-partner-frames]
referees: [attacks/auto-S42216-ill-conditioned-cluster/referees.md#02-referee-s43741]
superseded_by:
tags: [barrier, conditioning, rebasis, chain, gram]
lean:
statement_sha: d7e807920743ae63
---

## Statement

A *partner tree* is a rooted tree on $N+1$ nodes with unit vectors $h_v$ and, for each non-root node $v$ with parent $p(v)$, a unit vector $u_v\perp h_{p(v)}$ and scalars $\alpha_v,\beta_v$ with $h_v=\alpha_vh_{p(v)}+\beta_vu_v$ and $|\alpha_v|=|\beta_v|=2^{-1/2}$; put $u_{\rm root}=h_{\rm root}$, and let $\Delta$ be the largest number of children of a node. Then:
1. $\mathrm{span}\{h_v\}=\mathrm{span}\{u_v\}$;
2. $\lambda_{\min}(G((u_v)_v))\le(1+\sqrt2)(\sqrt2+\Delta)\,\lambda_{\min}(G((h_v)_v))$;
3. for every list $\Lambda$ of unit vectors, each a unimodular multiple of $h_v$ for a distinct node $v$, $\lambda_{\min}(G((u_v)_v))\le(1+\sqrt2)(\sqrt2+\Delta)\,\lambda_{\min}(G(\Lambda))$;
4. if $h,h'$ are $n$-qubit stabilizer states with $|\langle h|h'\rangle|=2^{-1/2}$, the unit vector of $\mathrm{span}\{h,h'\}$ orthogonal to $h$ is, up to phase, a stabilizer state. Hence every tree of stabilizer states whose edges have overlap $2^{-1/2}$ is a partner tree with stabilizer partners.

Here $G(\cdot)$ is the Gram matrix of a list, partners counted with multiplicity.

## Description

Proof (`README.md#02-partner-frames`). $u=Rh$ with $R$ triangular, diagonal $\beta_v^{-1}$ and one entry $-\alpha_v/\beta_v$ per child. Its absolute row sums are at most $1+\sqrt2$ and its column sums at most $\sqrt2+\Delta$, so $\|R\|^2\le(1+\sqrt2)(\sqrt2+\Delta)$. A bottom eigenvector of $G(h)$ pulled back through $R^T$ gives (2), and Cauchy interlacing gives (3). For (4), a nonzero overlap forces the two signed stabilizer groups to agree in sign on their intersection $K$, with $|\langle h|h'\rangle|^2=|K|/2^n$. So $K$ has index $2$, its code is $\mathrm{span}\{h,h'\}$, and the $-1$ line of any $g\in S_h\setminus K$ in that code is the stabilizer state of $\langle K,-g\rangle$. For phase states $h'=c\,h\,i^{\pm f}$ the partner is $h(-1)^f$.

What it says. The re-basis step suggested for [[S42216]] ("order the list along a spanning tree of the close graph and replace each state by its orthogonal partner") cannot certify an ill-conditioned list from the partner list of a tree through it. For [[S40641]] or [[S43740]] (lists of phase states, joined by phase-state paths of polynomial length), every such tree with $N$ nodes has partner list $\lambda_{\min}\le(1+\sqrt2)(\sqrt2+N)2^{-L}$. The re-basis of [[S42820]] escapes only through repeated partners: in the tree $\psi_0-\dots-\psi_L$ with $B_k$ hung at $\psi_{k-1}$, the children $\psi_k$ and $B_k$ share the partner $u_k$. The partner list is then singular, as (3) requires, and S42820's frame is its de-duplication. A re-basis lemma along trees must therefore exploit coincident partners, or take its frame from states outside the list, as [[S43742]] asks.

## Evidence

`attacks/auto-S42216-ill-conditioned-cluster/README.md#02-partner-frames`.

## History

- 2026-12-02 created by agent E (claim S42216, pull request 121), status proved.
- 2026-12-02 refereed Correct with minor remarks by a fresh referee (`02-referee-S43741.md`): every step of (1)-(4) and both claims of "What it says" checked. Optional remarks applied to the proof in `README.md#02-partner-frames` (shorter scalar argument, edge data spelled out, path length $2(n+\binom n2)$ and the common-root tree, "consistent with (3)", inner-product normalisation). Statement unchanged.
