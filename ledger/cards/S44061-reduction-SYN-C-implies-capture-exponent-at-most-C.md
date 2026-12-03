---
id: S44061
aliases: [S44061]
kind: theorem
title: reduction - SYN_C gives f*(d) <= d^C, so SYN_16 (S44060) implies CAP_16; IN-SPAN of degree C' gives SYN_C for C > C'+1
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S42941-small-d-capture
uses: [S0040, S42942, S4550, S4554]
assumes: [S44060]
concludes: [S42941]
related: [S42940, S43822, S43823, S42947, S42945, S42860]
proofs: [attacks/auto-S42941-small-d-capture/README.md#01-syndrome-split]
referees: [attacks/auto-S42941-small-d-capture/referees.md#02-referee-s43901]
superseded_by:
tags: [capture, conditioning, T-state, reduction]
lean:
statement_sha: 3bb7b2a591815172
---

## Statement

Let $F=\cos^2(\pi/8)$, $\xi=1/F$, $f^*$ as in [[S42940]], and $C\ge1$. Call a $C$-certificate for a $d$-dimensional subspace $W$ spanned by stabilizer states any of the following:
- (a) a list $B$ of unit stabilizer states in $W$ spanning $W$ with $|B|\le d^C\lambda^+(G_B)$, where $\lambda^+$ is the least nonzero Gram eigenvalue;
- (b) a stabilizer code of dimension $2^D$ containing $W$ with $\xi^D\le d^C$;
- (c) a signed abelian Pauli group $A=\langle a_1,\dots,a_r\rangle$ with $-I\notin A$ such that, with $P_\sigma=\prod_j\frac12(I+\sigma_ja_j)$, every $P_\sigma W$ has dimension less than $d$ and $\sum_\sigma(\dim P_\sigma W)^C\le d^C$.

Let SYN_C say: there is $d_0$ such that every such $W$ of dimension $d\ge d_0$, on any number of qubits, has a $C$-certificate. ([[S44060]] is SYN_16.)

Then:
1. SYN_C implies $f^*(d)\le d^C$ for every $d\ge1$;
2. if [[S43822]] holds with constants $A\ge1$ and $C'\ge0$, then SYN_C holds for every $C>C'+1$;
3. in particular, [[S44060]] implies [[S42941]].

## Description

**Proof** (`attacks/auto-S42941-small-d-capture/README.md#01-syndrome-split`, Lemmas 1-2, Theorem 3). NORM-BASED.

1. The images $P_\sigma W$ are stabilizer spans ([[S4554]](1)), pairwise orthogonal, and their sum contains $W$. Hence $\|P_WT^{\otimes n}\|^2\le\sum_\sigma\|P_{P_\sigma W}T^{\otimes n}\|^2$.
2. A frame bounds the capture by $|B|F^n/\lambda^+$, since each stabilizer state has fidelity at most $F^n$ ([[S4550]]). A hull bounds it by $F^{n-D}=\xi^DF^n$ ([[S4550]] with $\ell=n-D$).
3. Induction on $d$ gives $f^*(d)\le A_0d^C$, with $A_0$ the maximum over $d<d_0$, which is finite by [[S42942]](1).
4. [[S42942]](4) removes $A_0$.
5. For (2), the IN-SPAN basis satisfies $d/\lambda_{\min}\le Ad^{C'+1}\le d^C$ once $d\ge A^{1/(C-C'-1)}$.

**Use.**
- (2) combined with (1) gives IN-SPAN $\Rightarrow f^*(d)\le d^{C'+1+\epsilon}$. This adds nothing to [[S43823]] with [[S42947]], which give $f^*(d)\le Ad^{C'+1}$.
- The new content is (1). With the split certificate (c) or the hull (b), a span with no well-conditioned frame inside it still has polynomial capture.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent C (claim S42941, PR 127); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S43901.md`: Correct (14 checks, including dependent generators, the cases $x_\sigma=0$ and $x_\sigma<d_0$, and $D=n$). Optional fixes applied to the proof file: strong induction is named, the case $1\le x_\sigma<d_0$ is written out, Hermiticity of $A$ is noted, and IN-SPAN is applied with $k=d$. Metadata note: `assumes`/`concludes` record only the implication [[S44060]] to [[S42941]]; part (2) is conditional on [[S43822]], listed in `related`. Status set to refereed.
- 2026-12-03 renumbered before merge: drafted and refereed as S43901, with SYN_16 as S43900. PR 125 used those ids on main, so they became S44061 and S44060. The referee file still names the old ids. The Statement is otherwise unchanged.
