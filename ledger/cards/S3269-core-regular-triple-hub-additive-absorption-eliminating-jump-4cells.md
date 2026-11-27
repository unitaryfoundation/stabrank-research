---
id: S3269
title: Core-Regular Triple-Hub Additive Absorption Eliminating Jump 4-Cells
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, triple-hub, additive-absorption, jump-4cells]
uses: [S2940, S3260, S3267, S3268, S3621, S3874]
related: [S0622, S2107, S3103, S4324]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S4324
statement_sha: 6a10166147a9a54f
---

## Statement

Let $S \in \binom{H_{\mathrm{deep}}}{3}$ be a triple hub with active ambient subflat $F_0 = A_{S,b}$, and let $T_1 = S \cup \{l^{(1)}\}, \dots, T_r = S \cup \{l^{(r)}\}$ be surviving 4-cells extending $S$ with subflats $E_j := F_0 \cap A_{l^{(j)}} \subseteq F_0$.
1. **(Boundary hyperplane-jump diagonal collapse):** If $r = 2$ and $E_1 = \{u_1 = 0\}, E_2 = \{u_2 = 0\}$ are independent hyperplanes in a subflat $F_0' \subseteq F_0$ of dimension $T_*^{(4)} + 1$ ($\dim E_1 = \dim E_2 = T_*^{(4)}$) with equal telescoped discrepancy $\widetilde{D}$, then on $F_0' \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ (where $E_1 \cap E_2 \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$),
   $$\mathbf{1}_{E_1}(x) + \mathbf{1}_{E_2}(x) = \mathbf{1}_{F_{\mathrm{diag}}}(x) \qquad \forall x \in F_0' \setminus \mathrm{Ov}_5(H_{\mathrm{deep}}),$$
   where $F_{\mathrm{diag}} := \{x \in F_0' : u_1(x) + u_2(x) = 1\}$ is a single affine flat of dimension $T_*^{(4)}$, collapsing every matched pair of boundary jump 4-cells into a single flat.
2. **(Core-regular high-core absorption into $\mathrm{Ov}_5(H_{\mathrm{deep}})$):** Whenever $r \ge 2$ extensions $E_1, \dots, E_r$ on $F_0$ intersect in a common core flat $K := \bigcap_{j=1}^r E_j \subseteq A_{S \cup \{l^{(1)}, \dots, l^{(r)}\}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$ of dimension $\dim K > T_*^{(4)}$, the core $K$ is itself a zero-closure-cost high-dimensional affine flat contained entirely inside $\mathrm{Ov}_5(H_{\mathrm{deep}})$, and any complement decomposition $\mathbf{1}_{E_j} = \mathbf{1}_{F_0} - \sum_{\gamma} \mathbf{1}_{H_{j,\gamma}}$ into coset hyperplanes $H_{j,\gamma} \subset F_0$ of dimension $\dim F_0 - 1 > T_*^{(4)}$ eliminates $E_j$ at zero degree-$k$ closure cost whenever the coset hyperplanes avoid low-cell crosstalk outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$.

## Proof Summary

For (1), on $F_0' \setminus (E_1 \cap E_2)$, the pair $(u_1(x), u_2(x)) \in \mathbb{F}_2^2 \setminus \{(0,0)\}$ satisfies $\mathbf{1}_{\{u_1=0\}} + \mathbf{1}_{\{u_2=0\}} = \mathbf{1}_{\{u_1+u_2=1\}}$ identically (`S2947(1)`), and $E_1 \cap E_2 \subseteq A_{S \cup \{l^{(1)}, l^{(2)}\}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$. For (2), $K \subseteq A_{S \cup \{l^{(1)}, l^{(2)}\}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$ is an affine flat of dimension $> T_*^{(4)}$ and each coset hyperplane $H_{j,\gamma} \subset F_0$ has dimension $\dim F_0 - 1 \ge \dim K + c_j - 1 > T_*^{(4)}$, so by `S3261` both $F_0$ and $H_{j,\gamma}$ have zero degree-$k$ closure cost. See Theorem 6.3 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: route proof incoherent; coset decomposition false for codim $\ge2$; absorption into $\mathrm{Ov}_5$ unproved
- 2026-10-30 attacks/round35-repair/succ-01-report.md: stays stated; clause 1 is a true identity, but clause 2's coset step is false for codim $\ge2$, leaving only a boundary window.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2947 entry dropped; it cites S2947(1) for an elementary identity off $(0,0)$ that S2947 does not contain.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S3003 re-pointed to S3874; card already stated, constant $\frac3{64}$ replaces $\frac5{64}$.
- 2026-10-30 The closure step is the per-piece form, S3621, already in uses; attacks/round36-referee/Y1-report.md.
- 2026-10-31 attacks/round38-prove/P01-report.md: the coset decomposition exists only in codimension 1, where $E_j$ is already high; closure cost and crosstalk are undefined; S4324 proves a high core excludes residual 4-atoms, plus the identity of clause 1.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q01.md` confirmed the rejection of the sealed text.
