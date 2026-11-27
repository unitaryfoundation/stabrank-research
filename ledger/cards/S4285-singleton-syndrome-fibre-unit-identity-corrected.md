---
id: S4285
aliases: [S4285]
kind: proposition
title: Singleton syndrome-fibre unit identity on k-subsets in the Walsh Dicke decomposition, unit identity corrected
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S3502, S3504, S3506]
assumes: []
concludes: []
related: [S3514, S3513, S0420, S2323, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md, attacks/round36-referee/referee-N110.md]
referees: [attacks/round36-referee/referee-N119.md]
superseded_by:
tags: [Dicke, walsh-hadamard, 2-adic, multilinear-polynomial, full-support, successor]
lean:
statement_sha: f9187414e0757153
---

## Statement

Let $\alpha F_{B,k}(z)=\sum_{j=1}^{M'}\beta_j\hat\tau_j(z)$ be any cleared $\mathbb Z[i]$-linear full-support decomposition on $\mathbb F_2^n$ ($\alpha,\beta_j\in\mathbb Z[i]$, $\min_jv_\varpi(\beta_j)=0$, $\hat\tau_j(z)=i^{\phi_j(z)}$ with bilinear form $M^{(j)}\in\mathrm{Sym}_n(\mathbb F_2)$). Then for every $k$-subset $S\in\binom{[n]}k$:

1. Applying the projector $\Pi_S^{(-)}$ of [[S3504]] isolates the singleton Dicke slice $\{x\in\Lambda_k:x_S=\mathbf 1_S\}=\{\mathbf 1_S\}$: for every $z\in\mathbb F_2^n$,
   $$\alpha\,i^{q_B(\mathbf 1_S)}(-1)^{z_S\cdot\mathbf 1_S}=\sum_{j=1}^{M'}\beta_j\big(\Pi_S^{(-)}\hat\tau_j\big)(z).$$
2. Multiplying by $(-2)^k=i^k\varpi^{2k}$ at $z=0$ yields the exact $\mathbb Z[i]$-integer equation
   $$\alpha\,(-2)^ki^{q_B(\mathbf 1_S)}=\sum_{j=1}^{M'}\beta_j\big([z^S]\hat\tau_j\big),$$
   where the left-hand side has exact $\varpi$-adic valuation $v_\varpi(\alpha)+2k$ and each non-zero summand on the right-hand side has exact $\varpi$-adic valuation $v_\varpi(\beta_j)+2k-\mathrm{rk}_{\mathbb F_2}(M^{(j)}_{S,S})$.

## Description

Corrected form of [[S3514]] (referee N110: Minor, literal "no"). The sealed parenthesis $(-2)^k=i^{2k}\varpi^{2k}$ is false unless $4\mid k$: at $k=1$ it reads $-2=-2i$. Since $\varpi^2=2i$, the true identity is $(-2)^k=i^k\varpi^{2k}$. Nothing depended on it: taking $[z^S]$ of the relation and using [[S3502]](2) gives the display, and $v_\varpi(-2)=2$ is all the valuation claim needs. Both displays and both valuations are unchanged.

The sealed "or equivalently S3513 with $G=E_S$" is dropped: the proof does not need [[S3513]], and $E_S$ was undefined. The quantifier "every $z_{\bar S}$" now reads "every $z$", as in [[S3504]](2).

Proof: [[S3504]](2) and [[S3502]](2) give the displays, and [[S3506]] gives the valuation of each non-zero $[z^S]\hat\tau_j$. The identity defining the bilinear form forces $\phi_j(0)=0$, so S3506 applies. If $\alpha=0$ the valuation clause reads $\infty=\infty$.

## Evidence

- `attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md`, Theorem 6.1.
- `attacks/round36-referee/referee-N110.md`, notes on S3514.

## History

- 2026-10-31 created in round 36 by agent Y12 as the corrected form of S3514 (`attacks/round36-referee/Y12-report.md`).
- 2026-10-31 Round 36: corrected form of S3514; see attacks/round36-referee/Y12-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N119.md`): Correct. S3504(2) and $[z^S]=(-2)^k\Pi_S^{(-)}|_{z=0}$; $i^k\varpi^{2k}=(-2)^k$ verified; S3506 applies since the bilinear identity forces $\phi_j(0)=0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
