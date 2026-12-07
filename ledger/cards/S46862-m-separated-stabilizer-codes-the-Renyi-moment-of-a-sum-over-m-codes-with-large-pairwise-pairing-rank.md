---
id: S46862
aliases: [S46862]
kind: theorem
title: m separated codes - if g_a lies in a stabilizer code of dimension at most 2^R and the codes have pairwise pairing rank at least rho, then Psi_2(sum_a g_a) >= M (1 - m 2^(2R-rho) - m^2 2^(R-rho/2))_+^4 (1 + m^(4/3) 2^(2R-rho))^(-3) with M = sum_a ||g_a||^8 Psi_2(g_a/||g_a||); at rho >= 2R + 4 log2 m + 10 this is at least 0.77 times the cube-root parallel sum
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43108-separated-renyi
uses: [S41400]
related: [S43108, S46860, S44140]
proofs: [attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi]
referees: [attacks/auto-S43108-separated-renyi/referees.md#04-referee-s46862]
superseded_by:
tags: [stabilizer-renyi, clusters, NORM-BASED]
lean:
statement_sha: 199615afbeb89dbb
---

## Statement

Let $\Psi_2$ be as in [[S41400]] and the pairing rank of two stabilizer codes as in [[S46860]]. Let $f=\sum_{a=1}^mg_a$ be a unit vector with $m\ge2$, each $g_a\ne0$ in a stabilizer code $\mathcal C_a$ of dimension $2^{R_a}$. Put $R=\max_aR_a$, $\rho=\min_{a\ne b}\rho(\mathcal C_a,\mathcal C_b)$, $w_a=\|g_a\|^2$ and $M=\sum_aw_a^4\Psi_2(g_a/\|g_a\|)$. Then
$$\Psi_2(f)\ \ge\ M\,\frac{(1-\theta)_+^4}{(1+\kappa)^3},\qquad\theta=m\,2^{2R-\rho}+m^2\,2^{R-\rho/2},\qquad\kappa=m^{4/3}\,2^{2R-\rho},$$
and $|1-\sum_aw_a|\le m2^{-\rho/2}\sum_aw_a$. If $\rho\ge2R+4\log_2m+10$, then $\Psi_2(f)\ge0.77\,\big(\sum_a\Psi_2(g_a/\|g_a\|)^{-1/3}\big)^{-3}$.

## Description

The many-cluster version of [[S46860]], in a single step. Pairwise decoupling (S46860(1)) does not extend to three or more codes at once, so this bound needs the separation $\rho$ to exceed twice the code size $R$. Its constant $0.77$ would compound if it were iterated over nested scales. For bipartitions, the lossless induction [[S46861]] is the better tool.

**Proof** (`01-agent-renyi.md`, Section 1.4).
- Use Holder with the test vector $y_P=\sum_aw_a^3\langle\hat g_a|P|\hat g_a\rangle^3$.
- The ingredients:
  - $|\langle u|P|v\rangle|\le2^{-\rho_{ab}/2}\|u\|\|v\|$ for $u\in\mathcal C_a$, $v\in\mathcal C_b$;
  - Pauli expectations of $g_a$ vanish off $K_a^\perp$;
  - $\dim(K_a^\perp\cap K_b^\perp)\le n+R-\rho_{ab}$;
  - the code floor $\Psi_2\ge2^{-R}$ of [[S41400]](3).

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43108, run 99, PR 202, ids S46860-S46899); awaiting a referee.
- 2026-12-07 fresh-context referee `04-referee-S46862`: Correct, no required fixes. It re-derived (F1) to (F3), the Holder step, a numerator combining exactly to $M(1-\theta)$, the denominator $M(1+\kappa)$ and the normalisation. The constant comes out at $(32/33)^4\cdot0.967^4/1.001^3=0.7708$; sharper bounds give about $0.83$. Optional fix applied in the proof file (the arithmetic for $0.77$). Novelty: standard method, the exact bound not known to be published. Status refereed.
