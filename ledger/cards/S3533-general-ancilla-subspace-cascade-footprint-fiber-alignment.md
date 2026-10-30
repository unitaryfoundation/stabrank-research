---
id: S3533
slug: general-ancilla-subspace-cascade-and-footprint-fiber-alignment-k-ancilla-lifts
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["lossless-lifts", "ancilla-subspace", "fiber-alignment", "two-strand-chain", "S1322"]
uses: [S2281, S2282, S2502, S2506, S3530, S3532]
title: General ancilla-subspace cascade, level-0 carry propagation, and footprint fiber alignment for k-ancilla lifts
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S3729
statement_sha: 505cbff198a37cd2
related: [S1322]
---

# S3533: General ancilla-subspace cascade, level-0 carry propagation, and footprint fiber alignment for k-ancilla lifts

## Statement
Let $\tilde{t}(x, y) = \sum_{l \in \mathcal{B}} \gamma_l \tilde{s}_l(x, y) \in \{0,1\}^{2^{n+k}}$ be any $k$-ancilla lift of the deep two-strand chain target $c$ (`S2280`) with root vertical fiber dimension $d_0 = k - \dim U_{u^0}$, such that either (a) $\mathrm{supp}(b_z) \subseteq S_V$ for all $z \in \mathbb{F}_2^k$ and $\gamma \ne 0$, or (b) $\delta = 2$ and $\gamma \notin 2^{d_0+1}\mathbb{Z}[i]$. Then:
1. **(Uniform Active Frequency Flat $U_l = U_{u^0}$):** For every $z \in U_{u^0}$, the downward $\varpi$-adic cascade (`S2281`–`S2282`) forces $z \in U_l$ and $a_l(z) = 0$ for all $l \in \mathcal{B}$; and for $z \notin U_{u^0}$, top-shell single-piece prohibition (`S2502`) on the highest active level forces $J_z = \{l \in \mathcal{B} : z \in U_l\} = \emptyset$. Thus $U_l = U_{u^0} =: U$ ($\dim U = k - d_0$) and $\mathrm{supp}(\tilde{s}_l) \subseteq A_l \times \mathbb{F}_2^k$ for all $l \in \mathcal{B}$.
2. **(Vertical Fiber Alignment Across Overlaps):** For each $l \in \mathcal{B}$ and $x \in A_l$, $\mathrm{supp}(\tilde{s}_l(x, \cdot)) = F_l(x) = y_{l,0} + M_l x + U^\perp$ is an affine coset of $U^\perp$ of size $2^{d_0}$. On the level-0 overlap $Q_0 \times \{0\}$, cancelling the valuation $-(2L+\delta)$ piece $\gamma_{u^0}\tilde{s}_{u^0}(x, y)$ modulo $R$ requires both level-0 bridge pieces $B^0_0, B^0_1$ to be non-zero on $F_{u^0}(x)$ (`S2506`), forcing $F_{B^0_0}(x) = F_{B^0_1}(x) = F_{u^0}(x)$ for all $x \in Q_0$. By induction down the chain $j = 1, \dots, L$, on every footprint overlap $F^j_a \times \{j\}$, the child pieces at level $j$ have vertical fiber $F_l(x)$ identical to their parent piece $B^{j-1}_a$ for all $x \in F^j_a$.

## Proof Summary
If $z \notin U_{u^0}$ had a non-empty active set $J_z$, the piece(s) in $J_z$ at maximum valuation $E_z < 2L+\delta$ would be uncancelled on their parent overlap flat (since the parent is absent from $J_z$), violating `S2502`. Thus $U_l = U$ for all $l \in \mathcal{B}$. On each overlap flat $Q_0$ or $F^j_a$, `S2502`/`S2506` requires both child pieces to cover $\mathrm{supp}(\tilde{s}_{\mathrm{parent}}(x, \cdot))$; since all vertical fibers have equal size $2^{d_0}$, inclusion forces equality $F_{\mathrm{child}}(x) = F_{\mathrm{parent}}(x)$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.4.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): "all fibres are cosets of size $2^{d_0}$" false for quadratic phases

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: clause 1 is S3729, the case $d_0>0$ does not occur by S2282(1); clause 2 fails on the same lift; the alignment survives as S3731.
