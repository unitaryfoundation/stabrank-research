---
id: S37744
aliases: [S37744]
kind: lemma
title: local Lemma Q - f vanishes at y once the gap beats sqrt of (pieces through y plus 2^x times the mean multiplicity) times N^o(1), instead of sqrt N (NORM-BASED)
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S2303, S35820, S36660, S36820, S37382]
assumes: []
concludes: []
related: [S37742, S37745]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md]
referees: [attacks/round57-layer-three/07-referee-03.md]
superseded_by:
tags: [uncertainty, closure, NORM-BASED, third-layer]
lean:
statement_sha: 0d8d2ff850145eac
---

## Statement

In the setting of Lemma Q ([[S36820]]) — $W$ a flat of dimension $D$, $f=\sum_{i=0}^rh_i$ with each $h_i$ invariant under a subspace of $V_W$ of codimension $\le\tau$, stabilizer pieces $g_j=\psi_j\mathbf 1_{P_j}$ ($j\le N$) with $\dim\mathrm{Inv}\,\psi_j\le D-\tau-G$, and $f+\sum_jc_jg_j\equiv0$ on $W$ — let $y\in W$, $\mu(y)=|\{j:y\in P_j\}|$, $M=|W|^{-1}\sum_j|P_j|$, $\rho=\lceil\sqrt{2\log_2(16N)}\rceil+1$. If an integer $x\le D-2$ satisfies $\tau+\log_2(r+1)+12\sqrt{s\log_2(2s)}<x\le\tau+G-3-\lceil\log_2N\rceil$ with $s=\lceil4(\mu(y)+2^xM)\rceil2^{\rho-1}$, then $f(y)=0$. Consequently, in Theorem AC ([[S37382]]) after the frame change, with $\mu^*=\max_{y\in Y_B}|\{w\in F:y\in A_w\}|$ and $M^*=\sum_{w\in F}2^{d_w-N_q}$ over the far family $F$, the annulus width $H_n$ may be replaced by any integer $H>7+\log_2n+\lceil\log_2K\rceil+12\sqrt{s\log_2(2s)}$, $s=\lceil4\mu^*+2^{\rho+H+4}M^*\rceil2^{\rho_K-1}$, $\rho_K=\lceil\sqrt{2\log_2(16K)}\rceil+1$.

## Description

Lemma Q with the random subflat taken through the point $y$: a piece not containing $y$ meets $y+V_X$ with probability $\le|P_j|2^{x-D}$, so only pieces through $y$ and the total mass of the others enter the uncertainty principle [[S2303]](2); $N$ enters only through the union bound ($\log_2N$) and $2^\rho=N^{o(1)}$. This is the brief's local threshold: pieces of codimension $\ge x+\log_2N$ are negligible. Limits (PROVED in the file): in the full frame of $u$, $w$ is thin only if $\dim(L_w\cap M_u)$ is large, $M_u$ the co-Lagrangian of the frame ($\dim(L_w\cap M_u)\le\delta(u,w)$), a non-generic condition, and nothing known bounds $\mu^*,M^*$ for $W$-products; and by S37742(iii) even $\mu^*+2^{\rho+H}M^*=K^{o(1)}$ at every stage would give only $\frac74$ at layer 3.

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.4 (Lemma QL, Corollary QL1, limits).

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/07-referee-03.md (fixes listed there).
