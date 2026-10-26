---
id: S2200
aliases: [S2200]
kind: definition
title: "Coordinate-free bridge forests in F_2^n with arbitrary Clifford phases"
status: stated
priority: normal
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0562, S0920]
assumes: []
concludes: []
related: [S1060, S2126, S2201, S2202, S2203, S2205]
proofs: []
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [definition, bridge-forest, coordinate-free, clifford-phase, cell-poset, round30]
lean:
statement_sha: eeb4194790416648
---

## Statement

A **coordinate-free bridge forest** $\mathfrak{F} = (\mathcal{F}, \{B_p\}_{p \in V(\mathcal{F})}, \{F_b\}_{b \in V(\mathcal{F}) \setminus \mathcal{R}}, B)$ in $\mathbb{F}_2^n$ consists of:

1. **(Forest topology):** A finite rooted forest $\mathcal{F} = (V(\mathcal{F}), E(\mathcal{F}))$ with root set $\mathcal{R} \subseteq V(\mathcal{F})$ ($\beta_0 = |\mathcal{R}|$) and directed edges $(p(b), b) \in E(\mathcal{F})$ from parent $p(b)$ to child $b \in V(\mathcal{F}) \setminus \mathcal{R}$ ($E = |V(\mathcal{F}) \setminus \mathcal{R}|$), with child set $\mathrm{ch}(p) = \{b \in V(\mathcal{F}) \setminus \mathcal{R} : p(b) = p\}$.
2. **(Disjoint block flats and child footprints):** A family of pairwise disjoint nonempty affine flats $\{B_p\}_{p \in V(\mathcal{F})}$ in $\mathbb{F}_2^n$ (the *blocks*), and for each non-root block $b \notin \mathcal{R}$ with parent $p = p(b)$, a nonempty subflat $F_b \subseteq B_p$ (the *parent footprint* of $b$) such that:
   - for each $p \in V(\mathcal{F})$, the sibling footprints $\{F_b : b \in \mathrm{ch}(p)\}$ inside $B_p$ are pairwise disjoint, defining the **child zone** $Z_p := \bigsqcup_{b \in \mathrm{ch}(p)} F_b \subseteq B_p$ and the **non-child cell** $N_p := B_p \setminus Z_p$;
   - each child block $B_b = F_b + c_b$ is a parallel translate of $F_b$, so that $S_b := F_b \sqcup B_b$ is an affine flat split into two complementary hyperplane cosets $F_b$ and $B_b$.
3. **(2-state block basis with arbitrary Clifford phases):** A linearly independent stabilizer basis $B$ of $V = \mathrm{span}_K(B)$ of size $M = 2|V(\mathcal{F})| = 2\beta_0 + 2E$, assigning to each root $r \in \mathcal{R}$ the pair $(s^{\mathrm{br}}_r, s_r) = (\gamma_r \mathbf{1}_{B_r}, \tau_r \mathbf{1}_{B_r})$ and to each non-root block $b \notin \mathcal{R}$ the **bridge state** $s^{\mathrm{br}}_b = \alpha_b \mathbf{1}_{F_b} + \gamma_b \mathbf{1}_{B_b}$ (supported on $S_b$) and the **native block state** $s_b = \tau_b \mathbf{1}_{B_b}$ (supported on $B_b$), where $\alpha_b, \gamma_p \in \mu_4$ and $\tau_p : B_p \to \mu_4$ is an arbitrary Clifford phase on $B_p$.

## Description

Definition 2.1 of `attacks/round30-structure/27-referee23-poset-01-depth.md` (formalizing Definition 2.3a of `23-cell-01-rank.md` and reconciling it with `S2126`). Abstracts same-mode sign chains (`S0920`) by dropping the global level coordinate $\mathbb{F}_2^m \times \{k\}$, allowing arbitrary Clifford phases $\tau_p : B_p \to \mu_4$ instead of real quadratics $(-1)^{q_p}$, and not assuming *a priori* that the child footprints $F_b$ lie inside a constant-phase locus of $\tau_p$. In this basis, the realised atomic cells are the 2-way cells $N_p = C_{\{s^{\mathrm{br}}_p, s_p\}}$ (when $N_p \ne \emptyset$) and the 3-way footprint cells $F_b = C_{\{s^{\mathrm{br}}_p, s_p, s^{\mathrm{br}}_b\}}$.

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md` §2.1 (Definition 2.1, Remark 2.2).
- `attacks/round30-structure/23-cell-01-rank.md` §2.3 (Definition 2.3a).

## History

- 2026-10-14 created in round 30 by route 27.
