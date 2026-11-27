---
id: S4101
aliases: [S4101]
kind: theorem
title: Exact layer-hull dimension d^(2)(A), active-support compression, and block subflats in A or its hull
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S4100]
assumes: []
concludes: []
related: [S2541, S2540]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round36-referee/referee-N03.md]
referees: [attacks/round36-referee/referee-N23.md]
superseded_by:
tags: [Dicke, layer-hull, active-support, second-layer, block-embedding]
lean:
statement_sha: 0dbbc14bcd31dcb8
---

## Statement

For any affine flat $A \subseteq \mathbb{F}_2^n$ and $k \ge 1$ with $A \cap \Lambda_k \ne \emptyset$, define its $k$-th layer hull $A^{(k)} := \mathrm{aff}(A \cap \Lambda_k) \subseteq A$, hull dimension $d^{(k)}(A) := \dim A^{(k)} \le \dim A$, and active coordinate set $V_k(A) := \bigcup_{x \in A \cap \Lambda_k} \mathrm{supp}(x) \subseteq [n]$. Fibers $C_\alpha$, syndrome $\beta_A$, $\sigma_*(A)$, $d_{\mathrm{swap}}(A)$, $E(C)$ and $D_2$ are as in [[S4100]]; $O(C)=\{z\in\mathbb{F}_2^C:|z|\text{ odd}\}$; $d=\dim A$.
1. **(General Active-Support Compression)**: $A \cap \Lambda_k = A^{(k)} \cap \Lambda_k$, $A \setminus A^{(k)} \subseteq A \setminus \Lambda_k$, every coordinate outside $V_k(A)$ is identically $0$ on $A^{(k)}$, and $|V_k(A)| \le k\bigl(d^{(k)}(A) + 1\bigr) \le k(d+1)$.
2. **(Exact Closed-Form Dimension of $A^{(2)}$ at $k=2$)**:
   - **($0 \in A$, $\max_\alpha |C_\alpha| \ge 3$)**: Let $C_{\alpha_1},\dots,C_{\alpha_m}$ be the fibers with $s_t = |C_{\alpha_t}| \ge 2$. Then $0 \in A^{(2)}$, $A^{(2)} = \prod_{t=1}^m E(C_{\alpha_t}) \times \{0\}^{[n]\setminus V_2(A)}$, $d^{(2)}(A) = \sum_{t=1}^m (s_t - 1) \le d_{\mathrm{swap}}(A)$, $|V_2(A)| = d^{(2)}(A) + m \le 2d^{(2)}(A) - 1$, and $|A\cap\Lambda_2| \le \binom{d^{(2)}(A)+1}{2}$.
   - **($0 \in A$, $G(A) = mK_2$ a matching of $m \ge 1$ edges)**: $0 \notin A^{(2)}$, $d^{(2)}(A) = m - 1$, $|V_2(A)| = 2d^{(2)}(A) + 2$, and $|A\cap\Lambda_2| = d^{(2)}(A) + 1$.
   - **($0 \notin A$, $G(A) = \bigsqcup_{t=1}^{m_{\mathrm{bic}}} K_{x_t,y_t}$)**: $0 \notin A^{(2)}$, $d^{(2)}(A) = \sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 1) - 1 \le d$, $|V_2(A)| = d^{(2)}(A) + m_{\mathrm{bic}} + 1 \le 2d^{(2)}(A) + 2$, and $|A \cap \Lambda_2| = \sum_{t=1}^{m_{\mathrm{bic}}} x_t y_t \le \min\bigl(\lfloor (d^{(2)}(A)+2)^2/4\rfloor,\; \sigma_*(A)(d^{(2)}(A)+1)\bigr) \le D_2(d^{(2)}(A))$, and the last bound improves to $\le D_2(d^{(2)}(A))-1$ for $d^{(2)}(A)\ge3$.
3. **(Canonical Block-Subflat Embedding)**: Let $0\in A$ and let $K_s$, $s\ge2$, be the clique on a fiber $C_\alpha$. Then $K_s$ is the $\Lambda_2$-slice of $E(C_\alpha)\times\{0\} \subseteq A$, which protrudes by $2^{s-1}-\binom{s}{2}$ outside-layer points; if some fiber has size at least $3$, then also $E(C_\alpha)\times\{0\}\subseteq A^{(2)}$. Let $0\notin A$. Then every biclique $K_{x_t,y_t}$ is the $\Lambda_2$-slice of $O(C_{\alpha_t})\times O(C_{\alpha_t+\beta_A})\times\{0\} \subseteq A^{(2)}$, which protrudes by $2^{x_t+y_t-2} - x_t y_t$ outside-layer points and on which $\mathbf{1}_{\Lambda_2}$ restricts to $W_{x_t}\otimes W_{y_t}$.

## Description

Drop-in successor of [[S2541]]. Two changes.

(a) Clause 3, clique half. S2541 sealed $E(C_\alpha)\times\{0\}\subseteq A^{(2)}$ for every clique. This fails on matchings: for $n=2$, $A=\{00,11\}$ the hull is $\{11\}$ while $E(C_\alpha)\times\{0\}=\{00,11\}$, and bullet 2 of the same card has $0\notin A^{(2)}$. Now the inclusion in $A^{(2)}$ needs a fiber of size at least 3; in the matching case the slice and the protrusion count hold with $\subseteq A$.

(b) The tail $\le D_2-1$ of bullet 3, as in [[S4100]]: it holds for $d^{(2)}\ge3$, and $\le D_2$ holds for all values.

Clause 1 and bullets 1, 2 are unchanged. Proof: (1) $d^{(k)}+1$ affinely independent points of $A\cap\Lambda_k$ span the hull, and every point of the hull has support in the union of theirs. (2) A triangle sums to $0$ in bullet 1, so the hull is a span; disjoint edges are independent in bullet 2; in bullet 3 the biclique hulls $O\times O$ have dimension $x_t+y_t-2$ on disjoint blocks, and their join adds $m_{\mathrm{bic}}-1$. (3) is direct from the definitions.

Users mostly need only the definition of $A^{(k)}$ and clause 1. `uses`: [[S0052]] was never invoked; [[S0041]] supplies $D_2$.

## Evidence

Route: `attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md`, Theorem 2.1. Referee: `attacks/round36-referee/referee-N03.md`, Sections 2 and 4 (S2541).

## History

- 2026-10-30 created in round 36 by agent Z3 as successor of S2541.
- 2026-10-30 Successor of S2541, clique half of clause 3 and tail corrected; attacks/round36-referee/Z3-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N23.md`): Correct. Every bullet recomputed: triangle gives $0$ in the hull, disjoint edges are independent, biclique hulls join with $m_{\mathrm{bic}}-1$ extra dimensions; $|V_2|$ bounds and clause 3 follow. Matching case correctly exclude
