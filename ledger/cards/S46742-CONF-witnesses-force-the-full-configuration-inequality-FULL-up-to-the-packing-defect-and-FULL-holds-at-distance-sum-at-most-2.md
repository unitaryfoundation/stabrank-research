---
id: S46742
aliases: [S46742]
kind: theorem
title: CONF witnesses force FULL up to the packing defect - a witness (P,Q,G) of S43146 gives t_B + t_C + (91/32) t_A <= 2 log2 phi(L_T) + (t_A/P) delta(S) at every spectral point, so tiling letter sets force FULL, a point violating FULL by mu forces |S - S| >= |S| 2^(P mu / t_A), and FULL holds at every point with t_B + t_C + (27/32) t_A <= 2
status: refereed
priority: high
date: 2026-12-07
round: attacks/auto-S43146-configuration-degenerations
uses: [S41561, S43147, S44023, S46740, S46741]
related: [S43146, S43148, S43104, S46743, S46744]
proofs: [attacks/auto-S43146-configuration-degenerations/README.md#01-agent-config]
referees: [attacks/auto-S43146-configuration-degenerations/referees.md#04-referee-s46742]
superseded_by:
tags: [T-state, asymptotic-spectrum, tensor, matrix-multiplication, lower-bound, barrier]
lean:
statement_sha: e5f4e4e19ed024dd
---

## Statement

Use the spectral points of [[S41561]] on $\{A,B,C\}$ with $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$, the tensor $L_T$ of [[S46740]], and $\kappa$, $\delta$ as in [[S46741]]. Call FULL the inequality $t_B+t_C+\frac{91}{32}t_A\le2\log_2\phi(L_T)$ at a spectral point $\phi$.
1. If $(P,Q,G)$ is a witness of [[S43146]] (so $M_{P,Q}$ is a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$ and $32\log_2|G|\le32Q+37P$) and $S=\kappa(G)$, then every spectral point satisfies $t_B+t_C+\frac{91}{32}t_A\le2\log_2\phi(L_T)+\frac{t_A}P\delta(S)$.
2. In particular, if $\mathbb Z_4^{2P}$ is a disjoint union of translates of $S$, then FULL holds at every spectral point. If some spectral point has $\mu=t_B+t_C+\frac{91}{32}t_A-2\log_2\phi(L_T)>0$, then every witness has $|S-S|\ge|S|\,2^{P\mu/t_A}$.
3. FULL holds at every spectral point with $t_B+t_C+\frac{27}{32}t_A\le2$, in particular at every point with $t_A+t_B+t_C\le2$.

## Description

**What it says.** A witness whose letter set tiles (subgroups, cosets, any tile) forces one inequality about one $2\times4\times4$ tensor, the question FULL ([[S46743]]). This is a necessary condition only: FULL does not imply CONF. A refutation of FULL at a single spectral point excludes every tiling witness, and forces every remaining witness to have large doubling; a violating point with $t_A=0$ excludes every witness. Part 3 is a barrier: points with distance sum at most 2 satisfy FULL. These include the quantum functionals and the planar points, the explicitly known three-party points recorded in the ledger. So a spectral refutation needs a point with distance sum above 2, the kind that certifies $\omega>2$ ([[S43104]]). Under the conjecture CUT ([[S46744]]) the defect term disappears for every letter set, and CONF implies FULL.

**Proof** (`README.md#01-agent-config`, sections P5, P6).
- Part 1: $\log_2\phi(M_{P,Q})=P(t_B+t_C)+Qt_A$, monotonicity under degeneration, [[S46741]](1) at $b=2P$, and $\log_2|S|\le Q+\frac{37}{32}P$.
- Part 2: the bounds on $\delta$ of [[S46741]](2).
- Part 3: the lower bound $\phi(L_T)\ge2^{1+t_A}$ of [[S46740]](4).

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43146, run 97, PR 199, ids S46740-S46779); awaiting a referee.
- 2026-12-07 fresh-context referee `04-referee-S46742`: Correct, no required fixes. It checked $\log_2\phi(M_{P,Q})=P(t_B+t_C)+Qt_A$ against [[S43148]], the monotonicity step, the arithmetic $\frac{91}{32}=4-\frac{37}{32}$, $0\le t_A\le1$, the contrapositive, and part 3, and re-derived the inputs from [[S46740]] and [[S46741]]. Optional fixes 1 to 5 are applied (necessary condition only, the hedge on known points, the case $t_A=0$, the ids in the proof file, [[S44023]] in `uses`). Novelty: an internal necessary condition and barrier. Status refereed.
