---
id: S2323
aliases: [S2323]
kind: theorem
title: Walsh-modulated full-support rank equivalence and single-flat Smith depth bound on H_u^(x n) D t
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S0420, S2322]
assumes: []
concludes: []
related: [S0004, S0684, S0685, S0820, S1481, S1485, S2107, S2320, S2324, S4260]
proofs: [attacks/round31-argon/02-diagonal-clifford-full-support.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4260
tags: [walsh-hadamard, full-support, single-flat, smith-normal-form, 2-adic, round31]
statement_sha: 0293e6b8c898d71c
---

## Statement

Let $\chi_{\mathrm{fs}}(f)$ denote the minimum number of full-support stabilizer states $\tau_j \mathbf{1}_{\mathbb{F}_2^n}$ ($\tau_j : \mathbb{F}_2^n \to \mu_4$ a Clifford quadratic phase) whose $\mathbb{C}$-linear combination equals $f : \mathbb{F}_2^n \to \mathbb{C}$, and let $H_u^{\otimes n}$ denote the unnormalized Walsh–Hadamard transform $(H_u^{\otimes n} f)(y) = \sum_{x \in \mathbb{F}_2^n} (-1)^{y \cdot x} f(x)$. Then:
1. **(Walsh-Modulated Full-Support Rank Equivalence):** For every $\psi : \mathbb{F}_2^n \to \mathbb{C}$,
   $$\frac{1}{2}\Big(\min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi) + 1\Big) \le \chi(\psi) \le \min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi),$$
   where $(D_B \psi)(x) = i^{x^T B x} \psi(x)$.
2. **(Unconditional Single-Flat Embedding and Smith Depth Bound):** For every $R$-integral target $t \in R^{2^n}$ ($R = \mathbb{Z}[i]_{(\varpi)}$, $\varpi = 1+i$) with stabilizer rank $\chi(t) = r \ge 1$, there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $\tilde{t} := H_u^{\otimes n} D_B t \in R^{2^n}$ lies in a single-flat stabilizer-spanned subspace $W_{\mathrm{fs}} = \mathrm{span}\{\hat{s}_1, \dots, \hat{s}_{M_{\mathrm{fs}}}\} \subseteq \mathbb{Q}(i)^{2^n}$ on $\mathbb{F}_2^n$ of dimension $M_{\mathrm{fs}} \le 2r - 1$ and satisfies
   $$e^{\min}(W_{\mathrm{fs}}, \tilde{t}) \le a_{\max}(W_{\mathrm{fs}}) \le M_{\mathrm{fs}}\log_2 M_{\mathrm{fs}} - (M_{\mathrm{fs}} - 2) \le (2r - 1)\log_2(2r - 1) - (2r - 3).$$
3. **(Exact Multilinear Valuation Identity on $H_u^{\otimes n} D_B t$):** For every $t \in R^{2^n}$, $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, and $S \subseteq [n]$, the multilinear coefficient $a_S(\tilde{t}) = [y^S](H_u^{\otimes n} D_B t)(y)$ on $\{0, 1\}^n$ is given by
   $$a_S(\tilde{t}) = (-2)^{|S|} \sum_{x \supseteq S} i^{x^T B x} t(x), \qquad v_\varpi(a_S(\tilde{t})) \ge 2|S|.$$

## Description

Connects the Diagonal-Clifford Simultaneous Full-Support Reduction [[S2322]] to the single-flat 2-adic lattice programme ([[S0100]], [[S0420]], [[S2107]]) and the full-support degree/granularity framework ([[S1481]], [[S1485]]).
- Part (1) shows that up to a factor of at most $2$, the unrestricted stabilizer rank $\chi(\psi)$ equals the minimum full-support quadratic-phase rank $\chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi)$ over canonical quadratic phase modulations $D_B$.
- Part (2) shows that for any $t \in R^{2^n}$ of rank $r$ (such as a $0/1$ target or Dicke layer indicator $\mathbf{1}_{\Lambda_k}$), applying $H_u^{\otimes n} D_B$ eliminates all multi-flat geometry and embeds $\tilde{t} = H_u^{\otimes n} D_B t \in L_{W_{\mathrm{fs}}}$ into a single-flat space $W_{\mathrm{fs}}$ on $\mathbb{F}_2^n$ of dimension $\le 2r - 1$, where [[S0420]] gives an unconditional full-support depth bound $(2r-1)\log_2(2r-1) - (2r-3)$ and [[S2107]] (if true) gives $e^{\min}(W_{\mathrm{fs}}, \tilde{t}) \le 2\lceil\log_2(2r-1)\rceil$.
- Part (3) explains why [[S1481]] ($\deg_{\mathbb{F}_2}(g \bmod \varpi) \le D$) cannot be directly combined with Part (2) to force $D \ge \deg_{\mathbb{F}_2}(t)$: expanding $(-1)^{y \cdot x} = \prod_{\ell=1}^n (1 - 2x_\ell y_\ell)$ brings a factor of $(-2)^{|S|}$ (valuation $2|S| \ge |S|$) to every multilinear monomial $y^S$ of $\tilde{t}(y)$, while inverting $H_u^{\otimes n} D_B$ via $t = 2^{-n} D_B^\dagger H_u^{\otimes n} \tilde{t}$ shifts $\varpi$-adic valuations by up to $n$ ([[S0684]]).

## Evidence

- Proved in `attacks/round31-argon/02-diagonal-clifford-full-support.md` Sections 2.1–2.3 (Theorem 2.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N65.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 02.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N65.md`): Wrong. Clause 1 says every $\psi$. At $\psi=0$, $\chi(0)=0$ but the left side is at least $1/2$. Degenerate: the proof needs $k\ge1$. One-word fix; everything else holds. |
- 2026-10-31 Clause 1 fails only at $\psi=0$ (referee N65); S4260 is the same text for nonzero $\psi$; see attacks/round36-referee/Y10-report.md.
