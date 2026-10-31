---
id: S2202
aliases: [S2202]
kind: theorem
title: "Subforest Cut-Ideal Rank-Deficit Theorem for coordinate-free bridge forests"
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0921, S1060, S2127, S2200, S2201]
assumes: []
concludes: []
related: [S0920, S0925, S2128, S2129, S2203, S4253]
proofs: [attacks/round30-structure/27-referee23-poset-01-depth.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: S4272
tags: [bridge-forest, order-ideal, truncated-spine, rank-deficit, zero-one-target, round30]
lean:
statement_sha: 50a7d1ea584b947b
---

## Statement

Let $\mathfrak{F} = (\mathcal{F}, \{B_p\}, \{F_b\}, B)$ be a coordinate-free bridge forest in $\mathbb{F}_2^n$ (`S2200`) of dimension $M = \dim V = 2|V(\mathcal{F})|$, and let $t = \sum_{p \in V(\mathcal{F})} (x_p s^{\mathrm{br}}_p + y_p s_p) \in V \cap \{0,1\}^{2^n}$. Let $\mathcal{I} \subseteq V(\mathcal{F})$ be any **order ideal** (downward-closed subforest: $b \in \mathcal{I} \setminus \mathcal{R} \implies p(b) \in \mathcal{I}$), partitioned into an interior $\mathcal{I}^\circ \subseteq \{p \in \mathcal{I} : \mathrm{ch}_{\mathcal{F}}(p) \subseteq \mathcal{I}\}$ and cut boundary $\partial\mathcal{I} = \mathcal{I} \setminus \mathcal{I}^\circ$. Split $B = W_{\mathcal{I}} \sqcup W_{\mathcal{F} \setminus \mathcal{I}}$ and $t = t_{\mathcal{I}} + t_{\mathcal{F} \setminus \mathcal{I}}$.

Suppose every block $p \in \mathcal{I}^\circ$ is cell-constant for $t$ ($t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ for all $b \in \mathrm{ch}(p)$), and every boundary block $p \in \partial\mathcal{I}$ has $t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ for all $b \in \mathrm{ch}(p) \cap \mathcal{I}$. Then:

1. **(Exact decoupling on interior blocks and $N_p$):** The upper sum $t_{\mathcal{F} \setminus \mathcal{I}}$ vanishes identically on $\bigsqcup_{p \in \mathcal{I}^\circ} B_p$ and on $\bigsqcup_{p \in \partial\mathcal{I}} \big(N_p \sqcup \bigsqcup_{b \in \mathrm{ch}(p) \cap \mathcal{I}} F_b\big)$, where $t_{\mathcal{I}} = t$.
2. **(Cut-ideal stabilizer rank and rank-deficit bound):** Let $Z_p^{\mathrm{cut}} = \bigsqcup_{b \in \mathrm{ch}(p) \setminus \mathcal{I}} F_b$ and $R^{\mathrm{cut}}_p(t) = (t_{\mathcal{I}} - n_p)\mathbf{1}_{Z_p^{\mathrm{cut}}}$ for $p \in \partial\mathcal{I}$, with cost $c^{\mathrm{cut}}_p(t) = \chi(R^{\mathrm{cut}}_p(t)) \le 2$ (and $c^{\mathrm{cut}}_p(t) \le 1$ whenever $Z_p^{\mathrm{cut}}$ is a single flat or empty, and $\tau_p$ is constant on $Z_p^{\mathrm{cut}}$). Then
   $$\chi(t_{\mathcal{I}}) \le |\mathcal{I}| + \sum_{p \in \partial\mathcal{I}} c^{\mathrm{cut}}_p(t), \qquad \chi(t_{\mathcal{F} \setminus \mathcal{I}}) \le 2|V(\mathcal{F}) \setminus \mathcal{I}|,$$
   and consequently
   $$M - \chi(t) \ge |\mathcal{I}^\circ| + \sum_{p \in \partial\mathcal{I}} \big(1 - c^{\mathrm{cut}}_p(t)\big) \ge |\mathcal{I}^\circ| - \beta^{\mathrm{nf}}(\partial\mathcal{I}),$$
   where $\beta^{\mathrm{nf}}(\partial\mathcal{I}) := \#\{p \in \partial\mathcal{I} : c^{\mathrm{cut}}_p(t) = 2\} \le |\partial\mathcal{I}|$.
3. **(Single-child flatness on cut-boundary blocks):** For every $p \in \partial\mathcal{I}$ with $\mathrm{ch}(p) \cap \mathcal{I} = \emptyset$ on which $\{\tau_p \ne \tau_{p,0}\} = Z_p = \bigsqcup_{b \in \mathrm{ch}(p)} F_b$, if $|\mathrm{ch}(p)| \le 1$ and $\tau_p|_{Z_p}$ is constant, then $Z_p$ is empty or a single affine flat $F_b$, so $c^{\mathrm{cut}}_p(t) \le 1$ and $p$ is not counted in $\beta^{\mathrm{nf}}(\partial\mathcal{I})$.

## Description

Theorem 2.4 of `attacks/round30-structure/27-referee23-poset-01-depth.md`. Generalizes the Truncated-Spine Edge Theorem (`S2127`) from level cuts $W_{\le k_0}$ in `S0920` sign chains to arbitrary downward-closed subforests (order ideals) $\mathcal{I} \subseteq V(\mathcal{F})$ in a coordinate-free bridge forest (`S2200`). Keeping the basis states in $W_{\mathcal{F} \setminus \mathcal{I}}$ untouched avoids any over-spend outside $\mathcal{I}$, while universal edge-gluing inside $\mathcal{I}$ saves $1$ dimension per interior block $p \in \mathcal{I}^\circ$.

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md` §2.3 (Theorem 2.4).

Refuted in round 36: the counterexample is in `attacks/round36-referee/Y11-report.md`, under this card.

## History

- 2026-10-14 created in round 30 by route 27.
- 2026-10-31 $c^{\mathrm{cut}}_p\le2$ and the last inequality fail: $M=32$, $R^{\mathrm{cut}}_p=W_5\otimes|0\rangle$ (attacks/round36-referee/Y11-note.md, N1); successor S4272; attacks/round36-referee/Y11-report.md.
- 2026-10-31 Route 27 Theorem 2.4 regroups by hand and uses S0921 Lemma 2.1; S2126 is not invoked. attacks/round36-referee/Y9-report.md.
