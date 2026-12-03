---
id: S44660
aliases: [S44660]
kind: theorem
title: Word lists over letter pairs of overlap at most 1/2 have least Gram eigenvalue at least 1/k - so WORD_poly (S44221) holds with A = C = 1, and C = 1 is optimal
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44221-word-lists
uses: [S0001, S2301, S40887, S44220]
assumes: []
concludes: []
related: [S44221, S44222, S43822, S43742, S4547, S44460]
proofs: [attacks/auto-S44221-word-lists/README.md#01-word-lists]
referees: [attacks/auto-S44221-word-lists/referees.md#02-referee-s44660]
superseded_by:
lean:
tags: [conditioning, gram, superspace, extent, NORM-BASED]
statement_sha: 20b886e8eab9faf6
---

## Statement

Let $m\ge0$, let $H_1,\dots,H_m$ be Hilbert spaces, and let $a_j,b_j\in H_j$ be unit vectors with $|\langle a_j|b_j\rangle|\le\frac12$ for every $j$. For $u\in\{0,1\}^m$ put $w_u=\bigotimes_{j=1}^m x_j^{u_j}$, where $x_j^0=a_j$ and $x_j^1=b_j$.

1. For every nonempty $W\subseteq\{0,1\}^m$, the Gram matrix $K_W=(\langle w_u|w_v\rangle)_{u,v\in W}$ has $\lambda_{\min}(K_W)\ge1/|W|$.
2. In particular, for $\mu=2^{-3/2}$ and every nonempty $W\subseteq\{0,1\}^m$, $\lambda_{\min}\big((\mu^{d(u,v)})_{u,v\in W}\big)\ge1/|W|$, with $d$ the Hamming distance. So [[S44221]] holds with $A=C=1$, and by [[S44220]](4) no exponent $C<1$ works.
3. If moreover every $a_j,b_j$ is a stabilizer state (on a block of qubits), then for $k=|W|$ every $v=\sum_{u\in W}c_uw_u$ has $\xi(v)\le k^2\|v\|^2$, and $V=\mathrm{span}\{w_u:u\in W\}$ has $\tau_{\rm stab}(V)\le k^2$ ([[S40887]]).

## Description

**Proof** (`attacks/auto-S44221-word-lists/README.md#01-word-lists`): induction on $m$.
- Write the first letter Gram matrix as $g=(1-r)I+r\,zz^*$ with $|z_0|=|z_1|=1$, $r=|\langle a_1|b_1\rangle|$.
- For $c$ on $W$, split it into its two slices $x$ (first letter $a_1$) and $y$ (first letter $b_1$) on the remaining sites. The rank-one part gives the merged vector $x+\bar\theta y$ on $W_0\cup W_1$, a set of size at most $|W|$.
- The induction hypothesis on the three pieces reduces the step to the $2\times2$ matrix $\begin{pmatrix}(1-r)(p-1)&r\\ r&(1-r)(q-1)\end{pmatrix}$ with $p=|W|/|W_0|$, $q=|W|/|W_1|$.
- Since $\frac1p+\frac1q=1$, $(p-1)(q-1)=1$, so its determinant is $1-2r\ge0$.
- Part 2 is part 1 for $a_j=|0^3\rangle$, $b_j=|{+}^3\rangle$, whose word Gram matrix is $\mu^{d(u,v)}$ by [[S44220]](4). The star $\{0,e_1,\dots,e_d\}$ there has $\lambda_{\min}\le\frac7{8+d}$, so the exponent $1$ is optimal.
- Part 3: $\xi(v)\le\|c\|_1^2$ by the definition of extent $\xi=\Lambda_S^2$ ([[S2301]]; the inequality is stated in the proof of [[S4547]](1)), $\|c\|_1^2\le k\|c\|^2$, and $\|c\|^2\le\|v\|^2/\lambda_{\min}\le k\|v\|^2$. For $\tau_{\rm stab}$ take the list itself as the basis of $W=V$: $\dim V/\lambda_{\min}\le k\cdot k$.

NORM-BASED.

**What it says.**
- WORD_poly is settled in its sharp form. Product words over the closed pair $(|0^3\rangle,|{+}^3\rangle)$ are not a source of counterexamples to IN-SPAN [[S43822]]. On these lists IN-SPAN holds with $A=C=1$, and by [[S44220]](5) no smaller exponent is possible.
- The determinant $1-2r$ shows that $\frac12$ is the threshold for exponent one. With all $r_j=r$ the full subcube has $\lambda_{\min}=(1-r)^m=|W|^{-\log_2(1/(1-r))}$. At $r=\frac12$ this equals $1/|W|$, so part 1 is attained there. For $r>\frac12$ the conclusion itself fails, not only the proof step.
- [[S44460]] (merged while this claim was open) proves a general block-product theorem that contains part 1, through its two-letter clause with $C=1$. This card gives a short self-contained proof of that case, with the exact threshold $\det=1-2r$ and the application to WORD_poly.

**Not covered.** Word lists over three or more letters on a site, and lists in which the letters on a site are linearly dependent. For the latter, sublists of the list itself can be exponentially ill-conditioned (pull request 143, S44580, pending, named only).

## History

- 2026-12-03 created by agent E (claim S44221, pull request 145), status proved.
- 2026-12-03 fresh-context referee `02-referee-S44660`: Correct, no required fixes. It checked the phases of the rank-one split, the supports in the induction, the $2\times2$ step, and small cases ($\{00,10,01\}$ and $\{0,1\}^2$) by hand. Optional fixes 1-2 are applied here (the extent citation, and subcube attainment at $r=\frac12$); fixes 3-4 are applied in the notes. Status refereed.
