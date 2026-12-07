---
id: S46462
aliases: [S46462]
kind: theorem
title: one arbitrary term - a stabilizer state outside the container U_r has squared distance at least 2^(-2r-2) from it, so a near-symmetric span plus one arbitrary stabilizer state captures at most 2^(-0.0356n+7)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: [S46460, S46461, S4550, S43700]
related: [S44260, S46465, S46463, S46260]
proofs: [attacks/auto-S44260-mixed-lists/README.md#01-agent-mixed]
referees: [attacks/auto-S44260-mixed-lists/referees.md#05-referee-s46462]
superseded_by:
tags: [T-state, capture, approximate-rank, conditioning, lower-bound]
lean:
statement_sha: 6e8aa8ce043de67c
---

## Statement

With $F$, $t_n$, $\mathrm{cap}$, $U_r$ and the defect as in [[S46460]]:
1. Let $n\ge60$ and $0\le r\le n/30$ an integer. Every stabilizer state $s$ satisfies $s\in U_r$ or $\|P_{U_r^\perp}s\|^2\ge2^{-2r-2}$.
2. Let $n\ge300$, let $V_1$ be spanned by any number of stabilizer states of defect at most $n/240$, and let $s$ be any stabilizer state. Then $\mathrm{cap}_{V_1+\mathbb Cs}\le2^{-0.0356n+7}$.
3. The exponent $2r$ in part 1 cannot be replaced by anything below $r+1$: for $n\ge60$ and $r\le n/30$, $s=|0\rangle^{\otimes(n-r-1)}|+\rangle^{\otimes(r+1)}$ is not in $U_r$ and has $\|P_{U_r^\perp}s\|^2\le2^{-r-1}$.

## Description

Part 2 is the mixed case of LOWCAP ([[S44260]]) with one arbitrary term (open question [[S46465]] at $k=1$). For $k\ge2$ the obstacle is [[S46463]].

**Proof** (`README.md#01-agent-mixed`, Lemmas 3.1, 3.2, Theorem 3.3, Corollary 3.4, Example 3.5).
- *Affine fraction lemma.* For $A$ affine in $\mathbb F_2^n$ and $r<n/6$, the fraction $\phi$ of $A$ outside $K_r$ is $0$ or at least $2^{-\dim A}$. If $\phi<\frac12$, then the direction space is in $K_{2r}$ and $\dim A\le2r+1$.
- *Uncertainty.* The support dimensions of a stabilizer state in two different Pauli bases satisfy $\ell_\sigma+\ell_\tau\ge n$.
- *Gap.* Let $\sigma^*$ be the basis of smallest support. If $\phi_{\sigma^*}\ge\frac12$, the frame inequality of [[S46460]] gives $\mu\ge\frac14$. Otherwise $\mu\ge\phi-\|P_{U_r}Q_{\sigma^*}s\|^2\ge2^{-2r-1}-O(2^{-0.65n+2r})$.
- *Part 2.* If $s\in U_r$, use [[S46460]] part 2. Otherwise [[S46461]] with $A=U_r$, $B=\mathbb Cs$ and [[S4550]] give $\mathrm{cap}\le2^{2r+3}\cdot9\cdot2^{-D(\rho\|1-F)n}$, and $2/30-0.1023\le-0.0356$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S44260, run 91, PR 192).
- 2026-12-07 refereed by a fresh-context referee (`05-referee-S46462.md`): Correct. The referee rechecked [[S43700]](3) and [[S4550]] and recomputed the constants. Wording fixes, applied in the proof file:
  - T1: $H(1/30)=0.2109$;
  - T2: the case $s\in U_r$ cites Thm 1.2(b);
  - T3: Example 3.5 gets its hypotheses.

  Status refereed.
