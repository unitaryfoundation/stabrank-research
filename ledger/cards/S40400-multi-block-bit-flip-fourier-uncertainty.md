---
id: S40400
aliases: [S40400]
kind: lemma
title: multi-block bit-flip Fourier uncertainty - a nonzero function supported on weight at most 1 per block in an affine flat has at least 2^(max(d0 - J, 0)) nonzero Fourier coefficients
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: []
assumes: []
concludes: []
related: [S37382, S40401, S40402, S40407]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: [attacks/round62-dicke-beyond-32-25/06-referee-01.md]
superseded_by:
tags: [Fourier, uncertainty-principle, multi-block, closure]
lean:
statement_sha: 345fda0d78d1c043
---

## Statement

Let $B_1,\dots,B_J$ be pairwise disjoint finite coordinate sets ($J\ge1$), $B=\bigsqcup_{r=1}^J B_r$, and let $\pi:J_0\to\mathbb F_2^B$ be a linear map from a finite $\mathbb F_2$-vector space $J_0$ with image $U=\pi(J_0)$ of dimension $d_0=\dim U$. For any $x\in\mathbb F_2^B$ put $S_x=\{u\in U:|(x+u)_{B_r}|\le1\ \forall r=1,\dots,J\}$. If $F:J_0\to\mathbb C$ is nonzero and $\mathrm{supp}(F)\subseteq\{v\in J_0:\pi(v)\in S_x\}$, then its Fourier transform $\widehat F$ on $\widehat{J_0}$ satisfies
$$|\mathrm{supp}(\widehat F)|\ \ge\ 2^{\max(d_0-J,\,0)}.$$
Moreover, this lower bound is sharp for every $d_0\ge J\ge1$.

## Description

Purely algebraic, sharp Fourier uncertainty principle for functions supported on the complement of $\bigcup_{r=1}^J Y_{B_r}$ inside a coset of a linear space $J_0$. Eliminates both the $+|N|$ sign-accounting cost of [[S37382]] and the $O(\log\log|N|)$ loss of generic Cauchy–Schwarz/Donoho–Stark uncertainty on weight-$\le1$ sets.

Proof idea: project out $K_0=\ker\pi$ by picking a partial Fourier character $\eta\in\widehat{K_0}$ preserving nonzeroness. For $J=1$, the weight-$\le1$ points of an affine flat are affinely independent; extending differences from one support point to a basis of $U$, flipping the dual bit of any other support point changes $\widehat h$ by twice a nonzero value, forcing $|\mathrm{supp}(\widehat h)|\ge 2^{\max(d_0-1,0)}$. For general $J\ge1$, filter $U$ by the kernels $U^{(r)}=\{u\in U:\pi_{B_1\cup\cdots\cup B_r}(u)=0\}$ with complements $W_r$ ($\pi_{B_r}|_{W_r}$ injective, $\sum\dim W_r=d_0$) and apply downward induction on $r$. Tightness is attained by $\prod_{r=1}^J\mathbf 1_{\{0,e_1\}}$ on $\mathbb F_2^{d_1}\times\cdots\times\mathbb F_2^{d_J}$.

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.1 (Lemma 1.1).

## History

- 2026-11-25 created in round 62 by line 01.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
