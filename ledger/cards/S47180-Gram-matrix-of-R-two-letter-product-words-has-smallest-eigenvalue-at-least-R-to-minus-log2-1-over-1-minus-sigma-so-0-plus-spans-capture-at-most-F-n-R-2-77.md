---
id: S47180
aliases: [S47180]
kind: theorem
title: Gram matrix of R distinct two-letter product words with letter overlap sigma in [1/2,1) has smallest eigenvalue at least R^(-log2(1/(1-sigma))), tight on subcubes; {0,+} spans capture at most F^n R^(log2(2+sqrt2)) sum theta^|F_i| <= F^n R^2.77
status: refereed
priority: normal
date: 2026-12-08
round: attacks/auto-S41673-lattice-induction
uses: []
assumes: []
concludes: []
related: [S41673, S41671, S42044, S42948, S44061]
proofs: [attacks/auto-S41673-lattice-induction/README.md#03-proof-of-s47180-smallest-gram-eigenvalue-of-two-letter-words-run-106]
referees: [attacks/auto-S41673-lattice-induction/referees.md#01-referee-s47180]
superseded_by:
tags: [capture, T-state, product-spans, conditioning]
lean:
statement_sha: a40e81afb18eda81
---

## Statement

- Setup. Let $a,b$ be unit vectors in a Hilbert space with $|\langle a,b\rangle|=\sigma$, where $\frac12\le\sigma<1$, and put $g=\log_2\frac1{1-\sigma}$. For $F\subseteq[n]$ let $\varphi_F$ be the product vector whose factor $j$ is $b$ if $j\in F$ and $a$ otherwise. Let $F_1,\dots,F_R$ be distinct subsets of $[n]$ and $G_{ij}=\langle\varphi_{F_i},\varphi_{F_j}\rangle$.
- 1. $\lambda_{\min}(G)\ge R^{-g}$, that is, $\|\sum_ic_i\varphi_{F_i}\|^2\ge R^{-g}\sum_i|c_i|^2$ for all $c\in\mathbb C^R$.
- 2. Equality holds in 1 when $\{F_1,\dots,F_R\}$ is the set of all subsets of some $K\subseteq[n]$ (then $R=2^{|K|}$).
- 3. Let $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $F=\cos^2(\pi/8)$ and $\theta=2-\sqrt2$. If $a=|{+}\rangle$ and $b=|0\rangle$ (so $\sigma=2^{-1/2}$ and $g=g_0=\log_2(2+\sqrt2)\approx1.7716$), and $W=\mathrm{span}\{\varphi_{F_1},\dots,\varphi_{F_R}\}$, then
$$\|P_W|T\rangle^{\otimes n}\|^2\ \le\ F^n\,R^{g_0}\sum_{i=1}^R\theta^{|F_i|}\ \le\ F^n\,R^{1+g_0},\qquad 1+g_0=\log_2(4+2\sqrt2)\approx2.77 .$$

## Description

What it says. Product words over a two-letter alphabet are never badly conditioned: whatever the family, the smallest eigenvalue of the Gram matrix is at least a fixed negative power of the number of words, and full subcubes are the worst case. For the letters $0$ and $+$ this gives a polynomial capture bound for $T^{\otimes n}$ on every $\{0,+\}$ span, with exponent about $2.77$ and no condition on the family.

What it does not say. It is not SA_T ([[S41673]]), which asks for $F^n\dim W$; the bound loses because $\|t\|^2/\lambda_{\min}$ ignores where the overlap vector sits relative to the bad eigenvectors (on a subcube the true capture is $F^nR^{\log_2(1/F)}$, exponent about $0.23$). It says nothing about spans that use three or more letters on a qubit, nor about entangled spans. Through [[S41671]], item 3 gives an exponential lower bound only for approximations of $T^{\otimes n}$ inside $\{0,+\}$ spans.

Proof sketch. After a diagonal phase change, $\langle a,b\rangle=\sigma\ge0$. With $p=1-\sigma=2^{-g}$, the identity $\|a\otimes\alpha+b\otimes\beta\|^2=p(\|\alpha\|^2+\|\beta\|^2)+\sigma\|\alpha+\beta\|^2$ splits the quadratic form at one qubit into three forms on $n-1$ qubits, supported on families of sizes $u$, $v$ and $|A\cup B|\le u+v=R$. Induction on $n$ reduces item 1 to the positive semidefiniteness of a $2\times2$ matrix. By convexity of $x^{-g}$ and homogeneity this is the inequality $(t^{-g}-1)((1-t)^{-g}-1)\ge(2^g-1)^2$ on $(0,1)$, which holds for $g\ge1$ because $t-t^{g+1}$ minus its reflection is concave on $[0,\frac12]$ and vanishes at both ends. Item 3 is $\mathrm{cap}_W=t^*G^{-1}t\le\|t\|^2/\lambda_{\min}$ with $|t_i|^2=F^n\theta^{|F_i|}$.

## Evidence

`attacks/auto-S41673-lattice-induction/README.md#03-proof-of-s47180-smallest-gram-eigenvalue-of-two-letter-words-run-106` (Steps 0 to 2, Lemmas 1 and 2). Numerically the exponent $\log(1/\lambda_{\min})/\log R$ was maximised over all families at $n\le4$ and by hill-climbing at $n\le12$, $R\le40$: the maximum is $g_0$, attained only on subcubes. The scalar inequality of Lemma 1 was checked on an integer grid and a continuous grid, with minimum margin $0$ up to rounding.

## History

- 2026-12-08 created by agent E (claim PR 211, run 106) from section 03 of the claim directory.
- 2026-12-08 refereed "Correct with minor remarks" by a fresh referee (`01-referee-S47180.md`). The referee checked every step and did three small cases by hand: $R=2$ (equality), $\{\emptyset,\{1\},\{2\}\}$ ($\lambda_{\min}\approx0.219$ against $0.143$) and the $2$-cube (equality). Remarks applied in the proof, none changing a claim:
  - the order of the split factor;
  - $R\ge1$ in the induction;
  - the $2\times2$ positive semidefiniteness criterion stated;
  - equality also on translated subcubes;
  - $G$ is invertible.
  The referee also noted that $\sigma\ge\frac12$ is used only as $g\ge1$ in Lemma 2, and that Lemma 2 is false for $g<1$.
