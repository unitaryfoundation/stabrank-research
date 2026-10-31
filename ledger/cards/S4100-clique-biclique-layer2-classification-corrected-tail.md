---
id: S4100
aliases: [S4100]
kind: theorem
title: Quotient-syndrome clique-biclique classification of second-layer sections, with the D_2 tail corrected
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041]
assumes: []
concludes: []
related: [S2540, S2541, S1120]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round36-referee/referee-N03.md]
referees: [attacks/round36-referee/referee-N23.md]
superseded_by:
tags: [dicke, second-layer, affine-flat, graph-structure, swap-subspace, biclique]
lean:
statement_sha: 4f64b1fd0ad546cd
---

## Statement

Let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat, let $\pi_A : [n] \to \mathbb{F}_2^n / U$ be the coordinate quotient map $\pi_A(i) = e_i + U$, let $\beta_A = x_0 + U \in \mathbb{F}_2^n / U$ be the coset syndrome, and let $C_\alpha = \pi_A^{-1}(\alpha)$ be the swap fibers ($C_0 = \{i : e_i \in U\}$, $\sigma(A) = \max_{\alpha\ne 0}|C_\alpha|$, $\sigma_*(A) = \max_\alpha |C_\alpha|$). Write $E(C)=\{z\in\mathbb{F}_2^C:|z|\text{ even}\}$ and $D_2(d)=\sum_{j\le2}\binom dj$ ([[S0041]]). View $G(A) := ([n], A \cap \Lambda_2)$ as a simple graph on $[n]$.
1. **(Neighbor Fiber Locking)**: For every vertex $i \in [n]$, $N_{G(A)}(i) = C_{\pi_A(i) + \beta_A} \setminus \{i\}$.
2. **(Zero-Containing Regime $0 \in A$, $\beta_A = 0$)**: $G(A) = \bigsqcup_{\alpha} K_{|C_\alpha|}$ is the vertex-disjoint union of complete graphs on the fibers $C_\alpha$. Moreover, defining the swap subspace $U_{\mathrm{swap}}(A) := \mathbb{F}_2^{C_0} \times \prod_{\alpha\ne 0:\, C_\alpha\ne\emptyset} E(C_\alpha) \subseteq U$ of dimension $d_{\mathrm{swap}}(A) := |C_0| + \sum_{\alpha\ne 0:\, C_\alpha\ne\emptyset}(|C_\alpha|-1) \le d$, all of $A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$ is contained in $U_{\mathrm{swap}}(A)$, every point of $U \setminus U_{\mathrm{swap}}(A)$ has weight at least $3$, and
   $$|A \cap \Lambda_2| = \sum_{\alpha} \binom{|C_\alpha|}{2} \le \min\left(\binom{d_{\mathrm{swap}}(A)+1}{2},\; \binom{|C_0|}{2} + \frac{\sigma(A)}{2}\bigl(d_{\mathrm{swap}}(A)-|C_0|\bigr)\right) \le \binom{d+1}{2}.$$
3. **(Zero-Avoiding Regime $0 \notin A$, $\beta_A \ne 0$)**: Letting $\{C_{\alpha_t}, C_{\alpha_t+\beta_A}\}_{t=1}^{m_{\mathrm{bic}}}$ be the complementary fiber pairs with $x_t := |C_{\alpha_t}| \ge 1$ and $y_t := |C_{\alpha_t+\beta_A}| \ge 1$, the graph $G(A)$ is the vertex-disjoint union of $m_{\mathrm{bic}}$ bicliques $K_{x_t,y_t}$ satisfying $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 1) \le d + 1$ and
   $$|A \cap \Lambda_2| = \sum_{t=1}^{m_{\mathrm{bic}}} x_t y_t \le \min\left(\left\lfloor \frac{(d+2)^2}{4}\right\rfloor,\; \sigma_*(A)(d+1)\right) \le D_2(d),$$
   and the last bound improves to $\le D_2(d)-1$ for $d\ge3$.

## Description

Drop-in successor of [[S2540]]. What changed: only the tail of clause 3. S2540 sealed $\le D_2(d)-1$ for every $d$, which fails at $d=0,1,2$ under the ledger's $D_2$ of [[S0041]]: $A=\{e_1+e_2\}$ gives $1\le0$. The route file set a private $D_2$ (line 165), under which the tail was an identity; the private reading is not the ledger's. Now $\lfloor(d+2)^2/4\rfloor\le D_2(d)$ for all $d\ge0$, with values $1,2,4,6,9$ against $1,2,4,7,11$ at $d=0,\dots,4$, and $\lfloor(d+2)^2/4\rfloor\le d(d+1)/2=D_2(d)-1$ for $d\ge3$. Clauses 1 and 2 and the $\min$ of clause 3 are unchanged.

Proof: clause 1 is $e_i+e_j\in x_0+U\iff\pi_A(i)+\pi_A(j)=\beta_A$. Clause 2 reduces $z\in U\setminus U_{\mathrm{swap}}$ modulo $U_{\mathrm{swap}}$ to a nonzero vector on one representative per fiber, of weight at least 3. Clause 3 takes one edge per biclique and counts the swap vectors with the differences of edges; block parity shows independence, giving $\sum_t(x_t+y_t-1)-1\le d$.

`uses`: [[S0052]] was never invoked, and [[S1120]] only lent notation. [[S0041]] supplies $D_2$.

## Evidence

Route: `attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md`, Theorem 1.1. Referee: `attacks/round36-referee/referee-N03.md`, Sections 2 and 4 (S2540): everything before the tail checked, with the three counterexamples at $d=0,1,2$.

## History

- 2026-10-30 created in round 36 by agent Z3 as successor of S2540.
- 2026-10-30 Successor of S2540, tail $\le D_2(d)$; attacks/round36-referee/Z3-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N23.md`): Correct. Clause 1 is the fiber identity; clause 2 needs parity and superadditivity of $\binom{m+1}{2}$; clause 3 needs block parity and superadditivity of $\lfloor(s+1)^2/4\rfloor$. Tail checked: $d=0,1,2$ equality, $d\ge3$ by $d
