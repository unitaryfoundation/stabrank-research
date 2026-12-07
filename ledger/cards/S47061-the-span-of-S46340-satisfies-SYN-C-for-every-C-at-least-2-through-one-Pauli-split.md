---
id: S47061
aliases: [S47061]
kind: theorem
title: The ill-conditioned product span of S46340 satisfies SYN_C for every C >= 2 through the single split by Z_1 (pieces of dimensions 2n-3 and n), while for C = 16 its frame certificate fails for n >= 142 and its hull certificate for n >= 800, so it is not a counterexample to SYN_16
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44060-ill-conditioned-spans
uses: [S0001, S44060, S46340]
assumes: []
concludes: []
related: [S43822, S44061, S42941, S47062, S47063, S47064]
proofs: [attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn]
referees: [attacks/auto-S44060-ill-conditioned-spans/referees.md#02-referee-s47061]
superseded_by:
tags: [conditioning, capture, stabilizer-geometry, syndrome-split]
lean:
statement_sha: 3f4c3dcbd85534ce
---

## Statement

Let $n\ge3$, let $W$ be the span of the $k=3n-4$ product states of [[S46340]], $d=3n-4$, $F=\cos^2(\pi/8)$, $\xi=1/F$. Then:
1. the only stabilizer code containing $W$ is $(\mathbb C^2)^{\otimes n}$;
2. every list $B$ of unit stabilizer states lying in $W$ and spanning $W$ has $|B|/\lambda^+(G_B)\ge2^n/3$, where $\lambda^+$ is the least nonzero Gram eigenvalue;
3. $\dim\frac12(I+Z_1)W=2n-3$ and $\dim\frac12(I-Z_1)W=n$;
4. hence for every $C\ge2$, $A=\langle Z_1\rangle$ is a certificate of type (c) of [[S44060]] with degree $C$;
5. for $C=16$, certificate (a) fails for every $n\ge142$ and certificate (b) fails for every $n\ge800$.
In particular $W$ is not a counterexample to SYN_16.

## Description

What it says. The span that refuted IN-SPAN ([[S43822]], via [[S46340]]) defeats the frame certificate (a) and, for large $n$, the hull certificate (b), but one coordinate split cuts it with defect $1$: only the exceptional block $E=\{0,e_1,e_2\}$ is cut by $x_1$. Both pieces have orthonormal stabilizer bases inside them, so (a remark in the proof file, not checked by the referee) the induction of [[S44061]] closes in one step. The thresholds of item 5 are not sharp: (a) already fails from $n=141$, and (b) fails exactly for $n\ge785$. Other cheap splits: $Z_l$ for small $l$ (dimensions $d-3$ and $3l-5$) and $X_1$ (dimensions $2n-2$ and $2n-3$).

Proof sketch. $W$ is the space of functions constant on each of the $3n-4$ blocks (the subcubes and $E$). (1) $|e_n\rangle$ and $|{+}\rangle^{\otimes n}$ lie in $W$, and no proper stabilizer code contains both. (2) Test the frame operator of $B$ on the vector $u$ of [[S46340]]. (3) Count blocks by the value of $x_1$: $2n-4$ blocks inside $x_1=0$, $n-1$ inside $x_1=1$, and only $E$ cut (Lemma 0 of the proof file, the same computation as [[S47062]]). (5) Item 2 with $2^n/3>d^{16}$ for $n\ge142$, and item 1 with $\xi^n>d^{16}$ for $n\ge800$.

## Evidence

`attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn`, Section 1 (Theorem 1).

## History

- 2026-12-07 created by agent B (claim PR 207) from the round's agent file 01.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`02-referee-S47061.md`): all five items hold for every $n\ge3$, checked by hand at $n=3,4$; the side splits $Z_l$ and $X_1$ recounted. Remarks applied in the Description: sharp thresholds $141$ and $785$, the source of item 3's count, and that the one-step closing of [[S44061]] rests on an unrefereed remark.
