---
id: S46580
aliases: [S46580]
kind: theorem
title: rotation-walk windows - a rotation walk whose step vectors span a space of dimension r lies in one sector of L_0 cap A-perp, a code with at most r logical qubits; windows whose codes are pairwise far in pairing rank glue to a frame of g 2^w states with window [1/2,3/2]
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42125-qubit-budget-frames
uses: [S0001, S44620, S45180, S45300, S45860, S46060, S1710]
related: [S42125, S45420]
proofs: [attacks/auto-S42125-qubit-budget-frames/README.md#01-agent-qubit-budget]
referees: [attacks/auto-S42125-qubit-budget-frames/referees.md#02-referee-s46580]
superseded_by:
tags: [extent, rank-extent, conditioning, frames, NORM-BASED]
lean:
statement_sha: ca509c4feec7683b
---

## Statement

Let $\psi_0,\dots,\psi_k$ be a rotation walk on $m$ qubits as in [[S46060]]: $\psi_{t+1}=R_{P_t}\psi_t$ with $R_P=(I-iP)/\sqrt2$ and $P_t=\pm W(q_t)$. Put $A=\mathrm{span}\{q_0,\dots,q_{k-1}\}$, $r=\dim A$, and let $L_t$ be the Lagrangian of $\psi_t$. For isotropic $K_1,K_2$, $a(K_1,K_2)$ is the rank of the symplectic pairing $K_1\times K_2\to\mathbb F_2$.
1. All $\psi_t$ lie in one sector of the isotropic space $K=L_0\cap A^\perp$, and $\mathrm{codim}\,K=m-\dim K\le r$. So $\mathrm{span}\{\psi_t\}$ lies in the span of at most $2^r$ orthonormal stabilizer states, and $\xi(v)\le2^r\|v\|^2$ on it.
2. Cut the walk into $g$ windows $I_1,\dots,I_g$ of consecutive indices. Window $j$ starts at $a_j$, has step span $A_j=\mathrm{span}\{q_t:t,t+1\in I_j\}$ with $\dim A_j\le w$, and has code $K_j=L_{a_j}\cap A_j^\perp$. If $a(K_i,K_j)\ge T$ for all $i\ne j$ and $(g-1)2^{-T/2}\le\frac12$, there is a list of at most $g2^w$ unit stabilizer states whose span contains every $\psi_t$ and whose Gram eigenvalues lie in $[\frac12,\frac32]$. Hence $\xi(v)\le2g2^w\|v\|^2$ on $\mathrm{span}\{\psi_t\}$.

## Description

**What it gives for [[S42125]].** A window of $w$ rotation steps is a thickening at radius $w$ that costs $2^w$ and needs no centre. At $k=m^{2-\epsilon}$, the $m$ windows of length $m^{1-\epsilon}$ give MESO strength, $\log_2\xi\le m^{1-\epsilon}+2\log_2m+2$, whenever their codes are pairwise $(2\log_2m+2)$-far in pairing rank.

**Not covered.** Walks whose window codes keep meeting at small pairing rank.

Part 2 is the gluing lemma of [[S45300]] applied to windows rather than to classes of Lagrangians.

**Proof** (`README.md#01-agent-qubit-budget`, Theorems 1 and 2; NORM-BASED).
- *Part 1:* every $W(g)$ with $g\in K$ commutes with every step, so the sign fixing $\psi_0$ persists along the walk. The sector has an orthonormal stabilizer basis ((E) of [[S45860]]).
- *Part 2:* take orthonormal bases of the window sectors. The off-diagonal blocks have norm at most $2^{-T/2}$ (sector overlap (B) of [[S45180]]), and block Gershgorin finishes.
- *Extent:* $\xi(v)\le(|U|/\lambda_{\min})\|v\|^2$ follows from Cauchy-Schwarz on the coefficients. The proof re-derives it, since [[S1710]] states it only for Boolean $f$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42125, run 94, PR 195, ids S46580-S46619).
- 2026-12-07 refereed by a fresh-context referee (`02-referee-S46580.md`): Correct, no required fixes. The referee re-derived every step, including the single-sector overlap bound and block Gershgorin. Optional fixes applied:
  - define $A_j$ explicitly in the Statement;
  - add [[S45300]] to `uses`, since (E) is its Lemma 2;
  - note the scope of [[S1710]].

  Neither part is already a card. Status refereed.
