---
id: S44460
aliases: [S44460]
kind: theorem
title: Block-product lists with linearly independent letters are their own polynomial frames - principal k x k submatrices of a tensor product of letter Gram matrices have least eigenvalue at least k^(-C), with C logarithmic in 1/lambda_min of the letters and exactly log2(1/(1-r)) for two letters of overlap r >= 1/2; so stabilizer lists that are block products with independent rays on each block have tau_stab at most k^(1+C) for every n
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-independent-letters
uses: [S0001, S2301, S40887]
assumes: []
concludes: []
related: [S43742, S43822, S43860, S42120]
proofs: [attacks/auto-S43742-independent-letters/README.md#01-independent-letters]
referees: [attacks/auto-S43742-independent-letters/referees.md#02-referee-s44460]
superseded_by:
lean:
tags: [extent, rank-extent, conditioning, superspace, gram, block-product, NORM-BASED]
statement_sha: dbd179b602ad0174
---

## Statement

Let $H_1,\dots,H_N$ be finite-dimensional Hilbert spaces. For each $j$ let $e_{j,1},\dots,e_{j,L_j}\in H_j$ be linearly independent unit vectors with Gram matrix $g_j$, and put $\mu_j=\lambda_{\min}(g_j)$ and $\nu_j=\lambda_{\max}(g_j)-1$. Call $C\ge1$ admissible for block $j$ if $C\ge\log_2((\mu_j+2\nu_j)/\mu_j^2)$, or if $L_j=2$ and $C\ge\log_2(1/(1-|\langle e_{j,1}|e_{j,2}\rangle|))$. For $x\in\prod_j[L_j]$ let $\psi_x=\bigotimes_je_{j,x_j}$. If $C$ is admissible for every block, then for every finite nonempty set $S$ of such $x$, the Gram matrix $(\langle\psi_x|\psi_y\rangle)_{x,y\in S}$ has least eigenvalue at least $|S|^{-C}$. One may take $C=\max_j\bigl(1+\log_2L_j+2\log_2(1/\mu_j)\bigr)$.

Consequently, let $s_1,\dots,s_k$ be pairwise non-proportional unit stabilizer states on $n$ qubits and $B_1,\dots,B_N$ a partition of $[n]$ such that each $s_i$ is, up to a phase, a tensor product over $j$ of unit stabilizer states on $B_j$, and such that on each block $B_j$ the distinct rays occurring as factors of the $s_i$ are linearly independent. Let $F$ be an $n$-qubit Clifford unitary and $V=\mathrm{span}\{Fs_1,\dots,Fs_k\}$. If every block has at most $b$ qubits, there is a constant $C_b$ depending only on $b$ such that the Gram matrix of $(Fs_i)$ has least eigenvalue at least $k^{-C_b}$, every $v\in V$ has $\xi(v)\le k^{1+C_b}\|v\|^2$, and $\tau_{\rm stab}(V)\le k^{1+C_b}$ ([[S40887]]). If at most two rays occur on each block, whatever the block sizes, the same holds with $C_b$ replaced by $\log_2(2+\sqrt2)$, and this exponent is attained.

## Description

Proof (`README.md#01-independent-letters`): induction on the number of blocks.
- Split the first block's letter Gram matrix as $g=\mu I+(g-\mu I)$ and expand $g-\mu I\succeq0$ into rank-one terms. Each rank-one term is the squared norm of a merged list on the remaining blocks, so the induction hypothesis applies to it and to each slice.
- This reduces the theorem to a point condition: $\mathrm{diag}(\mu(s_a^{-C}-1))\succeq I-g_A$ whenever the slice fractions satisfy $\sum_as_a\le1$.
- General letters: a two-case Schur complement argument proves the condition. Either every $s_a\le\frac12$, or exactly one letter dominates, and then Bernoulli's inequality controls it.
- Two letters: the condition is $(s^{-C}-1)((1-s)^{-C}-1)\ge(r/(1-r))^2$. It follows from the convexity of $t\mapsto\log((1+e^t)^C-1)$, which is again Bernoulli's inequality.

NORM-BASED.

**What it says for HF ([[S43742]]).** For block-product stabilizer lists with independent rays on each block and blocks of bounded size, HF holds polynomially with the list as its own frame, independent of $n$. The basis lies inside the span, the form that IN-SPAN ([[S43822]]) asks for.
- It extends pull request 137 (S44380, pending, named here only), which covers two letters of overlap at most $\frac34$ with exponent $2$. For stabilizer letters it sharpens that exponent to the exact value $\log_2(2+\sqrt2)\approx1.77$.
- The frames of [[S43860]] grow with $n$. Pull requests 130 and 132 (S44100 and S44180, pending, named only) give $n$-independent but quasi-polynomial frames for wider classes.

**Sharpness.**
- With two letters of overlap $r\ge\frac12$ on each of $m$ blocks, the subcube has $\lambda_{\min}=(1-r)^m=k^{-\log_2(1/(1-r))}$, so the two-letter exponent is exact. "This exponent is attained" in the Statement refers to $\lambda_{\min}$ only. It is not shown that $k^{1+C}$ is sharp for $\xi$ or for $\tau_{\rm stab}$.
- With $L$ letters, the full grid $[L]^m$ has $\lambda_{\min}=\mu^m=k^{-\log_L(1/\mu)}$, so the dependence on $\mu$ must be logarithmic. The bound above has that order.

**Limits.** Dependent rays on a block are not covered. For example, $|0\rangle,|{+}\rangle,|{+}i\rangle$ on one qubit can make the list itself dependent. The constant $C_b$ is shown finite, but it is not computed.

## Evidence

`attacks/auto-S43742-independent-letters/README.md#01-independent-letters`.

## History

- 2026-12-03 created by agent E (claim S43742, pull request 139), status proved.
- 2026-12-03 refereed: Correct, no required fixes (fresh-context referee, `02-referee-S44460`). Optional fixes 1-3 applied to the proof; fix 4 is the note on sharpness in the Description. Status refereed.
