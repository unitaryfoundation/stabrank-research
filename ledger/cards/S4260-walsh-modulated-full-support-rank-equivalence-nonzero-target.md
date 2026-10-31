---
id: S4260
aliases: [S4260]
kind: theorem
title: Walsh-modulated full-support rank equivalence for nonzero states and single-flat Smith depth bound on H_u^(x n) D t
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0100, S0101, S0420, S2322]
assumes: []
concludes: []
related: [S2323, S0684, S1481, S1485, S2107, S2320, S2324]
proofs: [attacks/round31-argon/02-diagonal-clifford-full-support.md, attacks/round36-referee/referee-N65.md]
referees: [attacks/round36-referee/referee-N117.md]
superseded_by:
tags: [walsh-hadamard, full-support, single-flat, smith-normal-form, 2-adic, successor, round36]
lean:
statement_sha: 5d973c73e0a0f5d6
---

## Statement

Let $\chi_{\mathrm{fs}}(f)$ denote the minimum number of full-support stabilizer states $\tau_j \mathbf{1}_{\mathbb{F}_2^n}$ ($\tau_j : \mathbb{F}_2^n \to \mu_4$ a Clifford quadratic phase) whose $\mathbb{C}$-linear combination equals $f : \mathbb{F}_2^n \to \mathbb{C}$, and let $H_u^{\otimes n}$ denote the unnormalized Walsh-Hadamard transform $(H_u^{\otimes n} f)(y) = \sum_{x \in \mathbb{F}_2^n} (-1)^{y \cdot x} f(x)$. Then, for every $n \ge 1$:
1. **(Walsh-Modulated Full-Support Rank Equivalence):** For every nonzero $\psi : \mathbb{F}_2^n \to \mathbb{C}$,
   $$\frac{1}{2}\Big(\min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi) + 1\Big) \le \chi(\psi) \le \min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi),$$
   where $(D_B \psi)(x) = i^{x^T B x} \psi(x)$.
2. **(Unconditional Single-Flat Embedding and Smith Depth Bound):** For every $R$-integral target $t \in R^{2^n}$ ($R = \mathbb{Z}[i]_{(\varpi)}$, $\varpi = 1+i$) with stabilizer rank $\chi(t) = r \ge 1$, there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $\tilde{t} := H_u^{\otimes n} D_B t \in R^{2^n}$ lies in a single-flat stabilizer-spanned subspace $W_{\mathrm{fs}} = \mathrm{span}\{\hat{s}_1, \dots, \hat{s}_{M_{\mathrm{fs}}}\} \subseteq \mathbb{Q}(i)^{2^n}$ on $\mathbb{F}_2^n$ of dimension $M_{\mathrm{fs}} \le 2r - 1$ and satisfies
   $$e^{\min}(W_{\mathrm{fs}}, \tilde{t}) \le a_{\max}(W_{\mathrm{fs}}) \le M_{\mathrm{fs}}\log_2 M_{\mathrm{fs}} - (M_{\mathrm{fs}} - 2) \le (2r - 1)\log_2(2r - 1) - (2r - 3).$$
3. **(Exact Multilinear Valuation Identity on $H_u^{\otimes n} D_B t$):** For every $t \in R^{2^n}$, $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, and $S \subseteq [n]$, the multilinear coefficient $a_S(\tilde{t}) = [y^S](H_u^{\otimes n} D_B t)(y)$ on $\{0, 1\}^n$ is given by
   $$a_S(\tilde{t}) = (-2)^{|S|} \sum_{x \supseteq S} i^{x^T B x} t(x), \qquad v_\varpi(a_S(\tilde{t})) \ge 2|S|.$$

## Description

Successor of S2323, with the same text except "every nonzero $\psi$" in clause 1 and $n \ge 1$ as in the route. What was wrong (`attacks/round36-referee/referee-N65.md`): S2323 said every $\psi$. At $\psi = 0$ one has $\chi(0) = 0$ by the empty sum, while the left side of clause 1 is at least $\frac12$. The proof is sound for $k = \chi(\psi) \ge 1$: it cites [[S2322]](2), which needs $k \ge 1$. The right inequality holds for every $\psi$. Clauses 2 and 3 are unchanged.

Proof. Route 02, Theorem 2.1 for clause 1, Section 2.2 for clause 2, Section 2.3 item 3 for clause 3. The points the route leaves out, from N65, follow. In clause 2, $\tilde{t}$ is $\mathbb{Q}(i)$-rational and in the $\mathbb{C}$-span of the $\mu_4$-valued $\hat{s}_j$, hence in their $\mathbb{Q}(i)$-span; and $e^{\min} \le a_{\max}$ needs a lattice-maximal basis, [[S0101]], since $\varpi^{a_{\max}}\tilde{t} \in L_S(W_{\mathrm{fs}})$. [[S0420]] needs $M_{\mathrm{fs}} \ge 2$; at $M_{\mathrm{fs}} = 1$, $L_{W_{\mathrm{fs}}} = R\hat{s}_1$ since $\hat{s}_1$ has unit entries, so $a_{\max} = 0 \le 1$. Last, $g(M) = M\log_2 M - M + 2$ is increasing on $M \ge 1$. Clause 3: expand $(-1)^{y \cdot x} = \prod_\ell (1 - 2x_\ell y_\ell)$ and use uniqueness of the multilinear form.

`uses`: [[S0101]] added, per N65. The rest is as in S2323.

## Evidence

- `attacks/round31-argon/02-diagonal-clifford-full-support.md`, Sections 2.1-2.3.
- `attacks/round36-referee/referee-N65.md`, notes on S2323: the counterexample at $\psi = 0$ and the repairs above.

## History

- 2026-10-31 created in round 36 by agent Y10 as the successor of S2323 (`attacks/round36-referee/Y10-report.md`).
- 2026-10-31 Created in round 36 by agent Y10 as the successor of S2323; see attacks/round36-referee/Y10-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N117.md`): Correct. Clause 1 from S2322(2) for $\psi\ne0$ and Clifford invertibility; clause 2 from S0420, S0101, plus the $M_{\mathrm{fs}}=1$ case; clause 3 by expanding $\prod_\ell(1-2x_\ell y_\ell)$. All rechecked. |
