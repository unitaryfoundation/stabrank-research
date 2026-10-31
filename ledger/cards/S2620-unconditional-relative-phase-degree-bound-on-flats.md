---
id: S2620
aliases: [S2620]
kind: theorem
title: Unconditional relative-phase degree 3(m-1) bound for zero-locus and valuation-locus indicators on affine flats
status: refereed
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S1908, S2107, S2108, S2262, S2421, S2422]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N05.md]
superseded_by:
tags: [dicke, relative-phase, atom-polynomial, reed-muller, zero-locus, unconditional-degree, round31]
statement_sha: 887f24e5c234ab3c
---

## Statement

Let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be any non-empty affine flat of dimension $d = \dim_{\mathbb{F}_2} U \ge 0$, let $T$ be a non-empty finite index set of size $|T| = m \ge 1$, let $\{\tau_l\}_{l \in T}$ be Clifford phases on $A$ ($\tau_l : A \to \mu_4 = \{\pm 1, \pm i\}$), and let $(c_l)_{l \in T} \in \mathbb{C}^T$ be **arbitrary complex coefficients** (with zero valuation or integrality assumptions). Set $g_T(x) := \sum_{l \in T} c_l \tau_l(x)$ on $A$, let $\rho_T := \dim_{\mathbb{C}} \operatorname{span}\{\tau_l|_A : l \in T\} \in [1, m]$, choose a basis subset $I(T) \subseteq T$ of size $|I(T)| = \rho_T$ and a reference index $l_0 \in I(T)$, and write the $\rho_T - 1$ relative Clifford phases on $A = x_0 + U$ as
$$\overline{\tau_{l_0}(x_0 + u)}\,\tau_j(x_0 + u) = \omega_{l_0, j} i^{\lambda_{l_0, j}(u)} (-1)^{q_{l_0, j}(u)} \qquad \big(j \in I(T) \setminus \{l_0\}\big),$$
where $\omega_{l_0, j} \in \mu_4$, $\deg_{\mathbb{F}_2}(\lambda_{l_0, j}) \le 1$, $\deg_{\mathbb{F}_2}(q_{l_0, j}) \le 2$, and $r_{\lambda, \mathrm{rel}}(T) := \dim_{\mathbb{F}_2} \operatorname{span}\{\lambda_{l_0, j} : j \in I(T) \setminus \{l_0\}\} \le \min(\rho_T - 1, d)$. Then:
1. **(Degree $\le 3(|T|-1)$ for All $\mu_4$-Invariant Predicates):** For **every** $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$ ($\mu_4 \cdot \mathcal{S} = \mathcal{S}$; in particular $\mathcal{S} = \mathbb{C} \setminus \{0\}$, $\mathcal{S} = \{0\}$, or $\mathcal{S} = \mathbb{C} \setminus \varpi^{-e} R$ for any $e \in \mathbb{Z}$ when $c_l \in \mathbb{Q}(i)$), the exact Boolean indicator $P_{T, \mathcal{S}} : A \to \mathbb{F}_2$ defined by $P_{T, \mathcal{S}}(x) = 1 \iff g_T(x) \in \mathcal{S}$ is an $\mathbb{F}_2$-polynomial on $A$ of degree
   $$\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2(\rho_T - 1) + r_{\lambda, \mathrm{rel}}(T) \le 3(\rho_T - 1) \le 3(|T| - 1) < 3|T|$$
   (and $\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2(\rho_T - 1) \le 2(|T| - 1)$ whenever $r_{\lambda, \mathrm{rel}}(T) = 0$). In particular, for $|T| = 1$, $\deg_{\mathbb{F}_2}(P_{\{l_0\}, \mathcal{S}}) = 0$.
2. **(Degree $\le 3|T|$ for Arbitrary Complex Predicates):** For **every** subset $\mathcal{S} \subseteq \mathbb{C}$ (e.g., $\mathcal{S} = \{1\}$), the indicator $P_{T, \mathcal{S}} : A \to \mathbb{F}_2$ has degree $\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$.
3. **(Unconditional Reed–Muller Minimum Distance Lower Bound):** Under (1), if $P_{T, \mathcal{S}} \not\equiv 0$ on $A$, then
   $$\big|\{x \in A : g_T(x) \in \mathcal{S}\}\big| = \big|\operatorname{supp}(P_{T, \mathcal{S}})\big| \ge 2^{d - \deg_{\mathbb{F}_2}(P_{T, \mathcal{S}})} \ge 2^{d - (2(\rho_T - 1) + r_{\lambda, \mathrm{rel}}(T))} \ge 2^{d - 3(|T| - 1)}.$$

## Description

Completely decouples the $\mathbb{F}_2$-polynomial degree of cell zero-locus indicators $\mathbf{1}_{g_T(x) \ne 0}$ and valuation-locus indicators $\mathbf{1}_{g_T(x) \notin \varpi^{-e} R}$ from Smith normal form bounds (`S0420`, `S0425`), single-flat log-exponent conjectures (`S2107`), and truncated cell-closure ceilings (`S2261`, `S2262`, $\mu_0 \le 6$). Because $\tau_{l_0}(x) \in \mu_4$ is a unit at every $x \in A$, $\overline{\tau_{l_0}(x)} g_T(x)$ depends on $x$ only through the $\rho_T - 1 \le |T| - 1$ relative Clifford phases $\overline{\tau_{l_0}}\tau_j$ ($j \in I(T) \setminus \{l_0\}$), lowering the degree bound from $3|T|$ (`S2142`) to $3(|T|-1)$ unconditionally for all finite $|T| = m \ge 1$ and arbitrary $c_l \in \mathbb{C}$.

## Evidence

Proved in `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md` (Section 1, Theorem 1.1).

## History

- 2026-10-22 created in round 31 Wave 2 by Agent 17.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Minor. Atom argument proves all three clauses. Only slip: $r\le d$ needs $\lambda$ linear, while the card says degree $\le1$; constants go into $\omega$ and $q$. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2420 is listed but never invoked (attacks/round36-referee/referee-N05.md); edge dropped.
- 2026-10-30 attacks/round36-referee/Z4-report.md: listed, never invoked; S0001 suffices for the phase form (attacks/round36-referee/referee-N05.md). The Z2 line drops S2420.
