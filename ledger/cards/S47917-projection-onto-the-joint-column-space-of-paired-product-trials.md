---
id: S47917
aliases: [S47917]
kind: proposition
title: "Projection onto the joint column space - a rank-R approximant of CCZ^(2k) at error 1/2 gives W = P U, a sum of J R decoded stabilizers, with 2^(2r-2k) ||W - U||_F^2 at most 2^r (3/4)^J + 1/(4(k+1)^2)"
status: refereed
priority: normal
date: 2026-12-15
round: attacks/auto-S47913-arxiv-rates
uses: [S0001, S47915, S47916]
assumes: []
concludes: []
related: [S47905, S47906, S47909, S47910, S47918, S47919]
proofs: [attacks/auto-S47913-arxiv-rates/README.md, attacks/auto-S47913-arxiv-rates/manuscript-2026-12-14.tex]
referees: [attacks/auto-S47913-arxiv-rates/referees.md#01-referee-s47917, attacks/auto-S47913-arxiv-rates/referees.md#02-referee-s47917]
superseded_by:
tags: [approximate-rank, partial-swap, projector, stabilizer-map, CCZ, norm-based]
statement_sha: 0049fdfa01fdfdf9
---

## Statement

Let $k,D,G,r,M,\mathcal S_s,U_s$ be as in [[S47915]], including the condition $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$, and let $s\in\mathbb F_2^r$ be such that $|\mathcal S_s|\le M$; put $U=U_s$. Let $J\ge1$ and
$$\ell=\bigl\lceil 2k-\tfrac r2+2\log_2(k+1)+4\bigr\rceil .$$
Let $R\ge1$ and let $f$ be a vector in the span of $R$ stabilizer states on $6k$ qubits ([[S0001]]) with $\|f-c_{2k}\|_2\le\frac12$, where $c_{2k}=(CCZ|{+}{+}{+}\rangle)^{\otimes2k}$. Then there is a complex $4^k\times4^k$ matrix $W$ with the following properties.

(a) Read the row index as two registers of $k$ qubits and the column index as one register of $2k$ qubits. Then $W$ is a sum of at most $JR$ tensors of the form $(\mathrm{id}\otimes\mathrm{id}\otimes K)\,s'$, where $s'$ is a scalar multiple of a stabilizer state on three registers of $k,k,\ell$ qubits and $K:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$ is linear.

(b) $W=PU$ for an orthogonal projector $P$; in particular $\|W\|_{op}\le1$.

(c) $$2^{2r-2k}\,\|W-U\|_F^2\ \le\ 2^r\Bigl(\frac34\Bigr)^J+\frac1{4(k+1)^2}.$$
For $J=4k$ the right side is at most $(81/128)^k+\frac1{4(k+1)^2}$.

## Description

NORM-BASED. The reconstruction step of the arXiv version, with no spectral functional in it. Compared with [[S47905]] it tolerates the constant error $\frac12$ in place of $o(2^{-r/2}/k)$, which is why the error reduction [[S47910]] and the tower [[S47909]] are no longer needed. The price is the hash length: $2k-\ell$ is about $r/2$, against $r-1$ in [[S47905]], so the rate of [[S47919]] carries $\rho/2$ where [[S47906]] carried $\rho$.

Proof outline. Run $J$ independent trials of the map $\Phi$ of [[S47916]] on $f$, each with a fresh twirl, permutation and hash, and let $P$ be the projector on the span of all columns of the $J$ output matrices. Fix a target label $a\in\mathcal S_s$. Protect it against collisions with the labels of the sectors $\mathcal S_{s+Gz}$ for the shifts $z$ with $\binom k{|z|}\le2^{r/2}$; there are at most $2M(k+1)2^{r/2}$ such labels, so $a$ is isolated with probability at least $\frac12$. In an isolated trial the column at $h(a)$ is $dB_a+e_a$ with $\mathbb E|1-d|^2\le\frac14$ over the twirl, and $e_a$ comes only from fault words that match with an unprotected shift, an event of probability at most $2^{-r/2}$ by [[S47916]] (c). So the squared distance $D_j$ from $B_a$ to the column space after $j$ trials satisfies $\mathbb E[D_j\mid\text{past}]\le\frac34D_{j-1}+M2^{-\ell-r/2}$. Summing over the at most $M$ labels of $\mathcal S_s$ gives (c) in expectation, hence for some realization. Every column of $PU$ is a combination of columns of the trial matrices, which is (a).

The statement holds for every $R$; it is used with $R=\chi_{1/2}(c_{2k})$.

## Evidence

`attacks/auto-S47913-arxiv-rates/README.md`, Section 4. Manuscript, Sections 4.2 and 4.3, Lemma 7. `attacks/auto-S47913-arxiv-rates/verify_rates.py`, part 5, checks the arithmetic of $\ell$ for $k\le300$ and all $r\le k$ (log: `attacks/auto-S47913-arxiv-rates/verify_rates.log`). The manuscript and the notes write $t=r/2$ for the exponent of the protection threshold.

## History

- 2026-12-15 carded from the arXiv version (arXiv:2612.22763), with a general number of trials $J$.
- 2026-12-15 refereed twice by fresh-context referees, both Correct (`attacks/auto-S47913-arxiv-rates/referees.md#01-referee-s47917`, `attacks/auto-S47913-arxiv-rates/referees.md#02-referee-s47917`). Both checked the independence structure (isolation depends on the hash only, the first moment holds for every permutation and hash, the past enters only through the frozen distance), that dropping the isolation indicator is a pointwise inequality, the collision probability $2^{-\ell}$ and the arithmetic of $\ell$ in exact integers. Both evaluated the one-trial moment bounds exactly at $k\le2$ or $k\le3$ with short hashes, and ran chains of trials on explicit $f$ at distance exactly $\frac12$. Remarks: (a) and (b) hold for every realization and only (c) selects one; the factor $\frac34$ is loose; at small $k$ the prescribed $\ell$ exceeds $2k$, so simulations of (c) itself are in an easy regime, which is why the intermediate inequalities were evaluated at short hashes.
