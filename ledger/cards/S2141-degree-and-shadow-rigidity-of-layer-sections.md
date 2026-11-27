---
id: S2141
aliases: [S2141]
kind: theorem
title: Degree and shadow rigidity of Dicke layer sections on affine flats
status: refereed
priority: archived
date: 2026-04-14
round: attacks/round30-structure
uses: [S0047, S0820, S0821, S2140, S4171]
assumes: []
concludes: []
related: [S0041, S0060, S1923, S2142, S2143]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-12]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by:
tags: [Dicke, layer-section, f2-degree, reed-muller, shadow-rank, lucas-theorem]
lean:
statement_sha: d644322f3564f3dd
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d \ge 0$ such that $A \cap \Lambda_k \ne \emptyset$, and view $\mathbf{1}_{A \cap \Lambda_k} : A \to \mathbb{F}_2$ as a Boolean function on $A \cong \mathbb{F}_2^d$. Then:
1. The $\mathbb{F}_2$-polynomial degree of $\mathbf{1}_{A \cap \Lambda_k}$ on $A$ satisfies
   $$\deg_{\mathbb{F}_2}(\mathbf{1}_{A \cap \Lambda_k}) \ge d - k - \lceil \log_2 |A \cap \Lambda_k| \rceil \ge d - k - \lceil \log_2 D_k(d) \rceil,$$
   where $D_k(d) = \sum_{j=0}^k \binom{d}{j}$. In particular, if $d > k + \lceil \log_2 D_k(d) \rceil + r$, then $\mathbf{1}_{A \cap \Lambda_k} \notin \operatorname{RM}(r, A)$.
2. For any local localization $R$ of $\mathbb{Z}[\zeta_8]$ above $2$, the $R$-stabilizer rank and $\mathbb{F}_2$-subcube rank of $\mathbf{1}_{A \cap \Lambda_k}$ satisfy
   $$\chi_R(\mathbf{1}_{A \cap \Lambda_k}) \ge \rho_2(\mathbf{1}_{A \cap \Lambda_k}) \ge \frac{|A \cap \Lambda_k|}{D_k(k + \lceil \log_2 |A \cap \Lambda_k| \rceil)}.$$
3. When $A$ is a coordinate $d$-subcube obtained by fixing $n-d$ coordinates to weight $c \in [0, k]$ ($k' = k-c \le d$), the exact $\mathbb{F}_2$-degree is
   $$\deg_{\mathbb{F}_2}(\mathbf{1}_{A \cap \Lambda_k}) = \max\left\{m \le d : \binom{m}{k'} \equiv 1 \pmod 2\right\} \ge d - 2^{\lfloor \log_2 k' \rfloor + 1} + 1 \ge d - 2k' + 1.$$

## Description

Establishes that any non-empty section $A \cap \Lambda_k$ of a Dicke layer by a high-dimensional affine flat $A$ has near-maximal $\mathbb{F}_2$-degree $d - O(k \log d)$ on $A$ and cannot be represented by a single stabilizer state or bounded-degree polynomial on $A$. The proof applies `S1921` (`S0047` + `S1901`): if $\deg_{\mathbb{F}_2}(\mathbf{1}_{A \cap \Lambda_k}) = r$, multiplying by a degree-$a$ polynomial isolating a single point $x^* \in A \cap \Lambda_k$ yields the point indicator $\delta_{x^*}$ on $A$ of degree $r + a < d$ whenever $r < d - a$, which by `S0047` has $\operatorname{RM}(k, A)$-orthogonal support and contradicts $\operatorname{cl}_k((A \cap \Lambda_k) \setminus \{x^*\}) \subseteq \Lambda_k \setminus \{x^*\}$. Part 2 follows by applying `S1920` (`S0621`) to any mod-2 shadow decomposition on $A \cap \Lambda_k$, and Part 3 computes the exact degree on coordinate subcubes via the ANF of symmetric polynomials and Lucas' theorem.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 1.2, Theorem 1.2).

**Referee Note (`29-referee-24-layer-protrusion.md`):** In Part 3, the shadow bound applies for $1 \le k' \le k$.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 refereed with minor dependency/range clarification by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.1). Status set to refereed.
- 2026-10-30 Route Theorem 1.2 uses S0047 and Lemma 2.1, now S4171(1), and never invokes S0052; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
