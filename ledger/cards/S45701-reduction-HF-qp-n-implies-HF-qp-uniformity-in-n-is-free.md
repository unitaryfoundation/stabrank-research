---
id: S45701
aliases: [S45701]
kind: theorem
title: reduction - HF_qp^n (S45700, frames quasi-polynomial in n and k) with constants (C, b) gives HF_qp (S44101) with constants (1 + C(2+b+log2 M)^b, b), M = M(C, b); only lists on at most (k-1) M log2^b(2k) qubits are used, and polynomial frames in nk give HF (S43742)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-n-uniformity
uses: [S0001, S44620, S45180, S45300]
assumes: [S45700]
concludes: [S44101]
related: [S45702, S43742, S43860, S44102]
proofs: [attacks/auto-S44101-n-uniformity/README.md#01-n-free]
referees: [attacks/auto-S44101-n-uniformity/referees.md#01-referee-s45701]
superseded_by:
lean:
tags: [reduction, conditioning, gram, superspace, stabilizer-geometry, NORM-BASED]
statement_sha: d522f55994301a40
---

## Statement

Suppose Conjecture HF_qp^n ([[S45700]]) holds with constants $C\ge1$, $b\ge1$. Let $M$ be the least integer $M\ge2$ with $M\ge3+4C(2+b+\log_2M)^b$, and $A=1+C(2+b+\log_2M)^b$. Then HF_qp ([[S44101]]) holds with constants $(A,b)$. The proof uses HF_qp^n only on lists of at most $k$ states on at most $(k-1)M\log_2^b(2k)$ qubits. For $b=1$ the conclusion is HF ([[S43742]]) in the form $|U|\le(2k)^A$, $\lambda_{\min}\ge(2k)^{-A}$.

## Description

**Proof** (`attacks/auto-S44101-n-uniformity/README.md#01-n-free`).
- Merge the Lagrangians of the list as in [[S45180]], at threshold $T=M\log_2^b(2k)$. The final classes pair pairwise with rank at least $T$, and their common codes have codimension at most $(k-1)T$ (Lemma C of [[S45180]]).
- Each class splits into sector lists on at most $(k-1)T$ logical qubits (Lemmas 2 and 4 of [[S45300]]). HF_qp^n frames these lists with Gram spectrum in $[1/F,F]$, where $\lambda_{\max}\le|U|$.
- The classes glue (Lemma 3 of [[S45300]], with any window). The threshold $T$ makes the cross terms at most $1/(2F)$.

NORM-BASED.

**What it says.** Uniformity in $n$ is free for frame questions of quasi-polynomial or polynomial size: an $n$-dependent bound $2^{\mathrm{polylog}(nk)}$ is enough. No structure of the list is used.

**Restricted classes.** The proof applies to any class closed under passing to logical lists for some choice of encoding Cliffords. Block-product lists form such a class, and [[S43860]] then recovers [[S44100]].

**What it does not say.** HF_qp^n is open for general lists; the only known general $n$-dependent bound is $2^n$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44101, run 54); awaiting a referee.
- 2026-12-03 fresh-context referee `01-referee-S45701`: Correct with minor fixes. It re-derived Lemmas 1 to 3, the threshold, $\eta\le1/(2F)$, the constants against [[S44101]] and [[S43742]], and the cases $k=1$ and repeated states. Required fix (remarks only) applied: the method does transfer to classes closed under logical lists, such as block-product lists. Status refereed.
