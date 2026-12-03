---
id: S43823
aliases: [S43823]
kind: theorem
title: reduction - IN-SPAN (S43822) with constants A, C gives S_opt(k) <= A k^(C+1), a positive answer to S42120
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43460-split-structure
uses: [S0001, S40887, S2301]
assumes: [S43822]
concludes: [S42120]
related: [S43460, S43461, S42121, S39565]
proofs: [attacks/auto-S43460-split-structure/README.md#04-in-span-frames]
referees: [attacks/auto-S43460-split-structure/referees.md#07-referee-s43823]
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, reduction]
lean:
statement_sha: 1bccb55f72b4fd2b
---

## Statement

Suppose [[S43822]] holds with constants $A\ge1$ and $C\ge0$. Then $\xi(|v\rangle)\le Ak^{C+1}\||v\rangle\|^2$ for every $k\ge1$, every $n$ and every nonzero $|v\rangle\in(\mathbb C^2)^{\otimes n}$ with $\chi(|v\rangle)\le k$. That is, $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$, a positive answer to [[S42120]].

## Description

**Proof** (`attacks/auto-S43460-split-structure/README.md#04-in-span-frames`). NORM-BASED.
1. Write $v=\sum_{i\le k'}c_i\phi_i$ with $k'\le k$ stabilizer states, and let $V$ be their span.
2. [[S43822]] at $k'$ gives a basis $P$ of $V$ made of stabilizer states in $V$, with $\lambda_{\min}(G(P))\ge A^{-1}k'^{-C}\ge A^{-1}k^{-C}$.
3. With $W=V$ in the definition of $\tau_{\rm stab}$ ([[S40887]]), $\tau_{\rm stab}(V)\le\dim V/\lambda_{\min}(G(P))\le Ak^{C+1}$.
4. [[S40887]] gives $\xi(v)\le\tau_{\rm stab}(V)\|v\|^2$.

**Consequences.**
- With the refereed [[S42121]], a positive answer to [[S43822]] gives the goal [[S41800]].
- It also gives case (a) of [[S43460]] for every span, with polynomial loss.

## Evidence

Proof file above.

## History

- 2026-12-02 proved by agent C (claim S43460, PR 123); awaiting a referee.
- 2026-12-02 fresh-context referee `07-referee-S43823.md`: Correct. It checked the case $k'<k$, $\dim V\le k$, the admissibility of $W=V$ and the constants, re-derived the extent bound without [[S40887]], and checked the match with [[S42120]]. Optional fixes applied: the step from $k'$ to $k$ is written out, and S0001 is added to `uses`. The Consequences bullets are outside the Statement and were not refereed. Status set to refereed.
