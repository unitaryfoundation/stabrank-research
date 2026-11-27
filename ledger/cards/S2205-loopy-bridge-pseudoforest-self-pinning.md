---
id: S2205
aliases: [S2205]
kind: theorem
title: "Loopy Bridge-Pseudoforest Self-Pinning and Rootless Gluing Theorem"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0921, S2200, S2201]
assumes: []
concludes: []
related: [S0925, S2202, S2203, S2204, S2206]
proofs: [attacks/round30-structure/27-referee23-poset-01-depth.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [bridge-pseudoforest, cycle-holonomy, self-pinning, unit-multiplier, rootless-gluing, zero-one-target, round30]
lean:
statement_sha: c9138e56370b3b04
---

## Statement

Let $\mathfrak{G} = (\mathcal{G}, \{B_p\}_{p \in V(\mathcal{G})}, \{F_b\}_{b \notin \mathcal{R}}, B)$ be a **bridge pseudoforest** in $\mathbb{F}_2^n$ (defined as in `S2200`, except that the directed graph $\mathcal{G}$ may contain directed cycles $\mathcal{C} = (p_1 \to p_2 \to \dots \to p_r \to p_1)$, $r \ge 1$, with every vertex in $\mathcal{G}$ having in-degree $\le 1$). Let $t = \sum_{p \in V(\mathcal{G})} (x_p s^{\mathrm{br}}_p + y_p s_p) \in V \cap \{0,1\}^{2^n}$. Then on any directed cycle $\mathcal{C} = (p_1 \to p_2 \to \dots \to p_r \to p_1)$ ($r \ge 1$, indices mod $r$):

1. **(Unit cycle multiplier and self-pinning at depth $\le 2$):** If every cycle edge $(p_j, p_{j+1})$ is propagating (`S2201`: $N_{p_j} \ne \emptyset$, $\tau_{p_j}|_{N_{p_j}} \equiv \tau_{p_j,0} \in \mu_4$, and $\tau_{p_j}|_{F_{p_{j+1}}} \equiv -\tau_{p_j,0}$), then eliminating $x_{p_2}, \dots, x_{p_r}$ from the halving relations $2\gamma_{p_j} x_{p_j} + \alpha_{p_{j+1}} x_{p_{j+1}} = n_{p_j} + g_{p_{j+1}} \in \{0,1,2\}$ around $\mathcal{C}$ yields
   $$\big(2^r + (-1)^{r-1} \Omega_{\mathrm{cyc}}\big) x_{p_1} = \sum_{j=1}^r (-1)^{j-1} 2^{r-j} \Big(\prod_{m=1}^{j-1} \gamma_{p_m}^{-1} \alpha_{p_{m+1}}\Big) \gamma_{p_j}^{-1} (n_{p_j} + g_{p_{j+1}}) \in R,$$
   where $\Omega_{\mathrm{cyc}} := \prod_{j=1}^r (\gamma_{p_j}^{-1} \alpha_{p_{j+1}}) \in \mu_4$. Because $v_\varpi(2^r) = 2r \ge 2$ and $v_\varpi(\Omega_{\mathrm{cyc}}) = 0$, the cycle multiplier $D_{\mathrm{cyc}} := 2^r + (-1)^{r-1}\Omega_{\mathrm{cyc}} \in R^\times$ is a **$\varpi$-adic unit** ($v_\varpi(D_{\mathrm{cyc}}) = 0$). Consequently,
   $$x_{p_j} \in R \quad (-v_\varpi(x_{p_j}) \le 0) \qquad \text{and} \qquad -v_\varpi(y_{p_j}) \le 2 \qquad \forall j \in \{1, \dots, r\}.$$
2. **(Rootless edge-gluing on unicyclic components):** On any unicyclic component $\mathcal{U}$ of $\mathcal{G}$ where every block $p \in V(\mathcal{U})$ is cell-constant ($t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$), every block $b \in V(\mathcal{U})$ has in-degree $1$ ($\mathcal{R} \cap V(\mathcal{U}) = \emptyset$), and
   $$t|_{\bigsqcup_{p \in V(\mathcal{U})} B_p} = \sum_{b \in V(\mathcal{U})} \Big((g_b - n_{p(b)})\mathbf{1}_{F_b} + n_b \mathbf{1}_{B_b}\Big)$$
   decomposes into at most $|V(\mathcal{U})|$ stabilizer states against the $2|V(\mathcal{U})|$ basis pieces of $\mathcal{U}$, saving $|V(\mathcal{U})|$ dimensions.

## Description

Theorem 3.2 of `attacks/round30-structure/27-referee23-poset-01-depth.md`. Shows that closing a chain of bridges into a directed cycle $p_1 \to \dots \to p_r \to p_1$ cannot generate unbounded 2-adic depth: unlike a tree (which terminates at leaves and halves backwards toward the root), a cycle of propagating bridges yields a fixed-point multiplier $2^r + (-1)^{r-1}\Omega_{\mathrm{cyc}}$, which is a $\varpi$-adic unit in $R^\times$ and pins all cycle bridge coefficients to $x_{p_j} \in R$ (depth $0$) and local coefficients to $2y_{p_j} \in R$ (depth $\le 2$).

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md` §3.2 (Theorem 3.2).

## History

- 2026-10-14 created in round 30 by route 27.
- 2026-10-30 Not invoked; route 27 Theorem 3.2 uses S2201(2) and S0921. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Not invoked: the sealed text uses S2201(2) and S0921; the route's S2126 clause is not sealed. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
