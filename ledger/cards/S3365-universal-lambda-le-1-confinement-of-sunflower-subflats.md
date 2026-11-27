---
id: S3365
aliases: [S3365]
kind: theorem
title: "Universal Lambda_le_1 confinement of all sunflower subflats and codimension-at-most-2 outside-layer monomial restriction"
status: refereed
priority: archived
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S2824, S3360, S3703]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-31]
referees: [attacks/round36-referee/referee-N66.md]
tags: [Dicke, sunflower-subflat, maximal-monomial, outside-layer-restriction, codimension-2, round32]
statement_sha: 0798d3d218fbe98a
---

## Statement

Let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq \Lambda_k(\mathbb{F}_2^n)$ ($p \ge 2$) be any $p$-sunflower spanning $F_p = \mathrm{aff}_{\mathbb{F}_2}(\mathcal{X}) = \iota(\mathrm{Odd}(\mathbb{F}_2^p))$, and let $F' \subseteq F_p$ be **any** non-empty affine subflat of $F_p$ of dimension $d' := \dim F' \ge 0$ (for example, $F' = F_p \cap A_T$ for any subset $T \subseteq H$). Set $I_{F'} := \{i \in [p] : x_i \in F'\}$, $s' := |I_{F'}| = |F' \cap \Lambda_k(\mathbb{F}_2^n)| \in \{0, 1, \dots, \min(p, d' + 1)\}$, and $\delta(s') := \min(s', 2) \in \{0, 1, 2\}$.
1. **(Universal $\Lambda_{\le 1}(\mathbb{F}_2^{d'})$ Coordinate Parametrization on Every Subflat $F' \subseteq F_p$):** Because $F' \subseteq F_p$ and $F_p \cap \Lambda_k(\mathbb{F}_2^n) = \mathcal{X}$, the set $F' \cap \Lambda_k(\mathbb{F}_2^n) = \{x_i : i \in I_{F'}\}$ is affinely independent over $\mathbb{F}_2$, and there exists an $\mathbb{F}_2$-affine isomorphism $\phi_{F'} : \mathbb{F}_2^{d'} \xrightarrow{\sim} F'$ such that
   $$\phi_{F'}^{-1}\big(F' \cap \Lambda_k(\mathbb{F}_2^n)\big) = \begin{cases} \emptyset & \text{if } s' = 0 \ \big(\delta(s') = 0\big), \\ \{0\} = \Lambda_0(\mathbb{F}_2^{d'}) & \text{if } s' = 1 \ \big(\delta(s') = 1\big), \\ \{0, e_1, \dots, e_{s'-1}\} \subseteq \Lambda_{\le 1}(\mathbb{F}_2^{d'}) & \text{if } s' \ge 2 \ \big(\delta(s') = 2\big). \end{cases}$$
2. **(Codimension-$\delta(s')$ Outside-Layer Maximal-Monomial Restriction on $F'$):** For any non-zero Boolean function $P : F' \to \mathbb{F}_2$ of algebraic degree $r := \deg_{\mathbb{F}_2}(P) \ge 0$ with $d' \ge r + \delta(s')$ and maximal-degree monomial $\prod_{j \in S_*} z_j$ of $P \circ \phi_{F'}$ ($S_* \subseteq [d']$, $|S_*| = r$), for every subset $A_{\mathrm{pin}} \subseteq [d'] \setminus S_*$ of size $|A_{\mathrm{pin}}| = \delta(s') \in \{0, 1, 2\}$, the $(d' - \delta(s'))$-dimensional affine subflat
   $$F'' := \phi_{F'}\!\Big(\big\{z \in \mathbb{F}_2^{d'} : z_a = 1 \ \forall a \in A_{\mathrm{pin}}\big\}\Big) \subseteq F'$$
   satisfies $F'' \cap \Lambda_k(\mathbb{F}_2^n) = \emptyset$, $P|_{F''}$ is non-zero of exact algebraic degree $r$ on $F'' \cong \mathbb{F}_2^{d' - \delta(s')}$, and $|\{y \in F'' : P(y) = 1\}| \ge 2^{d' - \delta(s') - r} \ge 2^{d' - 2 - r}$.

## Description

Generalizes `S3122(2)` from the top sunflower flat $F_p$ to *every* affine subflat $F' \subseteq F_p$ (including arbitrary multi-cell intersections $F' = F_p \cap A_T$ containing $s' \in [0, p]$ petals). Because $F' \cap \Lambda_k$ is a subset of $\mathcal{X}$, its elements are affinely independent in $F'$ and embed into $\Lambda_{\le 1}(\mathbb{F}_2^{\dim F'})$, so pinning at most $\delta(s') = \min(s', 2) \in \{0, 1, 2\}$ coordinates outside a maximal monomial of $P|_{F'}$ places $100\%$ of $F''$ outside $\Lambda_k$ while preserving $\deg(P|_{F''}) = \deg(P|_{F'})$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 3 (Theorem 3.1) and verified across 600 random subflats in `scripts/r32_06_sunflower_ov4_w_pullback_check.py`.

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06): verdict Minor: RM minimum-weight step cited as S0425; should be S2620(3) Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-07-report.md: the step cites Theorem 2.1(1), affine independence of petals, so re-pointed to S3703; stays `proved`.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: S3122 is cited as motivation only; the steps use S3360(1), S3703.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N66.md`): Minor. Parametrization and pinning are right. The Reed-Muller bound is cited to S0425, an $a_{\max}$ theorem that does not contain it; the bound is textbook and quoted in S2824(2). |
- 2026-10-31 Per attacks/round36-referee/referee-N66.md, S0425 is miscited for the Reed-Muller bound, and S2822, S2841 are never invoked; S2824 stays as the quotation of that bound.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
