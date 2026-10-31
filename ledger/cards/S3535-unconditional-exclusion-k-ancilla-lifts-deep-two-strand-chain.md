---
id: S3535
slug: unconditional-exclusion-lossiness-k-ancilla-lifts-deep-two-strand-chain-targets
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["lossless-lifts", "two-strand-chain", "no-deep-lifts", "S1322", "S1546"]
uses: [S2282, S3528, S3532, S3533, S3534]
title: Unconditional exclusion / lossiness of k-ancilla lifts of deep two-strand chain targets in the non-degenerate cascade regime
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S4295
statement_sha: 6acdecd9af5a63da
related: [S1322, S1546, S2508]
---

# S3535: Unconditional exclusion / lossiness of k-ancilla lifts of deep two-strand chain targets in the non-degenerate cascade regime

## Statement
Let $c \in V \cap \{0,1\}^{2^n}$ be the deep two-strand chain target (`S2280`) of minimal depth $e^{\min}(V, c) = 2L + \delta > 2\log_2 M + 2$ ($M = \chi(c) = 2L + 1$ or $2L + 3$, $L \ge 3$). Let $\tilde{t}(x, y) = \sum_{l \in \mathcal{B}} \gamma_l \tilde{s}_l(x, y) \in \{0,1\}^{2^{n+k}}$ be any $k$-ancilla lift of $c$ with Walsh slices $b_z(x) = \sum_{y \in \mathbb{F}_2^k} \varphi(y)(-1)^{z \cdot y}\tilde{t}(x, y)$ ($\varphi \in \mu_4^{2^k}$) and main slice $b_0 = \gamma c$ ($\gamma \ne 0$).
Whenever either:
- **(Regime A — Support-Preserving Walsh Slices):** $\mathrm{supp}(b_z) \subseteq S_V$ for all $z \in \mathbb{F}_2^k$ (which includes all slice-in-$V$ lifts and $\varphi = \mathbf{1}_k$ support-preserving lifts), OR
- **(Regime B — Arbitrary Off-Support Lifts with Non-Degenerate Root Coefficient):** $\delta = 2$ and $\gamma \notin 2^{d_0+1}\mathbb{Z}[i]$ where $2^{d_0} = |\mathrm{supp}(\tilde{s}_{u^0}(x, \cdot))|$ (which holds **unconditionally for arbitrary $\varphi \in \mu_4^{2^k}$** whenever $|F_x| = 1$ on $N_0 \times \{0\}$, and for $\varphi = \mathbf{1}_k$ whenever $|F_x|$ is not divisible by $2^{d_0+2}$),

no rank-$M$ decomposition of $\tilde{t}$ with these pieces can exist (and any $0/1$ lift with aligned cluster cylinders loses at least $L - 1 \ge 2$ stabilizer rank via cut-ideal elimination, $\chi(\tilde{t}) \le M - (L - 1) < M$).

## Proof Summary
By `S2282` and `S3533`, under Regime A or Regime B every piece $l \in \mathcal{B}$ has $U_l = U_{u^0} = U$, $\mathrm{supp}(\tilde{s}_l) \subseteq A_l \times \mathbb{F}_2^k$, and vertical fibers $F_l(x) = y_{l,0} + M_l x + U^\perp$ that coincide on every overlap $Q_0 \times \{0\}$ and $F^j_a \times \{j\}$. Since the levels $\mathbb{F}_2^m \times \{j\}$ are disjoint affine hyperplanes, `S3534` constructs a global affine CNOT section $x \mapsto (x, y_{\mathrm{glob}}(x))$ whose pullback $t^{(0)}(x) = \tilde{t}(x, y_{\mathrm{glob}}(x)) \in \{0,1\}^{2^n}$ is a $0/1$ vector on $\mathbb{F}_2^n$ with piece supports $A_l$ and root valuation $2L+\delta$. By `S2508` / `S3528`, any such $0/1$ vector has depth $\le 2\log_2 M + 2 < 2L + \delta$, a contradiction.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.5(3).

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): $M=2L+1$ or $2L+3$ vs S2280's $4L+2$; applies S3528 without rank attainment

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: $M=4L+2$, not $2L+1$ or $2L+3$; its proof applies S3528 to a pullback, which fails; what survives is S3732, S3733 (partial).
