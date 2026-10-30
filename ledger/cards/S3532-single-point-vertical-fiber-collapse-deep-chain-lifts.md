---
id: S3532
slug: single-point-vertical-fiber-collapse-and-constant-flat-fiber-law-deep-chain-lifts
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["lossless-lifts", "vertical-fiber", "complement-atoms", "two-strand-chain", "S1322"]
uses: [S2280, S2282, S3530]
title: Single-point vertical fiber collapse and constant-flat fiber law on complement atoms of deep chain lifts
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S3730
statement_sha: 40155c9d55d7e975
related: [S1322]
---

# S3532: Single-point vertical fiber collapse and constant-flat fiber law on complement atoms of deep chain lifts

## Statement
Let $\tilde{t}(x, y) = \sum_{l \in \mathcal{B}} \gamma_l \tilde{s}_l(x, y) \in \{0,1\}^{2^{n+k}}$ be a $k$-ancilla lift of the deep two-strand chain target $c$ (`S2280`, depth $2L + \delta \ge 4$). Suppose that for every $z \in \mathbb{F}_2^k$ and every piece $l \in \mathcal{B}$, $z \in U_l$ ($U_l = \mathbb{F}_2^k$) and $\mathrm{supp}(s'_l(\cdot, z)) = A_l$ (which holds by `S2282` whenever (a) $\mathrm{supp}(b_z) \subseteq S_V$ and $\gamma \ne 0$, or (b) $\delta = 2$ and $\gamma \notin B_z(0)$). Then:
1. **(Singleton Vertical Fibers of All Pieces):** By `S3530`, $d_l = k - \dim U_l = 0$ for all $l \in \mathcal{B}$, so for every $x \in A_l$, $\mathrm{supp}(\tilde{s}_l(x, \cdot)) = \{y_l(x)\}$ is a single point $y_l(x) = y_{l,0} + M_l x \in \mathbb{F}_2^k$, and $\mathrm{supp}(\tilde{s}_l) \subseteq A_l \times \mathbb{F}_2^k$.
2. **(Single-Point Ancilla Fiber on the Root Atom):** On the root complement atom $N_0 \times \{0\}$, only $\widetilde{A}_{u^0} = A_0 \times \mathbb{F}_2^k$ covers $(x, 0)$, so $\tilde{t}(x, y) = \gamma_{u^0}\tilde{s}_{u^0}(x, y) = \mathbf{1}_{\{y = y_{u^0}(x)\}}$ has a singleton fiber $F_x = \{y_{u^0}(x)\}$ ($|F_x| = 1$) for every $x \in N_0 \times \{0\}$.
3. **(Automatic Odd Unit Property $\gamma \in \mu_4$):** Whenever $|F_x| = 1$ on $N_0 \times \{0\}$, $\gamma(x) = \sum_{y \in F_x} \varphi(y) = \varphi(y_{u^0}(x)) \in \mu_4$ is an odd Gaussian unit ($\gamma \notin 2\mathbb{Z}[i] = B_z(0)$ for $d_0 = 0$), so for $\delta = 2$ the non-degeneracy hypothesis $\gamma \notin B_z(0)$ holds **unconditionally for every $\varphi \in \mu_4^{2^k}$ and every $z \in \mathbb{F}_2^k$**.

## Proof Summary
By `S2282`, $U_l = \mathbb{F}_2^k$ and $a_l(z) = 0$ for all $l \in \mathcal{B}$, so `S3530` confines $\mathrm{supp}(\tilde{s}_l)$ to the graph $\{(x, y_l(x)) : x \in A_l\} \subset A_l \times \mathbb{F}_2^k$. On $N_0 \times \{0\}$, all pieces $l \ne u^0$ vanish identically for all $y \in \mathbb{F}_2^k$, forcing $\tilde{t}(x, y) = \gamma_{u^0}\tilde{s}_{u^0}(x, y) = \mathbf{1}_{\{y = y_{u^0}(x)\}}$ and $|F_x| = 1$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.3.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): single-root chain model contradicts refereed S2280/S0662 (root pair, $M=4L+2$)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: clause 1 false on the lift $\tilde t=c_0\otimes(1,1)$, $\varphi=(1,i)$; clause 2 misses that $u'^0$ also covers $N_0$; S3730 has $|F_x|=|\gamma|^2$.
