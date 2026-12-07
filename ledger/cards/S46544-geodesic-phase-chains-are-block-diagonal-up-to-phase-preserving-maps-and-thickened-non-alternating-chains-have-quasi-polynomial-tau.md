---
id: S46544
aliases: [S46544]
kind: proposition
title: geodesic chains of phase classes are block-diagonal up to phase-preserving maps; simultaneously congruence-diagonal classes give tau = 2^(O(log^2 s)) via S4545, and thickened geodesic chains with no alternating step give tau = 2^(O((d + log s)^2))
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S4580-multiscale-frames
uses: [S4545, S45420, S44940, S4547]
related: [S4580, S45220, S46180, S40643, S46543]
proofs: [attacks/auto-S4580-multiscale-frames/README.md#01-agent-multiscale]
referees: [attacks/auto-S4580-multiscale-frames/referees.md#06-referee-s46544]
superseded_by:
tags: [conditioning, full-support, NORM-BASED]
lean:
statement_sha: b793c01610bf0f34
---

## Statement

Let $y_1,\dots,y_s$ ($s\ge2$) be phases on $\mathbb F_2^n$ with classes $E_i$ and span $V$, and let $\tau$ be as in [[S4547]]. For $N\ge2$ put $N_0(N)=(\lceil2\log_2(2N)\rceil-1)\binom N2$.
1. Suppose there are a class $B_0$ and an invertible $A$ with $A^T(E_i+B_0)A$ diagonal for every $i$. Then $\tau(V)\le2s(1+N_0(s))^{\lfloor\log_{4/3}s\rfloor}$.
2. Let $C_0,\dots,C_r$ be classes with $\mathrm{rank}(C_0+C_r)=\sum_{i<r}\mathrm{rank}(C_i+C_{i+1})$ (a geodesic chain), and $F_i=C_i+C_{i+1}$. Then there are an invertible $A$ and invertible symmetric matrices $S_i$ of size $\mathrm{rank}F_i$ such that, for every $j$, $A^T(C_j+C_0)A$ is the block-diagonal matrix with blocks $S_0,\dots,S_{j-1}$ on pairwise disjoint coordinate blocks and $0$ elsewhere.
3. In 2, suppose no $F_i$ has zero diagonal (no alternating step), and every $y_i$ has $\min_j\mathrm{rank}(E_i+C_j)\le d$. Then with $N=s2^d$, $\tau(V)\le2N(1+N_0(N))^{\lfloor\log_{4/3}N\rfloor}=2^{O((d+\log s)^2)}$.

## Description

Part 2 is the phase form of [[S45220]] (geodesic lists are Clifford images of product lists), with the Clifford chosen to preserve phases.

**Alternating steps.** The referee sketched how [[S40643]] (with $A=8$, $D_{\rm loc}=4$) would give $\tau=2^{O((d+\log s)^2)}$ for alternating steps too, so for every thickened geodesic phase chain. That sketch is not refereed and is not part of this card.

**Not covered.** Walks that are not geodesic stay open, for example the drifting alternating walk on $n=s^\beta$ bits with $\beta<1$ (proof file, Section 6).

**Proof** (`README.md#01-agent-multiscale`, Proposition D; NORM-BASED).
- *Part 1:* a phase-preserving map turns the $y_i$ into $\mu_4$ product phases, and [[S4545]] applies.
- *Part 2:* the images of the $F_i$ form a direct sum, and $F_i=M_iS_iM_i^T$.
- *Part 3:* expand each $y_i$ in the basis of the nearest chain class ([[S45420]](1)). A non-alternating invertible form is congruent to the identity (Albert), so part 1 applies.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S4580, run 93, PR 194).
- 2026-12-07 refereed by a fresh-context referee (`06-referee-S46544.md`): Correct. The referee confirmed that $N_0$ matches [[S4545]] and that the geodesic condition matches [[S45220]]. Fixes applied in the Statement:
  - index the steps $0..r-1$;
  - state "alternating" intrinsically, as zero diagonal of $F_i$;
  - one letter $r$ per quantity.

  Also added [[S45220]], [[S46180]] and [[S40643]] to `related`. Status refereed.
