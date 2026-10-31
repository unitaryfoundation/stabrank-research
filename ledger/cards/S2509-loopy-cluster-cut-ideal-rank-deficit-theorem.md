---
id: S2509
aliases: [S2509]
kind: theorem
title: "Loopy Cluster Cut-Ideal Rank-Deficit and Cycle-Cutting Theorem"
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S0921, S2126, S2200, S2201, S2202, S2204, S2508, S3809, S4190]
assumes: []
concludes: []
related: [S0925, S2203, S2205, S2507, S2510]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: []
superseded_by: S4273
tags: [loopy-hypergraph, cut-ideal, rank-deficit, cycle-cutting, mode-fusion, zero-one-target, round31]
statement_sha: b87f6262d460bd3e
---

## Statement

Let $\mathfrak{H} = (\mathcal{G}, \{B_p\}, \{F_b\}, \{C_p\})$ be a loopy cluster bridge hypergraph in $\mathbb{F}_2^n$ (`S2508`) of dimension $M = \sum_{p \in V(\mathcal{G})} r_p$ ($r_p = |C_p| \ge 2$), and let $t = \sum_{p \in V(\mathcal{G})} \sum_{j=1}^{r_p} c_{p, j} s_{p, j} \in V \cap \{0,1\}^{2^n}$.

1. **(Cycle Holonomy Firewall on Loopy Clusters):** For any block $p \in V(\mathcal{G})$, if the 2-way cell graph $\mathcal{G}_2(N_p)$ on $N_p$ contains a rank-2 cell or a rank-1 cycle $\gamma$ with non-trivial holonomy $\mathrm{Hol}(\gamma) \ne 1$, then by `S2122` and `S2204`(2) every piece in $C_p$ is pinned at depth $-v_\varpi(c_{p, j}) \le 2$. Every block $p$ propagating a 2-adic halving step (`S2502`, `S2505`) has $\mathrm{Hol}(\gamma) = +1$ on all cycles of $\mathcal{G}_2(N_p)$, $t|_{N_p} \equiv n_p \in \{0,1\}$ constant on $N_p$, and $t|_{F_b} \equiv g_b \in \{0,1\}$ constant on $F_b$.
2. **(Cut-Ideal Rank-Deficit Bound Saving $r_p - 1$ per Interior Cluster):** Let $\mathcal{I} \subseteq V(\mathcal{G})$ be any downward-closed sub-pseudoforest ($b \in \mathcal{I} \setminus \mathcal{R} \implies p(b) \in \mathcal{I}$), partitioned into an interior $\mathcal{I}^\circ \subseteq \{p \in \mathcal{I} : \mathrm{ch}_{\mathcal{G}}(p) \subseteq \mathcal{I}\}$ and cut boundary $\partial\mathcal{I} := \mathcal{I} \setminus \mathcal{I}^\circ$. Split $B = W_{\mathcal{I}} \sqcup W_{\mathcal{G} \setminus \mathcal{I}}$ ($W_{\mathcal{I}} = \bigsqcup_{p \in \mathcal{I}} C_p$) and $t = t_{\mathcal{I}} + t_{\mathcal{G} \setminus \mathcal{I}}$. If every $p \in \mathcal{I}^\circ$ is cell-constant for $t$ and every $p \in \partial\mathcal{I}$ has $t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ for $b \in \mathrm{ch}(p) \cap \mathcal{I}$, then
   $$\chi(t_{\mathcal{I}}) \le |\mathcal{I}| + \sum_{p \in \partial\mathcal{I}} c^{\mathrm{cut}}_p(t), \qquad \chi(t_{\mathcal{G} \setminus \mathcal{I}}) \le \sum_{q \in V(\mathcal{G}) \setminus \mathcal{I}} r_q,$$
   where $c^{\mathrm{cut}}_p(t) := \chi\big((t_{\mathcal{I}} - n_p)\mathbf{1}_{Z_p^{\mathrm{cut}}}\big) \le 2$. Consequently:
   $$M - \chi(t) \ \ge \ \sum_{p \in \mathcal{I}^\circ} (r_p - 1) + \sum_{p \in \partial\mathcal{I}} \big(r_p - 1 - c^{\mathrm{cut}}_p(t)\big) \ \ge \ \sum_{p \in \mathcal{I}^\circ} (r_p - 1) - \beta^{\mathrm{nf}}(\partial\mathcal{I}),$$
   where $\beta^{\mathrm{nf}}(\partial\mathcal{I}) := \#\{p \in \partial\mathcal{I} : r_p = 2 \text{ and } c^{\mathrm{cut}}_p(t) = 2\} \le |\partial\mathcal{I}|$.

## Description

Theorem 4.2 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Generalizes the Subforest Cut-Ideal Rank-Deficit Theorem (`S2202`) from 2-piece bridge-forest blocks to arbitrary $r_p$-piece loopy 2-cell clusters (`S2508`): trivial cycle holonomy (`S2204`) fuses all $r_p$ pieces of an interior block $p \in \mathcal{I}^\circ$ into a single edge state $E_p(n)$ of rank $\le 1$, saving $r_p - 1 \ge 1$ full stabilizer rank dimensions per interior cluster (and ensuring that loopy boundary clusters with $r_p \ge 3$ never over-spend).

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §4.2 (Theorem 4.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N69.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: clause 1 needs disjunct (b), $e_k\ge1$, gap $\ge2$; S2503 to S3815.
- 2026-10-30 Clause 1 needs depth at most 2 on rank-2 cells (S4190) and S3809(b); S3815 is not invoked. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N69.md`): Wrong. Two explicit counterexamples: $t$ non-constant on $N_p$ of a depth-4 halving block ($M=5$, $n=4$); $c^{\mathrm{cut}}_p=3>2$ for a partial cut ($M=32$, $n=6$), which also breaks the last inequality. |
- 2026-10-31 Constancy on $N_p$ fails at $r_p=3$, and $c^{\mathrm{cut}}_p\le2$ fails at $M=32$ (attacks/round36-referee/referee-N69.md, notes A, B); successor S4273; attacks/round36-referee/Y11-report.md.
