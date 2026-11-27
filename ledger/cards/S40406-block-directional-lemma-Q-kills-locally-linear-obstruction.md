---
id: S40406
aliases: [S40406]
kind: lemma
title: Block-Directional Lemma Q - random stabilizer contraction on R eliminates locally-linear far terms at additive cost O(sqrt log N) (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36820, S40603]
assumes: []
concludes: []
related: [S37745, S40407]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: [attacks/round62-dicke-beyond-32-25/06-referee-01.md]
superseded_by:
tags: [uncertainty-principle, directional, closure, contraction, NORM-BASED]
lean:
statement_sha: 96ee1ac5acbf88a9
---

## Statement

Let $W=W_B\times\mathbb F_2^R$ where $W_B\subseteq\mathbb F_2^B$ is an affine subspace of dimension $D_E$ with direction space $E$, and let $\tau,r\ge0$, $N,G\ge1$ be integers. Let $f=\sum_{i=0}^rh_i$ on $W$ where each $h_i:W\to\mathbb C$ is invariant under $L_i\times\{0\}$ for a subspace $L_i\le E$ of codimension at most $\tau$ in $E$ (with arbitrary $y$-dependence on $\mathbb F_2^R$). Let $g_1,\dots,g_N$ be stabilizer states on $W$ (identified affinely with $\mathbb F_2^{D_E}\times\mathbb F_2^R$) satisfying $\delta_E^{\pm}(g_j):=D_E-\dim(L_{g_j}\cap(\mathcal X_E\times\{0\}))\ge\tau+G$ for all $1\le j\le N$. If $f+\sum_{j=1}^Nc_jg_j\equiv0$ on $W$ for some $c_j\in\mathbb C$ and $G>\Lambda(N)-4+\log_2(r+1)+\lceil\sqrt{2\log_2(4N)}\rceil$ ($\Lambda$ of [[S36660]]), then $f\equiv0$ on $W$.

## Description

Upgrades Lemma QE ([[S37745]](a)) by replacing the pure-$B$ radical condition $\ell_B$ with the full directional $X$-codimension $\delta_E^{\pm}$, completely eliminating locally-linear far terms ($w/u=(-1)^{x_B\cdot My}$, which had $\ell_B=0$ but large $\delta_E^{\pm}$). Moreover, the near summands $h_i$ require no stabilizer or sparsity assumption on $R$.

Proof: if $f\not\equiv0$, pick $x_0\in W_B$ with $v_0:=f(x_0,\cdot)\not\equiv0$ on $\mathbb F_2^R$. By [[S40405]](b) with $t=\lceil\sqrt{2\log_2(4N)}\rceil+1$, a random stabilizer state $|\varphi\rangle$ on $R$ satisfies both $\langle\varphi|v_0\rangle\ne0$ (prob $>1/2$) and $\dim(W_{g_j}\cap L_\varphi)\le t-1$ for all $j\le N$ (prob $\ge 3/4$) simultaneously with prob $>1/4$. Contracting the identity with $\langle\varphi|_R$ leaves $f_\varphi(x_0)\ne0$, preserves $L_i$-invariance of each $h_{i,\varphi}$, and by [[S40405]](a) gives $\dim\mathrm{Inv}(\langle\varphi|_Rg_j)\le\dim(L_{\langle\varphi|_Rg_j}\cap\mathcal X_E)\le D_E-\tau-(G-t+1)$ for every nonzero contraction. Lemma Q ([[S36820]]) on $W_B$ forces $f_\varphi\equiv0$, contradiction. NORM-BASED via [[S36820]] and [[S2303]](2).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.5 (Lemma 1.7).

## History

- 2026-11-25 created in round 62 by line 01.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
