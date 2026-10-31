---
id: S3525
slug: triangular-2-3-forest-pivot-elimination-and-cycle-chord-reduction-01-tower
kind: theorem
status: refuted
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["2-3-forest", "unit-pivot-shift", "cycle-chord", "phantom-collapsible", "01-depth"]
uses: [S2505, S2507, S3085, S3086, S3520, S3720, S3721, S3726]
title: Triangular 2-3 forest pivot elimination and cycle-chord reduction of the deep 0/1 valuation tower
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S4275
statement_sha: 2ad3fa4320e169ec
related: [S0925, S4274]
---

# S3525: Triangular 2-3 forest pivot elimination and cycle-chord reduction of the deep 0/1 valuation tower

## Statement
Call a stabilizer decomposition $(B, t)$ ($t = \sum_{l=1}^M c_l s_l \in \{0,1\}^{2^n}$) **phantom-collapsible above shell $e_0$** ($e_0 \in \{1, 2\}$) if on every realised cell $\Omega_T$ ($|T| \ge 4$) containing pieces of valuation $> e_0$, recursive replacement of exact and gap-$\ge 3$ approximate local phantom pairs (`S3521`, `S3524`) reduces the active pieces above $e_0$ to an effective cell $T_{\mathrm{red}}^*$ of size $|T_{\mathrm{red}}^* \cap H_{>e_0}| \le 3$.
Suppose $(B, t)$ is phantom-collapsible above $e_0 = 2$ in an exchange-minimal basis $B$ attaining $e^{\min}(V, t) = E_{\max}$. Then:
1. **(Cycle-Chord Redundancy):** Every cycle of 2-cells and horizontal 3-cell fusions inside a shell $e > 2$ has trivial $\mu_4$-holonomy (`S2505`, `S2507`, `S3086`), so all cycle chords are redundant constraints on the unit-pivot modes.
2. **(Triangular 2–3 Pivot Elimination):** No top-shell 2–3 component $\mathcal{C} \subseteq H_{=E_{\max}}$ can terminate without an effective downward $(2+1)$ 3-cell step of size $\delta \in \{1, 2\}$ (`S3520`), because any unpinned triangular 2–3 forest mode can be shifted via `S3085`–`S3086` to drop its top shell by $\ge 3$.

## Proof Summary
On a phantom-collapsible configuration, every boundary cell above shell $2$ reduces after local phantom-pair replacement (`S3524`) to an effective 2-cell or $(2+1)$ 3-cell. Thus condition (O3) of `S3520` (irreducible $\ge 4$-cell obstruction) is absent, and `S3520` forces every top-shell component to be pinned by an effective $(2+1)$ 3-cell step of size $\delta \in \{1, 2\}$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Definition 1.6 & Theorem 1.7(1).

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N74.md`, under this card.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Minor: definition embedded in a theorem card; (1) vague Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: proof needs only collapse on $\Omega_T$, so S3523, S3524 are replaced by S3726; review Minor stands.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N74.md`): Wrong. Rigid 30-piece product of the chain $L=1$ with a 5-piece span: all hypotheses hold, the top-shell component $\{u\otimes g\}$ has no effective step and no shift exists. Clause 1 fails on 2-cell plus 3-cell loops. |
- 2026-10-31 Clause 2 fails on a rigid 30-piece product (attacks/round36-referee/referee-N74.md); definition moved to S4274, true clauses to S4275; attacks/round36-referee/Y11-report.md.
