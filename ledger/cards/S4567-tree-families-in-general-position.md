---
id: S4567
aliases: [S4567]
kind: theorem
title: Tree families of rank-2 phases in general position at depth log2(s Delta) have s <= B <= 6s-4, with no independence of blocks
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4460, S4560, S4451]
assumes: []
concludes: []
related: [S4451, S4457, S4452, S4450]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U06.md]
superseded_by:
tags: [test-family, chain, sunflower, general-position, round40]
lean:
statement_sha: 96fe26a2034a85ce
---

## Statement

Let $\pi_i=(-1)^{a_ib_i}$, $i\le m$, with $a_i,b_i$ linear forms on $\mathbb F_2^n$, let $S\subseteq\{0,1\}^m$, $\phi_t=\prod_i\pi_i^{t_i}$. Say $\mathrm{GP}(S,D)$ holds if for all $t\ne t'$ in $S$, with $F=t\triangle t'$, $d=|F|$: for $d\le D$ the $2d$ forms $a_i,b_i$, $i\in F$, are linearly independent, and for $d>D$ the matrix $\sum_{i\in F}(a_ib_i^T+b_ia_i^T)$ has rank at least $2D$.

Let $T$ be a rooted tree on $s\ge2$ vertices with maximum degree $\Delta$, the $i$ indexing its edges, $S$ the set of edge sets of root paths, so that $\phi_v=\prod_{f\in\mathrm{path}(v)}\pi_f$. If $\mathrm{GP}(S,D)$ holds and $\theta:=\frac32s(1+\Delta)2^{-D}\le\frac12$, then the list is independent with $\lambda_{\min}\ge(1-\theta)/(1+\Delta)$ and
$$s\le\mathcal B(\mathrm{span}(\phi_v))\le\frac{3s-2}{1-\theta}\le6s-4.$$

## Description

Rank-$2$ edges need not live on independent blocks: only paths of length at most $D\approx\log_2(s\Delta)$ must be independent, and longer ones must have rank at least $2D$. So chains may wrap around bounded dimension, and S4451 does not apply. Proof: the tree kernel $G^0=(2^{-d(u,v)})$ has the explicit inverse $Q_{uu}=1+\frac13\deg u$, $Q_{uv}=-\frac23$ on edges, so $\lambda_{\min}(G^0)\ge(1+\Delta)^{-1}$ and $v^*Qv\le3s-2$ for unimodular $v$. Entries of $G-G^0$ vanish at distance at most $D$ and have modulus at most $\frac322^{-D}$ beyond. S4560(1) gives the upper bound and S4460(b) the lower one. The general kernel for $\rho\in(0,1)$ is in the note.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 5, Lemmas 5.1, 5.2, Theorem 5.3.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U06.md`): Minor. All steps hold, but Lemma 5.1 reads $\lambda_{\min}(G^0)$ from $\lambda_{\max}(Q)$ without $G^0\succ0$. Repair: $G^0$ is a Gram matrix of independent products, so positive semidefinite, and $QG^0=I$ makes it definite. |
- 2026-10-31 note: $D$ is a positive integer throughout, here and in S4568, S4569; the sealed text leaves this implicit. The positive definiteness of $G^0$ needed by Lemma 5.1 of the note is the one-line repair in `attacks/round40-conditioning/referee-U06.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
