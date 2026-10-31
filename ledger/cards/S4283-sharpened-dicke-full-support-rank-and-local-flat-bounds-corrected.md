---
id: S4283
aliases: [S4283]
kind: theorem
title: Sharpened 1/64 full-support rank of Dicke states with signed numerator, first crossings, and all-terms single-flat sparsity
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0041, S3421, S4090]
assumes: []
concludes: []
related: [S3426, S4103, S2303, S3796, S0001, S0004]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex, attacks/round36-referee/referee-N102.md]
referees: [attacks/round36-referee/referee-N119.md]
superseded_by:
tags: [dicke, full-support-rank, quadratic-phase, local-sparsity, round36, successor]
lean:
statement_sha: b6ff75583cf017a8
---

## Statement

Let $k\ge1$ be a fixed integer and $n\ge2k$.

1. **(Full-support and real quadratic-phase rank.)** With $\mathcal B_{\mathrm{DP}}$, $\mathcal B_*$ of [[S3421]],
   $$R_2(\mathbf 1_{\Lambda_k})\ge\mathrm{fs}(D^n_k)\ge\frac{\max(0,\,n-k\log_2n)^2}{64\log_2n+32}=\Omega_k\Big(\frac{n^2}{\log n}\Big),$$
   and for all $m\ge1$, on $\mathbb F_2^{2m}$, $\mathrm{fs}(W_m\otimes W_m)\ge\frac{(2m-2\log_2m)^2}{64\log_2m+O(1)}=\Omega(m^2/\log m)$. This improves the denominator $288\log_2n+144$ of [[S4103]] by a factor of $4.5$.
2. **(First crossings for $\mathrm{fs}(D^n_k)$.)** For $k=1,2,3,5$ respectively, the least $n\ge2k$ with $\mathcal B_{\mathrm{DP}}(\lceil(n-k+1)/2\rceil)<2^n/\binom nk$ is $n=2,21,28,42$, and the least $n\ge2k$ with $\mathcal B_{\mathrm{DP}}(n)<2^n/\binom nk$ is $n=61,77,93,113$. At such $n$, $\mathrm{fs}(D^n_k)>\lceil(n-k+1)/2\rceil$, respectively $\mathrm{fs}(D^n_k)>n$.
3. **(Single-flat sparsity.)** Let $\mathbf 1_{\Lambda_k}=\sum_lc_l\tau_l\mathbf 1_{A_l}$ be an exact decomposition, let $A$ be a $d$-dimensional affine flat, and let $g_A=\sum_{l:A_l=A}c_l\tau_l$ be the sum of all $s_A\ge1$ terms supported exactly on $A$, with $g_A\not\equiv0$. Then
   $$\frac{|A\cap\Lambda_k|+\big|\bigcup_{l':A_{l'}\ne A}(A\cap A_{l'})\big|}{2^d}\ge\frac{|\mathrm{supp}(g_A)|}{2^d}\ge\frac1{\mathcal B_{\mathrm{DP}}(s_A)}\ge\frac1{\mathcal B_*(s_A)}\ge2^{-4\sqrt{2s_A\log_2(2s_A)}}.$$
   If moreover no $A_{l'}\ne A$ meets $A\setminus\Lambda_k$, and $d\ge1$, $d\ge k\log_2(d+1)$, then
   $$s_A\ge\frac{(d-k\log_2(d+1))^2}{64\log_2d+32}.$$

## Description

Corrected form of [[S3426]] (referee N102: Overclaimed). Three repairs, each one line.

Clause 1: the sealed numerator $(n-k\log_2n)^2$ squares a negative number on $2k\le n<k\log_2n$, where the sealed bound exceeds what the method gives. At $n=64$, $k=32$ it claims $39.4$, while the best available, restriction to $|0^{32}\rangle$, gives $29$. No counterexample is known, so S3426 is deprecated, not refuted. Now $\max(0,\cdot)$. Proof: [[S3421]](2) on $\mathbf 1_{\Lambda_k}$ gives $4\sqrt{2s\log_2(2s)}\ge L:=n-\log_2\binom nk$, and $L\ge n-k\log_2n$. If $n-k\log_2n\ge0$, square; for $s\le n^2$ use $\log_2(2s)\le2\log_2n+1$, and for $s>n^2$ the bound holds directly, since $L\le n$. Same for $W_m\otimes W_m$, whose numerator is positive for all $m\ge1$.

Clause 2: "starting at" as a sustained threshold is false for the $\mathcal B_{\mathrm{DP}}$ bound. At $k=1$, $n=3..13$ fail, sustained only from $14$; $k=3$, $n=29$ and $k=5$, $n=43$ fail too (N102). They are first crossings, which is what the script computes: its loops `break` at the first $n$. A term count below $\mathcal B_{\mathrm{DP}}$ is padded with zero coefficients. N102 also reads "exceeds $n$" as sustained from $61,77,93,113$. The script does not test that, and no card needs it, so it is not sealed here.

Clause 3: the sealed text said only that $s_A$ terms share $A$. For a proper subset the first inequality fails: $n=2$, $k=1$, $\mathbf 1_{\Lambda_1}=\frac14+\frac14-\frac12(-1)^{x_1+x_2}$, where the first two terms give $\frac12\ge1$. It also omitted the $c_l$. The last sentence failed with an absolute $O(1)$ ($d=1$, $s_A=2$, $k$ large). Now $d\ge k\log_2(d+1)$, and the constant is explicit: $|\mathrm{supp}(g_A)|\le|A\cap\Lambda_k|\le D_k(d)\le(d+1)^k$ by [[S4090]](1), so $4\sqrt{2s\log_2(2s)}\ge d-k\log_2(d+1)\ge0$; for $s\le d^2$ use $\log_2(2s)\le2\log_2d+1$, and for $s>d^2$ the bound holds directly. If $O(1)$ may depend on $k$, the condition $d\ge k\log_2(d+1)$ can be dropped for the form with $O_k(1)$, as in [[S4103]](3).

`uses`: S2303 is never invoked, since S3421(2) replaces it. S3796 does not state the pivot bound; [[S4090]](1) does. The comparison with refuted S2545 is now with its successor [[S4103]].

## Evidence

- `writeup/mod3_dicke_extent_rank.tex`, Theorem `thm:dicke-fs-main`, its proof, and Lemma `lem:flat-pivot`(2).
- `attacks/round36-referee/referee-N102.md`, notes on S3426.
- `scripts/round32_agent09_checks.py`, section 6, lines 357-368 (clause 2). Read, not run, by N102 and by this agent.

## History

- 2026-10-31 created in round 36 by agent Y12 as the corrected form of S3426 (`attacks/round36-referee/Y12-report.md`).
- 2026-10-31 Round 36: corrected form of S3426; see attacks/round36-referee/Y12-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N119.md`): Correct. Inversions for clauses 1, 3 checked; all eight crossing values recomputed by hand from the sealed $\mathcal B_{\mathrm{DP}}$ recursion, including the $r=3$, $r=4$ branches. |
