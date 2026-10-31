---
id: S2540
slug: quotient-syndrome-clique-biclique-layer2-classification
kind: theorem
title: "Quotient-Syndrome Clique-Biclique Classification of Second-Layer Sections A cap Lambda_2"
priority: high
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
agent: 04
tags: [dicke, second-layer, affine-flat, graph-structure, swap-subspace, biclique]
uses: [S0052, S1120]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
date: 2026-10-22
superseded_by: S4100
statement_sha: 568c275970624c45
---

## Statement
Let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat, let $\pi_A : [n] \to \mathbb{F}_2^n / U$ be the coordinate quotient map $\pi_A(i) = e_i + U$, let $\beta_A = x_0 + U \in \mathbb{F}_2^n / U$ be the coset syndrome, and let $C_\alpha = \pi_A^{-1}(\alpha)$ be the swap fibers ($C_0 = \{i : e_i \in U\}$, $\sigma(A) = \max_{\alpha\ne 0}|C_\alpha|$, $\sigma_*(A) = \max_\alpha |C_\alpha|$). View $G(A) := ([n], A \cap \Lambda_2)$ as a simple graph on $[n]$.
1. **(Neighbor Fiber Locking)**: For every vertex $i \in [n]$, $N_{G(A)}(i) = C_{\pi_A(i) + \beta_A} \setminus \{i\}$.
2. **(Zero-Containing Regime $0 \in A$, $\beta_A = 0$)**: $G(A) = \bigsqcup_{\alpha} K_{|C_\alpha|}$ is the vertex-disjoint union of complete graphs on the fibers $C_\alpha$. Moreover, defining the swap subspace $U_{\mathrm{swap}}(A) := \mathbb{F}_2^{C_0} \times \prod_{\alpha\ne 0:\, C_\alpha\ne\emptyset} E(C_\alpha) \subseteq U$ of dimension $d_{\mathrm{swap}}(A) := |C_0| + \sum_{\alpha\ne 0:\, C_\alpha\ne\emptyset}(|C_\alpha|-1) \le d$, $100\%$ of $A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$ is contained in $U_{\mathrm{swap}}(A)$ (while every coset in $U \setminus U_{\mathrm{swap}}(A)$ lies strictly in $\Lambda_{\ge 3}$), and
   $$|A \cap \Lambda_2| = \sum_{\alpha} \binom{|C_\alpha|}{2} \le \min\left(\binom{d_{\mathrm{swap}}(A)+1}{2},\; \binom{|C_0|}{2} + \frac{\sigma(A)}{2}\bigl(d_{\mathrm{swap}}(A)-|C_0|\bigr)\right) \le \binom{d+1}{2}.$$
3. **(Zero-Avoiding Regime $0 \notin A$, $\beta_A \ne 0$)**: Letting $\{C_{\alpha_t}, C_{\alpha_t+\beta_A}\}_{t=1}^{m_{\mathrm{bic}}}$ be the complementary fiber pairs with $x_t := |C_{\alpha_t}| \ge 1$ and $y_t := |C_{\alpha_t+\beta_A}| \ge 1$, the graph $G(A)$ is the vertex-disjoint union of $m_{\mathrm{bic}}$ bicliques $K_{x_t,y_t}$ satisfying $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 1) \le d + 1$ and
   $$|A \cap \Lambda_2| = \sum_{t=1}^{m_{\mathrm{bic}}} x_t y_t \le \min\left(\left\lfloor \frac{(d+2)^2}{4}\right\rfloor,\; \sigma_*(A)(d+1)\right) \le D_2(d) - 1.$$

## Description
(1) $\{i,j\} \in E(G(A)) \iff e_i + e_j \in x_0 + U \iff \pi_A(i) + \pi_A(j) = \beta_A \iff \pi_A(j) = \pi_A(i) + \beta_A$ (equivalently, $(e_i+e_j)+(e_i+e_k) = e_j+e_k \in U$).
(2) When $\beta_A = 0$, $N_{G(A)}(i) = C_{\pi_A(i)}\setminus\{i\}$, so $G(A) = \bigsqcup_\alpha K_{|C_\alpha|}$. The generators $\{e_i : i\in C_0\}$ and $\{e_{i_\alpha}+e_j : j\in C_\alpha\setminus\{i_\alpha\}\}$ ($\alpha\ne 0$) have disjoint pivot coordinates and span $U_{\mathrm{swap}}(A) \subseteq U$ of dimension $d_{\mathrm{swap}}(A) \le d$. Any $z \in U \setminus U_{\mathrm{swap}}(A)$ reduces modulo $U_{\mathrm{swap}}(A)$ to a nonzero vector $z'\in U$ supported on the representative set $\{i_\alpha : \alpha\ne 0\}$; since $i_\alpha \notin C_0$ and $\pi_A(i_\alpha) \ne \pi_A(i_{\alpha'})$ for $\alpha \ne \alpha'$, $|z'| \ge 3$, so $z$ has odd weight on at least 3 distinct fibers $C_\alpha$ and $|z| \ge 3$.
(3) When $\beta_A \ne 0$, $N_{G(A)}(i) = C_{\pi_A(i)+\beta_A}$, giving $G(A) = \bigsqcup_{t=1}^{m_{\mathrm{bic}}} K_{x_t,y_t}$. Choosing one edge $w_t \in K_{x_t,y_t}$ per biclique, the $(x_t-1)+(y_t-1)$ intra-fiber swap vectors in $K_{x_t,y_t}$ together with the $m_{\mathrm{bic}}-1$ inter-biclique differences $w_t + w_1 \in U$ ($2 \le t \le m_{\mathrm{bic}}$) form $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t+y_t-1)-1 \le d$ linearly independent vectors in $U$, yielding the stated bounds. $\square$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N03.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N03.md`): Wrong. Trailing $\le D_2(d)-1$ fails at $d=0,1,2$ under S0041: $A=\{e_1+e_2\}$ gives $1\le0$. Route's private $D_2$ makes it a tautology. Everything before it is proved. |
- 2026-10-30 Round 36: tail $\le D_2(d)-1$ fails at $d=0,1,2$ under S0041; S4100 keeps the rest with $\le D_2(d)$. See attacks/round36-referee/Z3-report.md.
