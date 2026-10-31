---
id: S2541
slug: exact-layer-hull-dimension-and-active-support-compression
kind: theorem
title: "Exact Layer-Hull Dimension d^(2)(A) and Active-Support Compression on Dicke Layers"
priority: high
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
agent: 04
tags: [dicke, layer-hull, active-support, second-layer, block-embedding]
uses: [S0052, S2540]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
date: 2026-10-22
superseded_by: S4101
statement_sha: 12d9299be4482991
---

## Statement
For any affine flat $A \subseteq \mathbb{F}_2^n$ and $k \ge 1$ with $A \cap \Lambda_k \ne \emptyset$, define its $k$-th layer hull $A^{(k)} := \mathrm{aff}(A \cap \Lambda_k) \subseteq A$, hull dimension $d^{(k)}(A) := \dim A^{(k)} \le \dim A$, and active coordinate set $V_k(A) := \bigcup_{x \in A \cap \Lambda_k} \mathrm{supp}(x) \subseteq [n]$.
1. **(General Active-Support Compression)**: $A \cap \Lambda_k = A^{(k)} \cap \Lambda_k$, $A \setminus A^{(k)} \subseteq A \setminus \Lambda_k$, every coordinate outside $V_k(A)$ is identically $0$ on $A^{(k)}$, and $|V_k(A)| \le k\bigl(d^{(k)}(A) + 1\bigr) \le k(d+1)$.
2. **(Exact Closed-Form Dimension of $A^{(2)}$ at $k=2$)**:
   - **($0 \in A$, $\max_\alpha |C_\alpha| \ge 3$)**: Let $C_{\alpha_1},\dots,C_{\alpha_m}$ be the fibers with $s_t = |C_{\alpha_t}| \ge 2$. Then $0 \in A^{(2)}$, $A^{(2)} = \prod_{t=1}^m E(C_{\alpha_t}) \times \{0\}^{[n]\setminus V_2(A)}$, $d^{(2)}(A) = \sum_{t=1}^m (s_t - 1) \le d_{\mathrm{swap}}(A)$, $|V_2(A)| = d^{(2)}(A) + m \le 2d^{(2)}(A) - 1$, and $|A\cap\Lambda_2| \le \binom{d^{(2)}(A)+1}{2}$.
   - **($0 \in A$, $G(A) = mK_2$ a matching of $m \ge 1$ edges)**: $0 \notin A^{(2)}$, $d^{(2)}(A) = m - 1$, $|V_2(A)| = 2d^{(2)}(A) + 2$, and $|A\cap\Lambda_2| = d^{(2)}(A) + 1$.
   - **($0 \notin A$, $G(A) = \bigsqcup_{t=1}^{m_{\mathrm{bic}}} K_{x_t,y_t}$)**: $0 \notin A^{(2)}$, $d^{(2)}(A) = \sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 1) - 1 \le d$, $|V_2(A)| = d^{(2)}(A) + m_{\mathrm{bic}} + 1 \le 2d^{(2)}(A) + 2$, and $|A \cap \Lambda_2| = \sum_{t=1}^{m_{\mathrm{bic}}} x_t y_t \le \min\bigl(\lfloor (d^{(2)}(A)+2)^2/4\rfloor,\; \sigma_*(A)(d^{(2)}(A)+1)\bigr) \le D_2(d^{(2)}(A)) - 1$.
3. **(Canonical Block-Subflat Embedding)**: Every clique $K_s$ ($0\in A$) is the $\Lambda_2$-slice of $E(C_\alpha)\times\{0\} \subseteq A^{(2)}$ (protruding by $2^{s-1}-\binom{s}{2}$ outside-layer points), and every biclique $K_{x_t,y_t}$ ($0\notin A$) is the $\Lambda_2$-slice of $O(C_{\alpha_t})\times O(C_{\alpha_t+\beta_A})\times\{0\} \subseteq A^{(2)}$ (restricting $\mathbf{1}_{\Lambda_2}$ to $W_{x_t}\otimes W_{y_t}$ and protruding by $2^{x_t+y_t-2} - x_t y_t$ outside-layer points).

## Description
(1) Choosing $d^{(k)}(A)+1$ affinely independent points $y_0,\dots,y_{d^{(k)}} \in A \cap \Lambda_k$ spanning $A^{(k)}$ over $\mathbb{F}_2$ shows that every $x \in A^{(k)}$ has $\mathrm{supp}(x) \subseteq \bigcup_{j=0}^{d^{(k)}} \mathrm{supp}(y_j)$, which has size at most $k(d^{(k)}(A)+1)$.
(2) When $0\in A$ and some $s_1 \ge 3$, three triangle edges in $C_{\alpha_1}$ sum to $(e_1+e_2)+(e_2+e_3)+(e_1+e_3) = 0 \in A^{(2)}$, so $A^{(2)} = \mathrm{span}(A\cap\Lambda_2) = \prod_{t=1}^m E(C_{\alpha_t})\times\{0\}$ of dimension $\sum_{t=1}^m(s_t-1)$. When $G(A) = mK_2$, the $m$ disjoint edges are linearly independent, so their affine span has dimension $m-1$ and misses $0$. When $0\notin A$, each biclique $K_{x_t,y_t}$ has affine hull $O(C_{\alpha_t})\times O(C_{\alpha_t+\beta_A})$ of dimension $x_t+y_t-2$ on pairwise disjoint coordinate blocks, so their affine join has dimension $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t+y_t-2) + (m_{\mathrm{bic}}-1) = \sum_{t=1}^{m_{\mathrm{bic}}}(x_t+y_t-1) - 1$. $\square$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N03.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N03.md`): Wrong. Clause 3 inclusion $E(C_\alpha)\times\{0\}\subseteq A^{(2)}$ fails on matchings: $A=\{00,11\}$ has hull $\{11\}$. Also the $D_2-1$ tail of S2540. |
- 2026-10-30 Round 36: clause 3 inclusion fails on matchings, $A=\{00,11\}$, and the tail of bullet 3 fails; S4101 corrects both. See attacks/round36-referee/Z3-report.md.
