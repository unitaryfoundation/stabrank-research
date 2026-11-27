---
id: S3507
title: Exact subflat partition and Walsh bilinear-form inversion theorem under H^n D_B
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N97.md]
priority: archived
tags: [stabilizer-rank, Clifford, walsh-hadamard, symplectic, full-support]
uses: [S2322]
related: [S2323, S2324, S0001, S0100]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 646016b1ea80caf4
---

## Statement

Let $s_l(x) = \mathbf{1}_{A_l}(x) i^{\phi_l(x)}$ be an unnormalized computational-basis stabilizer state on an affine flat $A_l = x_{0,l} + U_l \subseteq \mathbb{F}_2^n$ ($\dim U_l = d_l$) with symmetric bilinear form $Q_l$ on $U_l$, and let $B \in \mathrm{Sym}_n(\mathbb{F}_2)$. Let $K_l := \ker((Q_l + B)|_{U_l}) \le U_l$ be the radical of the restricted symmetric bilinear form $R_{l,B} = (Q_l + B)|_{U_l}$, and choose a complement $\widetilde{U}_l \le U_l$ with $U_l = \widetilde{U}_l \oplus K_l$ (basis matrix $G_l \in \mathbb{F}_2^{n \times \tilde{d}_l}$). Then:
1. The post-Hadamard support codimension is $t_l(B) := t(H^{\otimes n} D_B |s_l\rangle) = \dim_{\mathbb{F}_2} K_l = \dim_{\mathbb{F}_2} \ker((Q_l + B)|_{U_l})$.
2. Partitioning $A_l$ into the $2^{t_l(B)}$ parallel subflats $\widetilde{A}_{l,\kappa} := (x_{0,l} \oplus \kappa) + \widetilde{U}_l$ ($\kappa \in K_l$) of dimension $\tilde{d}_l = d_l - t_l(B)$, each subflat state $\tilde{s}_{l,\kappa} = s_l \mathbf{1}_{\widetilde{A}_{l,\kappa}}$ has non-degenerate quadratic form on $\widetilde{U}_l$ and maps under $H_u^{\otimes n} D_B$ to a single full-support quadratic-phase state $\hat{\tau}_{l,\kappa}$ on $\mathbb{F}_2^n$ of constant modulus $2^{\tilde{d}_l / 2}$.
3. For all $\kappa \in K_l$, the full-support states $\hat{\tau}_{l,\kappa}$ share the identical symmetric bilinear form
   $$
   M^{(l)} = G_l \big(G_l^T (Q_l + B) G_l\big)^{-1} G_l^T \in \mathrm{Sym}_n(\mathbb{F}_2), \qquad \mathrm{rk}_{\mathbb{F}_2}(M^{(l)}) = d_l - t_l(B), \qquad \mathrm{im}(M^{(l)}) = \widetilde{U}_l \subseteq U_l.
   $$

## Proof

Because $K_l = \ker((Q_l + B)|_{U_l})$, the quadratic phase $\phi_l + q_B$ splits additively on $K_l \oplus \widetilde{U}_l$, with $G_l^T (Q_l + B) G_l \in \mathrm{GL}_{\tilde{d}_l}(\mathbb{F}_2)$ invertible on $\widetilde{U}_l$. Completing the square in the Gauss sum over $w = G_l v \in \widetilde{U}_l$ yields a full-support quadratic phase on $\mathbb{F}_2^n$ of modulus $2^{\tilde{d}_l / 2}$ and bilinear matrix $G_l (G_l^T (Q_l + B) G_l)^{-1} G_l^T$ independent of $\kappa \in K_l$. Verified in `scripts/r32_13_walsh_dicke_check.py` (Test 5).

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: completing the square gives $M=G(G^T(Q+B)G)^{-1}G^T$; rank and image verified
- 2026-10-29 spurious `uses` entries removed: S2320 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Minor. Formula rechecked by completing the square, also for $t_l>0$. Claim 2's "non-degenerate quadratic form" must mean $(Q_l+B)$ on $\widetilde U_l$, not $Q_l$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
