---
id: S38604
aliases: [S38604]
kind: theorem
title: Linear kernel law - for a stabilizer span V containing Theta and any distribution of admissible maps, dim V >= q h + E dim(V cap ker F); the kernel splits into kills, merges and higher dependences and is superadditive over direct sums; contains RB and the S38252 gain law
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S38600]
assumes: []
concludes: []
related: [S38332, S38252, S38250, S38331, S38605, S38607, S38601]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: []
superseded_by: S38820
tags: [W-tower, kernel, merge, averaging, gain-law]
lean:
statement_sha: 1152a6aef1a53fd0
---

## Statement

Let $V$ be a linear space spanned by stabilizer states, $\Theta\in V$, $h\ge0$, and $\mathcal D$ a probability distribution on a finite set of linear maps each sending every stabilizer state to a stabilizer state or $0$; put $q=\Pr_{F\sim\mathcal D}[\chi(F\Theta)\ge h]$. Then:
(i) $\dim V\ge q\,h+\mathbb E_{F\sim\mathcal D}\dim(V\cap\ker F)$;
(ii) if $T$ is a basis of $V$ consisting of stabilizer states, then for every such $F$, $\dim(V\cap\ker F)=|\{t\in T:Ft=0\}|+(N-\rho)+(\rho-\dim F(V))$, where $N$ is the number of $t\in T$ with $Ft\ne0$ and $\rho$ the number of distinct one-dimensional subspaces containing a nonzero $Ft$, and all three terms are $\ge0$;
(iii) if $U_1,\dots,U_k\subseteq V$ are subspaces whose sum is direct, then $\dim(V\cap\ker F)\ge\sum_l\dim(U_l\cap\ker F)$;
(iv) if $\mathbb E_{F\sim\mathcal D}\dim(V\cap\ker F)\ge(\delta'+1-q)\dim V$, then some $F$ in the support of $\mathcal D$ with $\chi(F\Theta)\ge h$ has $\dim(V\cap\ker F)\ge\delta'\dim V$.

## Description

Proof: rank-nullity for each $F$, averaged, with $\mathbb E\dim F(V)\ge qh$ by S38600; (ii) identify $V$ with $\mathbb C^T$, the kernel contains the killed coordinates and the quotient is the relation space of the surviving images, of dimension $N-\dim F(V)$, and $\rho\ge\dim F(V)$; (iii) the $U_l\cap\ker F$ lie in $V\cap\ker F$ and their sum is direct; (iv) $\mathbb E[\mathbf 1_{\rm good}\dim\ker]\ge\mathbb E\dim\ker-(1-q)\dim V$.

Instances with $\Theta=W_m\otimes\Psi$, $h=\chi(\Psi)$: uniform stabilizer bras on the block ($q\ge1-\frac{40}m$, S38331) give Theorem RB (S38332) plus a merge and a dependence term; line 01's distribution of round 58 ($q=1$) gives S38252 plus the same terms; flat bras over the odd-weight strings supported in $I$, $|I|$ odd, with any $\mathbb Z_4$-quadratic phase, and twisted contractions (S38250) have $q=1$. With (iii) applied to arbitrary bases of $V$ this becomes the code-skeleton law S38607. For an optimal span the best bound obtainable this way is $\max_{F\text{ good}}\dim(V\cap\ker F)$, exactly the quantity of BK$^*_{\dim}$ (S38601): the averaged and pointwise forms agree up to the loss $1-q$.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.2; tested on $T\otimes T$ (equality $2\ge2+0$), §1.5.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); deprecated in favour of S38820 (referee).
