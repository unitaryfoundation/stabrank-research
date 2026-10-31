---
id: S2740
aliases: [S2740]
kind: lemma
title: "Exact Z4-quadratic phase reconstruction on downward coordinate subcubes from lower Hamming shells and origin-free constant-phase propagation at k = 5"
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N08.md]
priority: high
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-23
uses: []
related: [S2741, S2742, S2744, S2745, S2746]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, z4-quadratic-phase, lower-hamming-shells, free-cone-subcube, finite-difference, round31]
statement_sha: e3b403e8fa04f465
---

## Statement

Let $m \ge 3$, let $q : \mathbb{F}_2^m \to \mathbb{Z}_4$ be any $\mathbb{Z}_4$-quadratic form
$$q(x) \equiv c_0 + \sum_{r=1}^m a_r x_r + 2 \sum_{1 \le r < s \le m} b_{rs} x_r x_s \pmod 4 \qquad (c_0, a_r \in \mathbb{Z}_4,\ b_{rs} \in \{0, 1\}),$$
let $\tau(x) := i^{q(x)} \in \mu_4$, and for $0 \le w \le m$ let $S_w(q) := \sum_{y \in \Lambda_w(\mathbb{F}_2^m)} q(y) \pmod 4$. Then:
1. **(Universal Reconstruction from $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$):** Because $\Delta^3 q \equiv 0 \pmod 4$, the value of $q$ and $\tau$ at the top vertex $\mathbf{1}_m = e_1 + \dots + e_m \in \Lambda_m(\mathbb{F}_2^m)$ is uniquely determined by the values of $q$ on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$:
   $$q(\mathbf{1}_m) \equiv \binom{m-1}{2} q(0) - (m - 2) \sum_{r=1}^m q(e_r) + \sum_{1 \le r < s \le m} q(e_r + e_s) \pmod 4,$$
   $$\tau(\mathbf{1}_m) = \tau(0)^{\binom{m-1}{2}} \left(\prod_{r=1}^m \tau(e_r)\right)^{-(m-2)} \prod_{1 \le r < s \le m} \tau(e_r + e_s).$$
   In particular, at $m = 3$, $q(e_1 + e_2 + e_3) \equiv q(0) - S_1(q) + S_2(q) \pmod 4$.
2. **(Exact Reconstructions at $m = 5$ Including Origin-Free Identities):** At $m = 5$:
   $$q(\mathbf{1}_5) \equiv 2 q(0) + S_1(q) + S_2(q) \equiv -S_1(q) + 2 S_2(q) - S_3(q) \equiv S_1(q) - S_2(q) + 2 S_4(q) \pmod 4.$$
3. **(Origin-Free Constant-Phase Propagation on $\Lambda_1 \cup \Lambda_2$ for $m \equiv 1, 2 \pmod 4$):** If $m \equiv 1 \text{ or } 2 \pmod 4$ (in particular $m = 5$) and $q$ is constant equal to $q_0 \in \mathbb{Z}_4$ on $\Lambda_1(\mathbb{F}_2^m) \cup \Lambda_2(\mathbb{F}_2^m)$ (with no assumption on $q(0)$), then
   $$q(\mathbf{1}_m) = q_0 \qquad \text{and} \qquad \tau(\mathbf{1}_m) = i^{q_0}.$$

## Description

Establishes the exact reconstruction of any $\mathbb{Z}_4$-quadratic phase $\tau_l(x) = i^{q_l(x)}$ at the top vertex $\mathbf{1}_S \in \Lambda_k$ of a downward coordinate subcube $Q_S \subseteq \mathcal{Q}_0(A_l)$ from its values on the lower outside-layer Hamming shells $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$, together with origin-free reconstructions and constant-phase propagation from $\Lambda_1 \cup \Lambda_2$ alone at $k = 5$.

## Evidence

Proved in `attacks/round31-argon/23-lower-weight-shells-pinning.md` Section 1 (Lemma 1.1) and verified exhaustively in `scripts/r31_23_lower_shells_check.py`.

## History

- 2026-10-22 created in round 31 wave 2 by agent 23.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N08.md`): Correct. All three clauses verified by direct coefficient expansion, including all three $m=5$ identities and the parity of $\binom{m+1}{2}$. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: the proof invokes no card; S2568 only set up $\mathcal Q_0$ in prose (attacks/round36-referee/referee-N08.md).
- 2026-10-30 N08 uses correction: the proof invokes no card; the card lives on $F_2^m$; attacks/round36-referee/Z6-report.md.
