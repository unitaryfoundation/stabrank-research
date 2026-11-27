---
id: S3509
title: Support-dimension dual rank identity and principal-minor bound for Walsh bilinear forms
kind: proposition
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md]
priority: archived
tags: [stabilizer-rank, walsh-hadamard, symplectic, support-dimension]
uses: [S3507]
related: [S2303, S2323, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 6e9d1015ae2c8d4f
---

## Statement

For each computational-basis stabilizer state $s_l$ with support flat $A_l = x_{0,l} + U_l$ ($\dim_{\mathbb{F}_2} U_l = d_l$) and Walsh bilinear form $M^{(l)} \in \mathrm{Sym}_n(\mathbb{F}_2)$ under $H_u^{\otimes n} D_B$:
1. $\mathrm{rk}_{\mathbb{F}_2}(M^{(l)}) = d_l - t_l(B) \le d_l$, and $\mathrm{im}(M^{(l)}) = \widetilde{U}_l \subseteq U_l$.
2. For every coordinate subset $J \subseteq [n]$, let $\pi_J : \mathbb{F}_2^n \to \mathbb{F}_2^J$ denote coordinate restriction. Then
   $$
   \mathrm{rk}_{\mathbb{F}_2}\big(M^{(l)}_{J,J}\big) \le \mathrm{rk}_{\mathbb{F}_2}\big(M^{(l)}_{J,[n]}\big) = \dim_{\mathbb{F}_2}\big(\pi_J(\widetilde{U}_l)\big) \le \min\big(|J|,\, d_l - t_l(B)\big).
   $$
3. In particular, any computational-basis piece of dimension $d_l < k$ has $\mathrm{rk}_{\mathbb{F}_2}(M^{(l)}_{S,S}) \le \mathrm{rk}_{\mathbb{F}_2}(M^{(l)}_{S,[n]}) \le d_l < k$ for every $k$-subset $S \in \binom{[n]}{k}$.

## Proof

By `S3507`, $M^{(l)} = G_l (A_l^{\mathrm{sym}})^{-1} G_l^T$ where $\mathrm{col}(G_l) = \widetilde{U}_l \subseteq U_l$ has dimension $\tilde{d}_l = d_l - t_l(B)$ and $(A_l^{\mathrm{sym}})^{-1} G_l^T$ has full row rank $\tilde{d}_l$. Restricting rows to $J$ replaces $G_l$ by $\pi_J(G_l)$, whose rank is $\dim_{\mathbb{F}_2}(\pi_J(\widetilde{U}_l)) \le \min(|J|, \tilde{d}_l)$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: rank identity verified
- 2026-10-29 spurious `uses` entries removed: S3505 (referee review: not used by the proof).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
