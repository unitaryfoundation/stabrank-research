---
id: S2126
aliases: [S2126]
kind: theorem
title: "Universal Bridge-Forest Gluing and Forced Cell-Constancy Dichotomy"
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0921, S1060, S2124, S4190]
assumes: []
concludes: []
related: [S0920, S0925, S1221, S2127, S2129, S0663, S2200, S2201, S2202, S2203, S4253]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by: S4253
tags: [bridge-forest, forced-cell-constancy, edge-gluing, rank-deficit, zero-one-target]
statement_sha: 1700572cfcc68442
---

## Statement

Let $B = (s_1, \dots, s_M)$ be a linearly independent tuple of stabilizer states on $\mathbb{F}_2^n$, and let $\mathcal{F} = (\mathcal{B}, E)$ be a forest of affine flats $\{F_b\}_{b \in \mathcal{B}}$ in $\mathbb{F}_2^n$ such that:
- **(F1) Block partition & owned pair:** For each $b \in \mathcal{B}$, $F_b = N_b \sqcup Z_b$ is the partition into two parallel half-flats of codimension $1$ in $F_b$. When $b$ is a non-root block with parent $p = \mathrm{par}(b)$, $B$ owns the bridge state $B_{F_b} = \tau_p \mathbf{1}_{N_p \sqcup F_b}$ (where $\tau_p : N_p \sqcup F_b \to \mu_4$ is an arbitrary Clifford phase making $B_{F_b}$ a stabilizer state) and a native state $u'_b = \tau'_b \mathbf{1}_{F_b}$; when $b$ is a root, $B$ owns two native states $u^0_b, u'_b$ supported on $F_b$.
- **(F2) Child-zone inclusion & cell isolation:** For every parent $p \in \mathcal{B}$, the child flats $\{F_b : b \in \mathrm{ch}(p)\}$ are pairwise disjoint subsets of $Z_p$, and no other piece of $B$ outside the subtree of $p$ intersects $N_p$ or $\bigsqcup_{b \in \mathrm{ch}(p)} F_b$.
- **(F3) Local $2$-piece isolation on $N_b$:** On each $N_b$, the only pieces of $B$ non-zero on $N_b$ are the two owned pieces of $b$ and (if $b$ has children) the child bridges $\{B_{F_c} : c \in \mathrm{ch}(b)\}$, so on $N_b$ all child bridges restrict to multiples of $\tau_b|_{N_b}$ and the active pieces on $N_b$ are spanned by $\{\tau_b|_{N_b},\ \tau'_b|_{N_b}\}$.

Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$. For each block $b \in \mathcal{B}$, let $S_b$ be the sum of the two owned piece terms of $b$ and the child-bridge terms $\sum_{c \in \mathrm{ch}(b)} x_{F_c} B_{F_c}$ on $F_b$, so that $t|_{N_b} = S_b|_{N_b}$ and on every child $c \in \mathrm{ch}(b)$, $t|_{F_c} = x_{F_c} \tau_b|_{F_c} + S_c$.

1. **(Forced Cell-Constancy vs. Depth-Pinning Dichotomy on every edge $(p, b) \in E$):**
   - **(Case A: Non-constant bridge phase pins depth at $\le 2$):** If $\tau_p|_{N_p}$ and $\tau'_p|_{N_p}$ are linearly independent ($\rho_{N_p} = 2$), then the Pinned-Piece Theorem (`S2124`) and 2-way Cell Classification (`S2122`) force $-v_\varpi(x_{F_p} + \sum_{c \in \mathrm{ch}(p)} x_{F_c}) \le 2$ and $-v_\varpi(y_p) \le 2$; if $\tau_p|_{N_p}$ is non-constant even when $\rho_{N_p} = 1$, then $t|_{N_p} \equiv 0$ (`S2122`(1a)), so $S_p|_{N_p} \equiv 0$. Similarly, on $F_b$, if $\tau_p|_{F_b}$ is linearly independent of $\mathrm{span}_K\{\tau_b|_{F_b}, \tau'_b|_{F_b}\}$, then $-v_\varpi(x_{F_b}) \le s(\rho_{F_b}) \le s(3) = 3$.
   - **(Case B: Propagating bridge forces cell-constancy and $0/1$ gluing):** Whenever a bridge $(p, b) \in E$ carries $-v_\varpi(x_{F_b}) > 2$ and propagates depth from $b$ to $p$ via $\tau_p|_{F_b} = \gamma_{p,b} \tau_b|_{F_b}$ ($\gamma_{p,b} \in \mu_4$) with $\rho_{N_p} = 1$ ($\tau'_p|_{N_p} = \omega_p \tau_p|_{N_p}$, $\omega_p \in \mu_4 \setminus \{1\}$) and non-zero aggregate coefficients, `S2122`(1b) forces $\tau_p|_{N_p}$ to be constant on $N_p$ whenever $t|_{N_p} \not\equiv 0$ (hence $t|_{N_p} \equiv n_p \in \{0,1\}$ is automatically constant on $N_p$). Because $\tau_p$ is a stabilizer phase on $N_p \sqcup F_b$ that is constant on the half-flat $N_p$, $\tau_p|_{F_b} \equiv \eta_{p,b} \tau_p|_{N_p}$ ($\eta_{p,b} \in \{\pm 1, \pm i\}$) is also constant on $F_b$.
2. **(Automatic $0/1$ Edge Gluing):** For every edge $(p, b) \in E$ where $\tau_p|_{N_p} \equiv \alpha_p \in \mu_4$ and $\tau_p|_{F_b} \equiv \beta_{p,b} \in \mu_4$ are constant and $t|_{N_p} \equiv n_p \in \{0,1\}$ is constant on $N_p$, the sum of the two edge contributions on $N_p \sqcup F_b$ satisfies
   $$n_p \mathbf{1}_{N_p} + (t|_{F_b} - x_{F_b} \beta_{p,b})\mathbf{1}_{F_b} + x_{F_b} B_{F_b} = n_p \mathbf{1}_{N_p \sqcup F_b} + (t|_{F_b} - n_p)\mathbf{1}_{F_b},$$
   where $\mathbf{1}_{N_p \sqcup F_b} = \alpha_p^{-1} B_{F_b} + (1 - \alpha_p^{-1}\beta_{p,b})\mathbf{1}_{F_b}$ has $\chi(\mathbf{1}_{N_p \sqcup F_b}) = 1$. In particular, for any collection of blocks $\mathcal{B}_0 \subseteq \mathcal{B}$ on which $t|_{N_p} \equiv n_p \in \{0,1\}$ is constant for all $p \in \mathcal{B}_0$ and $\tau_p$ is constant on each half of $N_p \sqcup F_b$:
   $$\chi\!\left(\sum_{p \in \mathcal{B}_0} \big(n_p \mathbf{1}_{N_p} + z_p \mathbf{1}_{Z_p}\big) + \sum_{(p, b) \in E(\mathcal{B}_0)} (t|_{F_b} - z_p)\mathbf{1}_{F_b}\right) \le \sum_{p \in \mathcal{B}_0} \big(1 + \chi(z_p \mathbf{1}_{Z_p})\big) + \sum_{b \in \mathcal{B}_0 \setminus \mathrm{Roots}} \big(\chi(t|_{F_b} - z_{\mathrm{par}(b)}) - 1\big).$$

## Notes

Theorem 2.3 of `attacks/round30-structure/23-cell-01-rank.md`. Generalizes `S0921` and `S1060` to arbitrary bridge forests in $\mathbb{F}_2^n$ without assuming level coordinates or constant phases: cell decoupling proves that phase non-constancy pins depth at $\le 2$, while depth propagation forces cell-constancy and triggers the $0/1$ edge-gluing collapse.

**Referee Note (`27-referee23-poset-01-depth.md`):** Unified in `S2200`–`S2203` for arbitrary coordinate-free bridge forests with pairwise disjoint block flats $\{B_p\}_{p \in V(\mathcal{F})}$ and disjoint child footprints $F_b \subseteq B_p$.

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N64.md`, under this card.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.6): forced cell-constancy dichotomy and universal 0/1 edge-gluing identity verified and generalized to coordinate-free bridge forests in S2200-S2203. Status set to refereed.
- 2026-10-30 Invokes only (1a), (1b) and depth at most 2 on rank-2 cells, all kept in S4190. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N64.md`): Wrong. Sealed (F1)-(F3) is not route Definition 2.3a. A legal 4-piece forest has $\rho_{N_r}=2$ and $-v(y_r)=4$; the edge identity is off by $x_{F_b}\alpha_p\mathbf 1_{N_p}$. |
- 2026-10-31 Referee N64: the sealed setting (F1)-(F3) is not route Definition 2.3a; a 4-piece forest breaks Case A and clause 2. Successor S4253 is route Theorem 2.3 on S2200. attacks/round36-referee/Y9-report.md.
