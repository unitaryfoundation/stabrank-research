---
id: S1481
aliases: [S1481]
kind: proposition
title: exact F2-degree of a 0/1 vector is at most depth plus the largest codimension of a term; at most depth for full-support terms
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001]
related: [S0346, S1346, S1427, S1482, S1484, S1485]
proofs: [attacks/round29-depth/44-approx-degree.md]
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by:
tags: [exact, 2-adic, degree, depth, targets, round29]
lean:
statement_sha: 2816e7db94c18589
---

## Statement

Let $f:\mathbb F_2^n\to\{0,1\}$ be written $f=\sum_{i\le r}c_is_i$ with $c_i\in\mathbb Q(i)$, $s_i=\mathbf 1_{A_i}\tau_i$ primitive stabilizer states ($\tau_i$ a $\mu_4$-valued Clifford phase on the flat $A_i$), $D=\max(0,-\min_iv_\pi(c_i))$, $\pi=1+i$, and $\kappa=\max_i\mathrm{codim}A_i$. Then the $\mathbb F_2$-degree of $f$ is at most $D+\kappa$. In particular, if every $A_i=\mathbb F_2^n$, then $\deg_{\mathbb F_2}f\le D$.

## Description

Proof: multilinear expansion on $\{0,1\}^n$. In free coordinates of $A_i$, $\tau_i=\prod_k(1+(i^{a_k}-1)x_k)\prod_{j<k}(1-2x_jx_k)$, so the coefficient of $x^T$ has $v_\pi\ge|T|$; $\mathbf 1_{A_i}$ is a product of $\mathrm{codim}A_i$ factors $\lambda$ or $1-\lambda$ with $\lambda=\sum_{\emptyset\ne V\subseteq U}(-2)^{|V|-1}x^V$ an integer parity, giving $v_\pi\ge|T|-\mathrm{codim}A_i$. So the integer Moebius coefficients $a_T$ of $f$ have $v_\pi(a_T)\ge|T|-D-\kappa$, and an integer with $v_\pi\ge1$ is even. Tight for flats ($D=0$), $\mathbf 1_A\mathbf 1_{\{q=0\}}$ ($D=2$) and $\mathbf 1_{\{q_1=\dots=q_m=0\}}$ ($\kappa=0$, $D=2m$). For exact degree this is exponentially better in $D$ than the $2^{\lfloor D/2\rfloor}(\kappa+2)$ of [[S0346]] item 3 used in [[S1346]]; it does not localise to approximate degree (route 44 Remark 3.5, Question [[S1484]]). With [[S1482]]: every decomposition of MOD$_3$ has $D+\kappa\ge n-1$. The proof gives more (route 45): the inequality $v_\pi(a_T)\ge|T|-D-\kappa$ on the multilinear coefficients holds for every $\mathbb Q(i)$-combination, so for every integer-valued $f$ (e.g. the integral targets of two-strand chains) $\deg_{\mathbb F_2}(f\bmod2)\le D+\kappa$. Also tight on the sieve pair $t_{4,1}=\frac12\mathbf 1_O(1+(-1)^{e_2})$ of [[S0403]] ($D=2$, $\kappa=1$, $\mathbf 1_S=e_1+e_3$ of degree $3$).

## Evidence

`attacks/round29-depth/44-approx-degree.md` Proposition 3.1.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 refereed Correct by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section S1481): normal form, phase factor ($v\ge|T|$), flat factor ($v\ge|T_1|-c$) and the integrality step re-derived; machine checks `scripts/r29_45_val.py` A (all 36720 four-qubit states: $v_\pi([x^T]s)\ge|T|-\mathrm{codim}$, no violation), B (800 random $\mathbb Q(i)$-combinations on 5, 6 qubits, no violation), C (sieve pairs $n=5..8$ degree $3=D+\kappa$, quadric products degree $2m=D$). `uses`: S0346 moved to `related` (only compared, not used). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
