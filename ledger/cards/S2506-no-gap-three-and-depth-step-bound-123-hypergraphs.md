---
id: S2506
aliases: [S2506]
kind: theorem
title: "Top-Slice Degree-2 Law, No-Gap->=3 Theorem, and 2 Delta + 2 depth bound on 1-2-3 cell hypergraphs"
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S0164, S0165, S2100, S2120, S2204, S2500, S2501]
assumes: []
concludes: []
related: [S0925, S2124, S2125, S2206, S2505, S2507, S2510, S3811]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: []
superseded_by: S3812
tags: [hypergraph-depth, top-slice, no-gap-theorem, depth-step-chain, three-way-cell, mode-fusion, round31]
statement_sha: f1ddda7037db2cd1
---

## Statement

Let $B = (s_1, \dots, s_M)$ be a linearly independent stabilizer basis of $V \subseteq K^{2^n}$, and let $t = \sum_{l=1}^M c_l s_l \in V \cap R^{2^n}$ (in particular, any $0/1$ target $t \in V \cap \{0,1\}^{2^n}$) have maximum piece depth $E_{\max} := \max_{l \in [M]} (-v_\varpi(c_l))$ and top-depth piece set $W_{\max} := \{l \in [M] : e_l = E_{\max}\}$. Suppose every realised cell $T \in \mathcal{T}$ meeting $U_{\ge 3} := \{l \in [M] : e_l \ge 3\}$ has size $|T| \le 3$ (a **1-2-3 cell hypergraph**, e.g. $\mu \le 3$).

1. **(Top-Slice Intersection Law: $|T \cap W_{\max}| \in \{0, 2\}$):**
   If $E_{\max} \ge 1$ and every realised cell meeting $W_{\max}$ has size $\le 3$, then every $T \in \mathcal{T}$ with $T \cap W_{\max} \ne \emptyset$ satisfies
   $$|T \cap W_{\max}| = 2,$$
   and every connected component $C_r$ of $(W_{\max}, \mathcal{E}(W_{\max}))$ (where $\mathcal{E}(W_{\max}) = \{T \cap W_{\max} : T \in \mathcal{T},\ |T \cap W_{\max}| = 2\}$) has $|C_r| \ge 2$.
2. **(No-Gap-$\ge 3$ Theorem on Every Top-Depth Component):**
   If $E_{\max} \ge 3$, then for **every** connected component $C_r \subseteq W_{\max}$, there must exist at least one realised 3-cell $T = \{i, j, k\} \in \mathcal{T}$ with $i, j \in C_r$ and $k \notin W_{\max}$ such that
   $$e_k \in \{E_{\max} - 2,\ E_{\max} - 1\}$$
   (otherwise $S_{C_r} = \sum_{l \in C_r} \alpha_l s_l = 0$ identically on $\mathbb{F}_2^n$ for unique fourth roots of unity $\alpha_l \in \mu_4$, contradicting linear independence of $B$).
3. **(3-Cell Depth-Step Chain & $2\Delta + 2$ Bound):**
   When every sub-level top component in the valuation-prefix carry filtration $\mathfrak{c}_j$ (`S0164`, `S0165`) steps down to a shallower piece, there exists a chain of $\Delta \ge 1$ disjoint piece pairs $P_1, \dots, P_\Delta \subseteq U_{\ge 3}$ ($\Delta \le |U_{\ge 3}|/2 \le \lfloor M/2 \rfloor$) linked by 3-cells $P_m \cup \{k_m\} \in \mathcal{T}$ with depth steps $e(P_m) - e_{k_m} \in \{1, 2\}$ and $e_{k_\Delta} \le 2$, yielding
   $$e(B, t) = E_{\max} \le 2\Delta + 2 \le M + 2.$$

## Description

Theorem 3.2 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Combines the Even-Top-Multiplicity Law (`S2500`), the 3-Cell Depth-Step Dichotomy (`S2502`), and the injectivity of $\mu_4 \hookrightarrow (R/\varpi^3 R)^\times$ to show that on any 1-2-3 cell hypergraph of a linearly independent basis $B$, no connected component of top-depth pieces can have a depth gap $\ge 3$ to all external pieces: if it did, all cells meeting the component would enforce exact mod-$\varpi^3$ cancellation, fusing the component into a non-trivial zero linear combination $\sum_{l \in C_r} \alpha_l s_l = 0$ on $\mathbb{F}_2^n$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §3.2 (Theorem 3.2).

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Overclaimed. Clauses 1, 2 Correct. Clause 3: hypothesis defined nowhere, no $E_{\max}\ge3$ premise ($\Delta\ge1$ impossible when $U_{\ge3}=\emptyset$), and clause 2 is invoked at sub-levels where it does not apply
- 2026-10-30 attacks/round35-repair/W2-B-report.md: clauses 1, 2 true, S3811, S3812; clause 3 undefined, unproved, no real use, no successor; S2502 dropped, the clause 2 proof is direct mod $\varpi^3$.
