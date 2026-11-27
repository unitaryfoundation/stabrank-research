---
id: S4569
aliases: [S4569]
kind: theorem
title: Locally free class - lists Gram-close to a free list have log2 B at most (1/2) log^2 s + O(log s), and small decompositions of delta_0 are far from every free list
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4460, S4560, S4564, S4567]
assumes: []
concludes: []
related: [S4568, S0067, S4532, S4509]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U07.md]
superseded_by:
tags: [free-list, general-position, delta-0, structure, round40]
lean:
statement_sha: 77be3bc85c3400ce
---

## Statement

Let $\Phi=(\phi_j)_{j\le s}$ be unimodular functions and $\Phi^0$ a list of $s$ unit vectors with $\lambda_{\min}(\Phi^0)^{-1}\le\ell_0<\infty$, and $|\langle\phi_j,\phi_k\rangle-\langle\phi^0_j,\phi^0_k\rangle|\le\epsilon$ for all $j,k$, with $s\epsilon\le\frac1{2\ell_0}$. Then $\lambda_{\min}(\Phi)^{-1}\le2\ell_0$ and $\mathcal B(\mathrm{span}\,\Phi)\le2s\ell_0$. Consequently:

1. With $\ell_*$ the function $\ell$ of S4564 at $a=2$, $\gamma=\frac53$, and $\mathrm{GP}(S,D)$ of S4567 for any $S\subseteq\{0,1\}^m$ with $|S|=s$: if $2^D\ge3s\ell_*(s)$, then $\log_2\mathcal B(\mathrm{span}(\phi_t)_{t\in S})\le\frac12\log_2^2s+2.24\log_2s+1$.
2. Let $\delta_0\in\mathrm{span}\,\Phi$ on $\mathbb F_2^n$ with $\Phi$ a list of $s\ge2$ phases, $s<2^{\sqrt{2n}-4}$, and let $\Phi^0$ be a free list of S4564 with $s$ terms and alphabets $(1,p_i)$ with $p_i$ nonconstant $\mathbb Z_4$-quadratic phases, on any number of blocks. Then $|\langle\phi_j,\phi_k\rangle-\langle\phi^0_j,\phi^0_k\rangle|>(2s\ell(s))^{-1}$ for some $j,k$, with $\ell$ of S4564 at $a=2$, $\gamma=3$.

## Description

The widest class of this round's line M03: any $s$ products of rank-$2$ phases, any set of exponents, any number of generators, no relation among fewer than about $\frac12\log_2^2s$ generators on differences and rank at least $2D$ on longer ones. There $\log_2\mathcal B$ is polylogarithmic against the universal $\sqrt{s\log s}$. Clause 2 says a polynomial decomposition of $\delta_0$ must differ from every free list by at least $2^{-O(\log^2n)}$ in some Gram entry: it needs relations no block system sees. The gadget S4532 is consistent with this: its $s=7$, $n=6$ lie outside the range $s<2^{\sqrt{2n}-4}$. Proof: S4560(1) at $\theta=\frac12$, then $K\le s/\lambda_{\min}$. Clause 1: the free list with means $\frac12$ has Gram matrix $2^{-|t\triangle t'|}$, entries differ by at most $\frac322^{-D}$ as in S4567. Clause 2: otherwise $2^n\le2s\ell(s)$ by S4460(e), and $\log_2\ell(s)\le\frac12\Lambda^2+2.09\Lambda$ with $\Lambda=\log_2s$ forces $\Lambda\ge\sqrt{2n}-3.1$.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 6, Theorem 6.1, Corollaries 6.2, 6.3.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U07.md`): Correct. Row sum gives $\|G-G^0\|\le s\epsilon$, then $\theta=\frac12$. Constants: $\log_2\frac53+\frac32<2.24$ and $\log_23+\frac32<3.09$. Clause 2 contradicts $K(0)=2^n$ throughout $\Lambda<\sqrt{2n}-4$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
