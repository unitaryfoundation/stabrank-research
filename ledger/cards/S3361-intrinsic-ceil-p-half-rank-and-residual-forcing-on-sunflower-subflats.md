---
id: S3361
aliases: [S3361]
kind: theorem
title: "Intrinsic ceil(p/2) stabilizer-rank lower bound and residual piece forcing on sunflower subflats"
status: refereed
priority: archived
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S0030, S0031, S3360]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001, S0004]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-12]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md]
tags: [Dicke, sunflower, W-state-rank, residual-rank, phantom-cluster, round32]
statement_sha: 964834eb379fc382
---

## Statement

In the setting of `S3360`, let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq \Lambda_k(\mathbb{F}_2^n)$ ($p \ge 2$) be any $p$-sunflower in $\Lambda_k(\mathbb{F}_2^n)$ spanning $F_p = \mathrm{aff}_{\mathbb{F}_2}(x_1, \dots, x_p) = \iota(\mathrm{Odd}(\mathbb{F}_2^p))$ and $\widetilde{F}_p = \tilde{\iota}(\mathbb{F}_2^p)$.
1. **(Unconditional $\lceil p/2 \rceil$ Local Stabilizer Rank on $\widetilde{F}_p$ and $F_p$):** By `S0030` ($\chi(W_p) = \chi(g_{p-1}) = \lceil p/2 \rceil$), both the full-cube restricted stabilizer states $\{s_l \circ \tilde{\iota} : l \in [M],\, \widetilde{F}_p \cap A_l \ne \emptyset\}$ on $\mathbb{F}_2^p$ and the odd-hyperplane restricted stabilizer states $\{s_l|_{F_p} : l \in [M],\, F_p \cap A_l \ne \emptyset\}$ on $F_p$ have linear span dimension at least $\lceil p/2 \rceil$:
   $$\big|\big\{l \in [M] : F_p \cap A_l \ne \emptyset\big\}\big| \ge \dim_{\mathbb{C}} \mathrm{span}\big\{s_l|_{F_p} : l \in [M],\, F_p \cap A_l \ne \emptyset\big\} \ge \left\lceil \frac{p}{2} \right\rceil.$$
2. **(Residual Rank After Quotienting Out Any Hub $T_0 \subseteq [M]$):** For any subset $T_0 \subseteq [M]$ of pieces (for instance, a hub $T_0 \subseteq \{l \in [M] : \mathcal{X} \subseteq A_l\}$ of full-support pieces on $F_p$) with $\rho_{T_0}(F_p) := \dim_{\mathbb{C}} \mathrm{span}\{s_l|_{F_p} : l \in T_0\} \le |T_0|$, the remaining pieces $l' \in [M] \setminus T_0$ intersecting $F_p$ satisfy
   $$\big|\big\{l' \in [M] \setminus T_0 : F_p \cap A_{l'} \ne \emptyset\big\}\big| \ge \dim_{\mathbb{C}} \mathrm{span}\big\{s_{l'}|_{F_p} : l' \in [M] \setminus T_0\big\} \ge \left\lceil \frac{p}{2} \right\rceil - \rho_{T_0}(F_p) \ge \left\lceil \frac{p}{2} \right\rceil - |T_0|,$$
   and whenever $g_{T_0}|_{F_p} = \sum_{l \in T_0} c_l s_l|_{F_p} \equiv 0$ (phantom cancellation on $F_p$), the remaining pieces $[M] \setminus T_0$ form an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}|_{\mathrm{Odd}(\mathbb{F}_2^p)}$ of stabilizer rank at least $\lceil p/2 \rceil$.

## Description

Combines the global ambient sunflower-to-$W_p$ pullback (`S3360`) with the exact $W$-state stabilizer rank theorem $\chi(W_p) = \chi(g_{p-1}) = \lceil p/2 \rceil$ (`S0030`) to prove that on every $p$-sunflower hull $F_p \subseteq \mathbb{F}_2^n$, the restricted stabilizer pieces span a subspace of dimension at least $\lceil p/2 \rceil$, and any hub $T_0$ leaves at least $\lceil p/2 \rceil - \rho_{T_0}(F_p)$ linearly independent external restrictions on $F_p$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 1 (Theorem 1.2).

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06); every step checked. Remark: $\chi(g_{p-1})=\chi(W_p)$ is not in S0030's Statement; cite the route
- 2026-10-30 attacks/round35-repair/W2-I-report.md: no step of Theorem 1.2 invokes S3120.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 06 Theorem 1.2 never cites S2622; the phantom clause is subadditivity of rank with one summand zero.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
