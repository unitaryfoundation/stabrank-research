---
id: S37102
aliases: [S37102]
kind: proposition
title: five-term local paddings exist at every block projection, in Odd x Odd parity form, sharing block-directed Paulis - no argument reading only a padded sub-sum proves NP or NP-B at any threshold
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S36862, S36864, S37101]
assumes: []
concludes: []
related: [S36476, S36822, S36863, S36823, S36661, S0316, S36473]
proofs: [attacks/round55-beyond-linear/19-LNP0-adversary.md]
referees: [attacks/round55-beyond-linear/21-referee-19.md]
superseded_by:
tags: [padding, local, barrier, counterexample, W-state, product, second-layer]
lean:
statement_sha: 9a5e6a59e8aa43ad
---

## Statement

Let $h=\mathbf 1_C$, $S$ and $t$ be as in S37101, on blocks $B_1,B_2$. For $m\ge2$ let $B_3$ be $m$ further qubits, $s=\mathbf 1_{\mathrm{Even}_m}$ on $B_3$ and $B_2'=B_2\cup B_3$. Then $S\otimes s=\{u\otimes s:u\in S\}$ is an optimal decomposition of $h\otimes s$ of lexicographically minimal profile, $t\otimes s$ has maximal dimension in it, $h\otimes s$ vanishes on $A_{t\otimes s}$, $\dim\pi_{B_2'}(A_{t\otimes s})=m$, every support lies in $\mathrm{Odd}_{B_1}\times\mathrm{Odd}_{B_2'}$, and for all $i\ne j$ in $B_3$ the Hermitian Pauli $X_iX_j$ fixes every term. With $s=|+\rangle^{\otimes m}$ everything except the parity claim holds, with $\dim\pi_{B_3}(A_{t\otimes s})=m$ and $X_iX_j$ ($i\ne j\in B_3$) fixing every term.

## Description

Inflation (S36862) applied to the counterexample S37101; the parity claim is a direct check (support points $(x_{ij},y)$ with $|y|$ even). The relative phases of the terms on $A_t$, hence all invariance codimensions $\sigma_u$ ($=2$ here), are those of S37101, so for $m\ge18$ the padding is an aligned prefix with a shared block Pauli: a local instance of case (B) of S36473 and of S36821(b). With S36864 (converse part, now unconditional): no argument that sees only the padded sub-sum, its coefficients, its block projection, its shared Paulis and the S0316 parity structure proves S36476 or S36822, at any threshold, polynomial or not. The LNP0 route (S36863 via S36864 to S36822 and S36823) to S1125 is closed. S36476 and S36822 themselves are not refuted: the inflated vector is not a sub-vector of any $W_a\otimes W_b$ (it is nonzero at points of $B_2'$-weight at least 3), and inside a decomposition of $W_a\otimes W_b$ the four chords of S37101 are grid points that other terms must cover (S37103).

## Evidence

`attacks/round55-beyond-linear/19-LNP0-adversary.md`, Section 1.3 (Corollary 3).

## History

- 2026-11-23 created in round 55 by line 19 (LNP0 adversary).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/21-referee-19.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
