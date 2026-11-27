---
id: S4564
aliases: [S4564]
kind: theorem
title: Arbitrary subsets of a product of conditioned alphabets have lambda_min at least 2^(-O(log^2 s)), independent of the number of blocks
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S3505, S4460, S4561, S4451]
assumes: []
concludes: []
related: [S4453, S4464, S4451, S4461, S4532]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U06.md]
superseded_by:
tags: [free-list, conditioning, tower, tensor, round40]
lean:
statement_sha: c59f6757f48f6294
---

## Statement

Let $Y_1,\dots,Y_m$ be independent finite probability spaces, $\mathcal P_i=(p_{i,1},\dots,p_{i,a_i})$ unimodular functions on $Y_i$ with Gram matrix $\Gamma_i$, $S\subseteq\prod_i[a_i]$ with $|S|\le s$, and $\phi_t=\prod_ip_{i,t_i}$ for $t\in S$. For a letter $b$ of $\mathcal P_i$ let $\rho_b^2=\sum_{c\ne b}|(\Gamma_i)_{bc}|^2$ and $\lambda_b$ the least eigenvalue of the Schur complement of $\Gamma_i$ at $b$. Suppose $a_i\le a$ for all $i$ and $(1+\rho_b^2)/\lambda_b\le\gamma$ for all $b$ and all $i$ with $a_i\ge2$, where $a\ge2$, $\gamma\ge1$. Put $\ell(1)=1$, $\ell(0)=0$, $\ell(s)=1+(s-1)\gamma\,\ell(\lfloor(1-\frac1a)s\rfloor)$ for $s\ge2$. Then the Gram matrix of $(\phi_t)_{t\in S}$ has $\lambda_{\min}^{-1}\le\ell(s)$, whatever $m$ is, and $\ell(s)\le(\gamma s)^{\lceil\log_{a/(a-1)}s\rceil}$.

For $a=2$, $\log_2\ell(s)\le\frac12\log_2^2s+(\log_2\gamma+\frac12)\log_2s$. If all alphabets are $(1,p_i)$ with $p_i$ nonconstant $\mathbb Z_4$-quadratic phases, $\gamma\le3$ holds, so $\lambda_{\min}\ge2^{-\frac12\log_2^2s-2.09\log_2s}$ and $\log_2\mathcal B(\mathrm{span}(\phi_t))\le\frac12\log_2^2s+3.09\log_2s$.

## Description

The recursion that S4465, S4452 and S4394 lack on product families: it holds for every set $S$, not only down-sets as in S4464, and does not see $m$. S4453 is the density analogue. Since $\gamma\le a/\lambda_{\min}(\Gamma_i)$, it covers tensor powers of the alphabet of S4532 and all their subsets. A singular alphabet breaks it: S4461(2) has five letters with one relation and $\lambda_{\min}\le4^{-(s-1)/3}$. So on these spans $\lambda^*(V)$ of round 40 is far above $2^{-s^c}$, and short exact relations in a block are the only enemy.

Proof. By S4561(2) restrict to at most $s-1$ coordinates on which $S$ stays injective (greedy refinement). Peel one coordinate: with the most frequent letter first, Gram-Schmidt on the alphabet gives $L(S)\le L(\bar S)+\gamma L(S')$, $L=\lambda_{\min}^{-1}$, $\bar S$ the projection, $S'$ the projected words with a non-majority letter, $|S'|\le\lfloor(1-\frac1a)|S|\rfloor$. Sum over the coordinates and induct on $s$. The bound on $\gamma$ for $(1,p)$ is $(1+\eta^2)/(1-\eta^2)$ with $\eta=|\mathbb Ep|\le2^{-1/2}$ by S3505 at $J=[n]$. The bound on $\mathcal B$ is $K\le s/\lambda_{\min}$.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 4, Lemma 4.1, Theorem 4.2, Corollary 4.3, with checks at $s=2$, the tower, the star and S4532.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U06.md`): Correct. Lemma 4.1 rechecked line by line, including the Schur identity; refinement gives $r\le\lvert S\rvert-1$; $\ell$ is nondecreasing; the closed forms follow from the recursion; $\gamma\le3$ from S3505 at $J=[n]$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
