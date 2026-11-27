---
id: S2203
aliases: [S2203]
kind: theorem
title: "Coordinate-Free Bridge-Forest Logarithmic Depth Theorem (S0925 for general bridge forests)"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0921, S1060, S2127, S2129, S2200, S2201, S4272, S4253]
assumes: []
concludes: []
related: [S0627, S0920, S0925, S1063, S1222]
proofs: [attacks/round30-structure/27-referee23-poset-01-depth.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [S0925, bridge-forest, coordinate-free, logarithmic-depth-bound, rank-attainment, zero-one-target, round30]
lean:
statement_sha: 3688e3910e575f2d
---

## Statement

Let $\mathfrak{F} = (\mathcal{F}, \{B_p\}, \{F_b\}, B)$ be any coordinate-free bridge forest in $\mathbb{F}_2^n$ (`S2200`) of dimension $M = \dim V = 2|V(\mathcal{F})|$ with arbitrary Clifford phases $\tau_p : B_p \to \mu_4$, such that on every internal block $p$ that propagates depth $> 2$, the non-$N_p$-phase locus of $\tau_p$ on $B_p$ is covered by its child footprints ($Z_p = \bigsqcup_{b \in \mathrm{ch}(p)} F_b$). Let $t \in V \cap \{0,1\}^{2^n}$ be a rank-attaining $0/1$ vector ($\chi(t) = M$). Then:

1. **(Exponential block growth across tree-depth cuts):** For every propagating subtree $\mathcal{T} \subseteq \mathcal{F}$ of height $L_{\mathcal{T}} \ge 1$ with layer sizes $\beta_k(\mathcal{T}) = \#\{p \in V(\mathcal{T}) : \mathrm{depth}_{\mathcal{T}}(p) = k\}$ ($0 \le k \le L_{\mathcal{T}}$), applying the Subforest Cut-Ideal Rank-Deficit Theorem (`S2202`) to the downward-closed level ideals of $\mathcal{T}$ forces
   $$\beta_k(\mathcal{T}) \ge \beta^{\mathrm{nf}}_k(\mathcal{T}) \ge \sum_{j=0}^{k-1} \beta_j(\mathcal{T}) \qquad \forall k \in \{1, \dots, L_{\mathcal{T}}\},$$
   hence by induction $\sum_{j=0}^k \beta_j(\mathcal{T}) \ge 2^k \beta_0(\mathcal{T}) \ge 2^k$ and $|V(\mathcal{T})| \ge 2^{L_{\mathcal{T}}}$.
2. **(Unconditional logarithmic depth law):** Consequently, $M = 2|V(\mathcal{F})| \ge 2|V(\mathcal{T})| \ge 2^{L_{\max}(t) + 1}$, where $L_{\max}(t) = \max_r \mathrm{height}(\mathcal{T}_r)$ is the maximum height of a propagating subtree of $\mathfrak{F}$ (`S2201`), and therefore
   $$e^{\min}(V, t) \le e(B, t) \le 2 L_{\max}(t) + 2 \le 2 \log_2 M.$$
   (If a propagating subtree $\mathcal{T}$ is rooted at a depth-$\le 2$-pinned internal block rather than a forest root, its local height satisfies $|V(\mathcal{T})| \ge 2^{L_{\mathcal{T}}}$ and $e^{\min}(V, t) \le e(B, t) \le 2\log_2 M + 2$.)

## Description

Theorem 2.5 of `attacks/round30-structure/27-referee23-poset-01-depth.md`. Combines the Forced Cell-Constancy Dichotomy (`S2126`), the Pinned-Block Forest Decomposition Theorem (`S2201`), and the Subforest Cut-Ideal Rank-Deficit Theorem (`S2202`) to establish Conjecture `S0925` ($e^{\min}(V, t) \le 2\log_2 M + O(1)$, with exact constant $C = 2$) for all coordinate-free bridge forests in $\mathbb{F}_2^n$ with arbitrary Clifford phases, removing the global level coordinate and real-phase assumptions of `S0920` and `S2129`.

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md` §2.4 (Theorem 2.5).

## History

- 2026-10-14 created in round 30 by route 27.
- 2026-10-30 Not invoked in route 27 Theorem 2.5; pinning comes through S2126, S2201. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Level cuts have $\mathrm{ch}(p)\cap\mathcal I=\emptyset$, so S4272 suffices; terminal blocks are unchecked, a gap with no counterexample (attacks/round36-referee/Y11-note.md, N3). attacks/round36-referee/Y11-report.md.
- 2026-10-31 Pinning on non-constant N_p is S4253 item 1; S2124 is not invoked directly. attacks/round36-referee/Y9-report.md.
- 2026-10-31 Open gap: the proof never checks $t$ constant on $N_p$ at terminal blocks. See `attacks/round36-referee/referee-N69.md` and `attacks/round36-referee/Y11-note.md` note N3, whose candidate with $M=4$ is undecided. Status unchanged.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
