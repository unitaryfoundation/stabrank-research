---
id: S2281
aliases: [S2281]
kind: theorem
title: "direction-space decoupling and gear-train support back-propagation for two-strand chain lifts"
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0662, S0663, S1320, S1540, S1541, S1680, S2280, S4254]
assumes: []
concludes: []
related: [S1322, S1546, S2183, S2282, S2283, S4290]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: S4290
tags: [chain, lossless-lifts, direction-space, support-rigidity, round30]
lean:
statement_sha: 784a7c03751ec569
---

## Statement

Under the hypotheses and notation of [[S2280]], let $D^j_a := \mathrm{dir}(T^j_a) = \mathrm{dir}(F^{j-1}_a) \le \mathbb{F}_2^m$ ($1 \le j \le L$, $a \in \{1, 2\}$) be the strand direction subspaces of the non-degenerate two-strand chain ($D^j_1 \ne D^j_2$ for all $1 \le j \le L$).

1. **(Strand Decoupling and Local Dichotomy at Level $j$):** At each level $j \in \{1, \dots, L\}$ where $\tilde{Z}_{j-1, z} \subseteq \mathbb{F}_2^m \times \{k_{j-1}\}$, because $D^j_1 \ne D^j_2$, the level-$j$ $\bmod\,\varpi$ support equation of [[S2280]](3) decouples across the two strands $a \in \{1, 2\}$ on every level $k \ne k_{j-1}$, forcing each strand $a \in \{1, 2\}$ into one of two local configurations:
   - **(Possibility A — Uncollapsed strand):** $o_{B^{j-1}_a} \ne 0$ and $o_{u'^j_a} \ne 0$, with $\mathrm{supp}(o_{B^{j-1}_a}) = (\tilde{F}^{j-1}_{a,z} \times \{k_{j-1}\}) \sqcup (\tilde{T}^j_{a,z} \times \{k_j\})$ and $\mathrm{supp}(o_{u'^j_a}) = \tilde{T}^j_{a,z} \times \{k_j\}$, where $k_j = k_{j-1} \oplus (j-1) \oplus j$ and $\tilde{T}^j_{a,z} = \tilde{F}^{j-1}_{a,z} + c^{j-1}_a$ is a single coset of $D^j_a$. When $j < L$, reducing $\varpi^{-v_j}b_z$ modulo $\varpi^2 = 2i$ on $\tilde{T}^j_{a,z} \times \{k_j\}$ forces $o_{u'^j_a}/o_{B^{j-1}_a} = (-1)^{\tilde{q}^j_{a,z}} \in \{\pm 1\}$, yielding the integral residual $e^j_a n^j_a o_{B^{j-1}_a}$ on $\tilde{N}^j_{a,z} = \{\tilde{q}^j_{a,z}=1\} \times \{k_j\}$ and a valuation-$v_{j+1}$ residual on the affine hyperplane $\tilde{F}^j_{a,z} \times \{k_j\} = \{\tilde{q}^j_{a,z}=0\} \times \{k_j\} \subseteq \tilde{T}^j_{a,z} \times \{k_j\}$.
   - **(Possibility B — Collapsed strand):** $o_{B^{j-1}_a} = 0$ and $\mathrm{supp}(o_{u'^j_a}) = \tilde{F}^{j-1}_{a,z} \times \{k_{j-1}\}$, which leaves strand $a$ with empty support on level $k_j$.
2. **(Complete Support-Preservation When $k_0(z) = 0$):** Suppose $o_{u^0}$ is non-zero and supported on $G_0 \times \{0\}$ ($k_0(z) = 0$), and either (i) $\mathrm{supp}(b_z) \subseteq S_V$, or (ii) $\delta = 2$ ($e^{\min}(V,c) = 2L+2$). Then leaf parity $b_z \equiv c \not\equiv 0 \pmod{2\mathbb{Z}[i]}$ on $T^L_a \times \{L\}$ rules out Possibility B at every level, pins $\tilde{T}^L_{a,z} = T^L_a$ at the leaf $j = L$, and back-propagates upward through the coupled inclusion chain $\tilde{F}^{j-1}_{a,z} = \tilde{T}^j_{a,z} + c^{j-1}_a \subseteq \tilde{T}^{j-1}_{a,z}$ ($j = L, L-1, \dots, 1$) to force
   $$z \in U_l \quad (o_l \ne 0) \qquad\text{and}\qquad \mathrm{supp}(o_l) \;=\; A_l \quad (\alpha_l(z) \in W_l) \qquad \forall l \in \mathcal{B}.$$

## Description

This theorem resolves the central structural difficulty of off-support Walsh shifts on two-strand chains when the root pair $(u^0, u'^0)$ stays on level $0$ ($k_0(z) = 0$). Because the two strands have distinct direction subspaces $D^j_1 \ne D^j_2$ at every level $1 \le j \le L$, no non-zero single-coset indicator of $D^j_1$ can cancel a single-coset indicator of $D^j_2$. Under Possibility A, the bridge piece $B^{j-1}_a$ rigidly links the level-$(j-1)$ half-flat $\tilde{F}^{j-1}_{a,z}$ to the level-$j$ flat $\tilde{T}^j_{a,z} = \tilde{F}^{j-1}_{a,z} + c^{j-1}_a$, while the $\bmod\,\varpi^2$ cancellation on $\tilde{T}^j_{a,z}$ places the next level's active half-flat $\tilde{F}^j_{a,z}$ inside $\tilde{T}^j_{a,z}$. Because a coset $\tilde{T}^j_{a,z}$ of $D^j_a$ is uniquely determined by any non-empty subset $\tilde{F}^j_{a,z} \subseteq \tilde{T}^j_{a,z}$, pinning $\tilde{T}^L_{a,z} = T^L_a$ at the leaf level $L$ (via $\mathrm{supp}(b_z) \subseteq S_V$ or via $b_z \equiv c \pmod\varpi$ on level $L$ when $\delta = 2$) locks the entire $L$-level tower upward like a gear train: $\tilde{T}^L_{a,z} = T^L_a \implies \tilde{F}^{L-1}_{a,z} = F^{L-1}_a \subseteq T^{L-1}_a \implies \tilde{T}^{L-1}_{a,z} = T^{L-1}_a \implies \dots \implies \tilde{F}^0_{a,z} = F^0_a$.

## Evidence

- Proved in `attacks/round30-structure/31-referee26-off-support-lifts.md` (Lemma 2.3 and Theorem 2.2).
- Verified in `scripts/r30_31_check.py` (Tests 4 and 5) on $L=1$ (out of $2,025$ support-coset tuples, only the $4$ tuples $\{(A_{B^0_a}, A_{u'^1_a}), (0, F^0_a)\}^2$ satisfy the $\bmod\,\varpi$ equation, and leaf parity uniquely selects $(A_{B^0_1}, A_{u'^1_1}, A_{B^0_2}, A_{u'^1_2})$) and $L=2$ ($23,409$ level-1 tuples and $314,721$ level-2 tuples), as well as across all $128$ deep parity classes of Trials 1 and 2 in `r30_04_lib.py` (`non_pres_when_u0_preserves_G0 = 0`).

Refuted in round 36: the counterexample is in `attacks/round36-referee/Y13-report.md`, under this card.

## History

- 2026-10-14 created in round 30 by route 31.
- 2026-10-31 Clause 2 is false: Example K, attacks/round36-referee/referee-N72.md, rechecked in attacks/round36-referee/Y13-note.md Section 1; $o_{B^0_a}=0$ at $z=1$, $L=3$. Successor keeps the level trichotomy. attacks/round36-referee/Y13-report.md.
- 2026-10-31 Uses U_l and the shift maps of clause 2, kept in S4254; no dimension formula. attacks/round36-referee/Y9-report.md.
- 2026-10-31 Example K of `attacks/round36-referee/referee-N72.md` was rechecked entry by entry in `attacks/round36-referee/referee-N120.md` and is valid.
