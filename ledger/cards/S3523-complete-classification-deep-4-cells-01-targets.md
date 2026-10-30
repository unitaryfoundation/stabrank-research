---
id: S3523
slug: complete-classification-and-unit-pivot-pruning-deep-4-cells-01-targets
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["4-cell", "01-depth", "unit-pivot-shift", "boundary-classification", "phantom-pairs"]
uses: [S2502, S2506, S3520, S3521, S3522, S3928, S3664, S3667]
title: Complete classification and unit-pivot pruning of deep 4-cell boundary obstructions for 0/1 targets
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S3723
statement_sha: 3df805da04e6ef6d
related: [S0925]
---

# S3523: Complete classification and unit-pivot pruning of deep 4-cell boundary obstructions for 0/1 targets

## Statement
Let $\Omega_T \ne \emptyset$ be a realised 4-cell for $t = \sum_{l=1}^M c_l s_l \in \{0,1\}^{2^n}$ with $T = \{l_1, l_2, l_3, l_4\}$ ordered by $e_1 \ge e_2 \ge e_3 \ge e_4$ and $e_1 \ge 3$. Then $e_1 = e_2$ (`S2502`), and:
1. **Type $(2+1+1)$ ($e_1 = e_2 > e_3 > e_4$):**
   - If $\delta_{13} = e_1 - e_3 \in \{1, 2\}$, $\{l_1, l_2\} \to l_3$ forms a bounded downward step of size $\delta_{13} \in \{1, 2\}$.
   - If $\delta_{13} \ge 3$, $\{l_1, l_2\}$ is an approximate local phantom pair modulo $\varpi^{-(e_1-3)}R$ on $\Omega_T$; by `S3521`(3), $\tilde{s}_{l_1} = \zeta_{12}\tilde{s}_{l_2}$ on $W_T$, $c_{\mathrm{eff}} = c_{l_1}\zeta_{12} + c_{l_2} \ne 0$ (since $e_3 > e_4$ forbids a residual 2-cell), $e_{\mathrm{eff}} = e_3$ is locked with $\delta_{34} = e_3 - e_4 \in \{1, 2\}$, and $d_{l_1}s_{l_1} + d_{l_2}s_{l_2} = 0$ on $\Omega_T$ so the cell **cannot obstruct** a top-shell unit-pivot shift (`S3520`).
2. **Type $(2+2)$ ($e_1 = e_2 > e_3 = e_4$, $\delta = e_1 - e_3 \ge 1$):**
   - Whenever $\delta \ge 2$, $\tilde{s}_{l_1} = \zeta_{12}\tilde{s}_{l_2}$ on $W_T$ with $u_{l_1}\zeta_{12} + u_{l_2} = 0$, so $d_{l_1}s_{l_1} + d_{l_2}s_{l_2} = 0$ on $\Omega_T$ and the cell **cannot obstruct** a top-shell unit-pivot shift (`S3520`).
   - When $\delta = 1$, the cell links $(l_1, l_2)$ to $(l_3, l_4)$ by a bounded step of size $\delta = 1$.
3. **Type $(3+1)$ ($e_1 = e_2 = e_3 > e_4$):** **Strictly impossible** on any non-empty $\Omega_T$ because three odd Gaussian units at shell $e_1 \ge 1$ sum to $1 + 1 + 1 \equiv 1 \not\equiv 0 \pmod{\varpi R}$ and cannot cancel modulo $\varpi^{-(e_1-1)}R$.
4. **Flat Type $(4)$ ($e_1 = e_2 = e_3 = e_4 = e \ge 1$):** At each $x \in \Omega_T$, the four leading units partition into two opposite pairs $\{\eta, -\eta\}, \{\eta', -\eta'\}$ modulo $\varpi R$.

## Proof Summary
Follows from $\varpi$-adic parity and `S3521`(3): on Type $(3+1)$, multiplying by $\varpi^{e_1}$ mod $\varpi R$ gives $1+1+1 \equiv 1 \equiv 0 \pmod{\varpi R}$, a contradiction. On Type $(2+1+1)$ with $\delta_{13} \ge 3$ and Type $(2+2)$ with $\delta \ge 2$, `S3521`(3) locks $\tilde{s}_{l_1} = \zeta_{12}\tilde{s}_{l_2}$ and $u_{l_1}\zeta_{12} + u_{l_2} = 0$, killing $d_{l_1}s_{l_1} + d_{l_2}s_{l_2}$ on $\Omega_T$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.4.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): (1) $\delta_{34}\in\{1,2\}$ not forced; (4) units $\{1,1,i,i\}$ refute the pairing

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: $\delta_{34}\in\{1,2\}$ not forced and 'on $W_T$' false; successors S3723, S3724, S3725; clause 3 is S2500.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3089 to S3928, S3664, S3667.
