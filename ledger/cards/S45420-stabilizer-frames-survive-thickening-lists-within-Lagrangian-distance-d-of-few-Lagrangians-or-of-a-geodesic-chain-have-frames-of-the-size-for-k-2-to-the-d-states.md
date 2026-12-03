---
id: S45420
aliases: [S45420]
kind: theorem
title: Stabilizer frames survive thickening - lists whose Lagrangians lie within distance d of a set of at most L Lagrangians, or of a geodesic chain, have frames of the size given by S45180, resp. S45220, for k 2^d states; HF_qp's conclusion for d polylogarithmic in k, uniformly in n
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-thickened-families
uses: [S0001, S44620, S45180, S45220]
assumes: []
concludes: []
related: [S44101, S44860, S44100, S43742]
proofs: [attacks/auto-S44101-thickened-families/README.md#01-thickening]
referees: [attacks/auto-S44101-thickened-families/referees.md#01-referee-s45420]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry, NORM-BASED]
statement_sha: 4b24f836daa82f3f
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi$ be its stabilizer group modulo phases, a Lagrangian of $\mathbb F_2^{2n}$, and $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$ ([[S44620]]). For a set $\mathcal S$ of Lagrangians put $D(\Lambda,\mathcal S)=\min_{\Lambda'\in\mathcal S}D(\Lambda,\Lambda')$. Let $d\ge0$ be an integer and $s_1,\dots,s_k$ ($k\ge1$) unit stabilizer states with $D(L_{s_i},\mathcal S)\le d$ for all $i$, and put $N=k2^d$.

1. There is a list $Y$ of at most $N$ unit stabilizer states with every $L_y\in\mathcal S$ and $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,Y$.
2. If $|\mathcal S|\le L$, there is a list $U$ of unit stabilizer states with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$, $|U|\le N(16L^2N^2)^{L-1}$ and every eigenvalue of the Gram matrix of $U$ in $(\frac78,\frac98)$; for $L=1$, $U$ can be taken orthonormal with $|U|\le N$.
3. If $\mathcal S$ can be ordered as a geodesic chain ($D(\Lambda_1,\Lambda_r)=\sum_{i<r}D(\Lambda_i,\Lambda_{i+1})$), there is such a $U$ with Gram eigenvalues in $(\frac12,\frac32)$ and $\log_2|U|\le24\,(d+\log_2(2k))\log_2\!\big(6N(d+\log_2(2k))\big)$.
4. If $d\le\log_2^b(2k)$ with $b\ge1$, then in case 3 $\log_2|U|\le48(b+5)\log_2^{2b}(2k)$, and in case 2 with $L\le\log_2^c(2k)$, $c\ge0$, $\log_2|U|\le8\log_2^{b+c}(2k)$. These lists satisfy the conclusion of HF_qp ([[S44101]]) with $(A,a)=(48(b+5),2b)$, resp. $(8,b+c)$.

## Description

**Proof** (`attacks/auto-S44101-thickened-families/README.md#01-thickening`).
- If $D(L_\phi,\Lambda)=d$, then $\phi$ has exactly $2^d$ nonzero coefficients in the orthonormal basis $\mathcal B(\Lambda)$ of stabilizer states with Lagrangian $\Lambda$, each of modulus $2^{-d/2}$. This follows from the overlap law of [[S44620]] and Parseval.
- Replacing each $s_i$ by these basis states gives $Y$.
- Item 2 is [[S45180]] for $Y$. For item 3, a subsequence of a geodesic chain is geodesic, so item 3 is [[S45220]](3) for $Y$.

NORM-BASED.

**What it says.** For HF_qp, the classes with quasi-polynomial frames are stable under thickening by polylogarithmic Lagrangian distance. Examples:
- lists near a geodesic chain, such as interval families whose subspaces are close to the members of one flag but have no common adapted basis in those coordinates; [[S45220]] would need such a basis;
- lists near $\mathrm{polylog}(k)$ Lagrangians; this is [[S45180]] at $d=0$.

The price is the factor $2^d$ in the list size. Radius $O(\log k)$ keeps the exponent $a=2$.

**What it does not say.** Nothing about families at super-polylogarithmic distance from every structured family. In particular it does not cover chains of pairwise close Lagrangians with small common intersection that drift far from any one geodesic.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44101, run 51); awaiting a referee.
- 2026-12-03 fresh-context referee `01-referee-S45420`: Correct with minor fixes. It re-derived Lemma 1, items 1 to 4 and the constants against [[S44101]], and the handling of $L>N$. Required fix applied: the example no longer claims that [[S45220]] fails, only that there is no common adapted basis in the given coordinates (the referee notes a symplectic invariant showing no Clifford makes the three-line triple product; not used). Optional fixes applied. Status refereed.
