---
id: S3534
slug: global-cnot-fiber-trivialization-and-cylinder-bridge-forest-rank-deficit-theorem
kind: theorem
status: deprecated
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["cnot-trivialization", "bridge-forest", "cut-ideal", "rank-deficit", "lossless-lifts"]
uses: [S2203, S3728, S4272, S4273]
title: Global CNOT fiber-trivialization and cylinder bridge-forest rank-deficit theorem for k-ancilla lifts
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S4411
statement_sha: e2ddbd4aba5dcfc5
related: [S1322, S4294, S4411]
---

# S3534: Global CNOT fiber-trivialization and cylinder bridge-forest rank-deficit theorem for k-ancilla lifts

## Statement
Let $\tilde{t}(x, y) = \sum_{l=1}^M \gamma_l \tilde{s}_l(x, y) \in \{0,1\}^{2^{n+k}}$ be a $k$-ancilla lift of a bridge-forest target $c$ (or two-strand chain target) with clusters $C_0, C_1, \dots, C_K$ supported on affine flats $A_p \subseteq \mathbb{F}_2^n$, such that $\mathrm{supp}(\tilde{s}_l) = \{(x, y) \in A_p \times \mathbb{F}_2^k : y \in F_p(x)\}$ with $F_p(x) = y_{p,0} + M_p x + U^\perp$ for all $l \in C_p$, and $F_p(x) = F_q(x)$ on every bridge overlap $F_b = A_p \cap A_q$ (`S3533`).
1. **(Global Affine CNOT Trivialization on Forests and Level-Stratified Chains):** Because $F_p(x) = F_q(x)$ for all $x \in A_p \cap A_q$, the linear maps $M_p : W_p \to \mathbb{F}_2^k / U^\perp$ agree on $W_p \cap W_q$ and their affine offsets agree on $A_p \cap A_q$. On any bridge forest where the cluster flats $A_p$ either lie in distinct level hyperplanes or have tree-compatible direction spaces, there exists a global affine map $y_{\mathrm{glob}}(x) = y_0 + M_{\mathrm{glob}} x : \mathbb{F}_2^n \to \mathbb{F}_2^k$ such that $F_p(x) = y_{\mathrm{glob}}(x) + U^\perp$ for all $p$ and all $x \in A_p$.
2. **(Reduction to a $0/1$ Vector on $\mathbb{F}_2^n$ via Graph Section):** Applying the invertible affine CNOT transformation $(x, y) \mapsto (x, y + y_{\mathrm{glob}}(x))$ on $\mathbb{F}_2^n \times \mathbb{F}_2^k$ aligns every piece's vertical fiber to $U^\perp$. Restricting to $(x, y_{\mathrm{glob}}(x))$ yields a $0/1$ vector $t^{(0)}(x) := \tilde{t}(x, y_{\mathrm{glob}}(x)) = \sum_{l=1}^M \gamma'_l s''_l(x) \in \{0,1\}^{2^n}$ on $\mathbb{F}_2^n$ with $\mathrm{supp}(s''_l) = A_l$, to which both the Cut-Ideal Rank-Deficit Theorem (`S2202`–`S2203`, saving $r_p - 1 \ge 1$ per interior cluster) and the Logarithmic $0/1$ Depth Bound (`S2508`, `S3528`) apply directly.

## Proof Summary
Agreement of $y_{p,0} + M_p x + U^\perp = y_{q,0} + M_q x + U^\perp$ on every bridge flat $F_b = A_p \cap A_q$ implies compatibility of the affine maps $x \mapsto y_{p,0} + M_p x \pmod{U^\perp}$ across all edges of the bridge forest. Extending to a global affine map $y_{\mathrm{glob}}(x)$ and pulling back $\tilde{t}$ along the graph section $x \mapsto (x, y_{\mathrm{glob}}(x))$ preserves $\{0,1\}$-values and restricts each lifted stabilizer state $\tilde{s}_l$ to a stabilizer state $s''_l$ on $\mathbb{F}_2^n$ with support $A_l$ and valuation $v_\varpi(\gamma'_l) = v_\varpi(\gamma_l)$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.5(1)–(2).

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Gap: "tree-compatible direction spaces" undefined; S2202/S2203 need rank attainment
- 2026-10-30 attacks/round35-repair/succ-14-report.md: replace $U^\perp$ by $D$; S3731 gives equal fibres on overlaps but no affine section; missing: meaning of tree-compatible, affine gluing, rank attainment for S2202, S2203.
- 2026-10-31 Cites the saving per interior block, kept in S4272, S4273; its own gaps stand. attacks/round36-referee/Y11-report.md.
- 2026-10-31 Fibre equality on overlaps is a hypothesis of the Statement, so S3731 is not invoked; S4294 is the conditional source. attacks/round36-referee/Y13-report.md.
- 2026-10-31 Undefined hypotheses; no section on a strand-shifted two-strand lift; cited S2202, S3528 are refuted and pullbacks can drop rank. Hull-condition gluing and pullback in S4411; see attacks/round38-prove/P10-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q19.md` confirmed the rejection of the sealed text.
