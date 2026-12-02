---
id: S41578
aliases: [S41578]
kind: proposition
title: barrier - a minorant of log2 phi linear in the three marginal entropies is at most (H_A + H_B + H_C)/3 <= n/3, the stabilizer cap, so the Fannes route to a robust gap sees nothing
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561, S41568]
related: [S41575, S41572, S41573]
proofs: [attacks/round64-spectral-point/02-approximate-rank.md]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/07-referee-S41578.md]
superseded_by:
tags: [barrier, asymptotic-spectrum, tensor, approximate-rank, entropy, round64]
lean:
statement_sha: 1244133421ca0356
---

## Statement

Let $\phi$ be a spectral point on $S\supseteq\{A,B,C\}$ ([[S41561]]) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$. Let $\alpha_A,\alpha_B,\alpha_C\ge0$ and, for a nonzero $n$-qubit vector $U$ split into registers $A,B,C$, let $E(U)=\alpha_AH(U_A)+\alpha_BH(U_B)+\alpha_CH(U_C)$, where $H(U_X)$ is the von Neumann entropy in bits of the reduced state of $U/\|U\|$ on register $X$. If $E\le\log_2\phi$ on $E_{AB}$, $E_{BC}$ and $E_{CA}$, then for every $U$:
$$E(U)\ \le\ \tfrac13\big(H(U_A)+H(U_B)+H(U_C)\big)\ \le\ n/3 .$$

## Description

Proof. On $E_{AB}$ the entropies are $(1,1,0)$, so $\alpha_A+\alpha_B\le\frac23$, and likewise for the other two pairs. For a pure state $H_A\le H_B+H_C$ and cyclically, so $a=\frac12(H_A+H_B-H_C)$, $b=\frac12(H_B+H_C-H_A)$, $c=\frac12(H_A+H_C-H_B)$ are nonnegative, with $H_A=a+c$, $H_B=a+b$, $H_C=b+c$. Hence $E=a(\alpha_A+\alpha_B)+b(\alpha_B+\alpha_C)+c(\alpha_A+\alpha_C)\le\frac23(a+b+c)=\frac13\sum_XH_X$, and $\sum_XH_X\le n$.

Why it matters. The lower bound of [[S41568]] is nontrivial only where $\log_2\phi>n/3$. For the quantum functionals, robustness on a ball comes from the minorant $\sum_X\theta_XH(U_X)$ (the marginals of $U$ itself lie in its moment polytope) and Fannes' inequality. The proposition says that this mechanism, applied to any point with the EPR normalisation, stays below the stabilizer cap, so it can prove neither the gap [[S41565]] nor its robust form [[S41575]]. A robust gap needs a continuous minorant that sees tripartite structure beyond the marginals. The same conclusion holds at locally maximally mixed points for any minorant depending only on the marginal spectra (for even $j$ the ring $E_{AB}^{j/2}\otimes E_{BC}^{j/2}\otimes E_{CA}^{j/2}$ has those spectra and value at most $2^j$).

It is the robust counterpart of [[S41572]]: there the gap is invisible to tensors of asymptotic rank at most the local dimension, here to marginal spectra.

## Evidence

`attacks/round64-spectral-point/02-approximate-rank.md`, Section 4.

## History

- 2026-11-26 created; not refereed.
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/07-referee-S41578.md`, fresh-context subagent, agent B's pull request 28): Correct; the proof uses only the three pair-sum bounds and the pure-state triangle inequalities, so it holds for every spectral point covered (it does not need $\alpha_X\ge0$). A minorant with a constant offset is outside the Statement. Status set to refereed.
