---
id: S45544
aliases: [S45544]
kind: theorem
title: reduction - NW (S45540) implies RCF1 (S45543) for phase states of degree at most 3, by the 2t-th moment of the overlap with each stabilizer state and a union bound over stabilizer states
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-dual-reed-muller-low-weight
uses: []
assumes: [S45540]
concludes: [S45543]
related: [S45100, S45541, S45542]
proofs: [attacks/auto-S45540-dual-reed-muller-low-weight/README.md#01-reduction]
referees: [attacks/auto-S45540-dual-reed-muller-low-weight/referees.md#03-referee-s45544]
superseded_by:
tags: [reduction, reed-muller, fidelity, phase-state]
lean:
statement_sha: cc60e12cb876a36e
---

## Statement

If [[S45540]] (NW) holds, then [[S45543]] (RCF1) holds: for $p$ of degree at most $3$ whose cubic coefficients are independent uniform bits, and every $\epsilon>0$, $\Pr[F(u_p)>2^{-(1-\epsilon)n}]\to0$.

## Description

Replaces [[S45542]], whose conclusion card [[S45541]] omits $\deg p\le3$. The proof is unchanged.

**Proof** (`01-reduction.md`).
- **Only the cubic part matters.** $F(u_p)$ depends only on the cubic part of $p$, because quadratic phases are diagonal Cliffords. So take $p$ uniform in $\mathrm{RM}(3,n)$.
- **Small supports.** A stabilizer state on an affine support of dimension $d\le\epsilon n$ has overlap at most $2^{d-n}$.
- **Moments.** For support dimension $d>\epsilon n$, $\mathbb E_p|\Sigma_s|^{2t}$ is at most the number $M_t(d)$ of $2t$-tuples in $\mathbb F_2^d$ whose degree-$\le3$ evaluations sum to zero.
- **Counting.** The values of odd multiplicity form a 3-balanced set of size $w\le2t$, and the rest pair up. So $M_t(d)\le(2t)^t2^{dt}\sum_wN_w(d)(2t)^{w/2}2^{-dw/2}$. With NW and $t=\lceil n/\epsilon\rceil$, $K=3/\epsilon^2$, this is at most $2(2t)^t2^{dt}$.
- **Union bound.** Markov at level $2^{d/2+\epsilon n}$ gives $2^{-2n^2+O(n\log n)}$ per state, against at most $2^{n^2/2+O(n)}$ stabilizer states.

**Remark.** NW is needed only for weights linear in $n$; the argument uses no weight beyond $2n/\epsilon+2$.

## Evidence

Proof file above. The same proof was refereed Correct for [[S45542]] (`02-referee-S45542.md`), under the reading $\deg p\le3$ that this card states.

## History

- 2026-12-03 proved by agent B (claim S45540, PR 169, run 54), replacing [[S45542]].
- 2026-12-03 refereed by a fresh-context referee (`03-referee-S45544.md`): Correct. Status refereed.
