---
id: S4377
aliases: [S4377]
kind: lemma
title: A pair of phases with character ratio needs no bound on its own coefficients
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100]
assumes: []
concludes: []
related: [S3786, S2465, S4374]
proofs: [attacks/round38-prove/P06-note.md#s2465]
referees: [attacks/round38-prove/referee-Q12.md]
superseded_by:
tags: [round38, single-flat, hyperplane-split, rays]
lean:
statement_sha: 6082c7dce9ff6189
---

## Statement

Let $\tau_1,\dots,\tau_M$ be independent Clifford phases on an affine flat $A$, $a\ne b$, and $\tau_b=\zeta(-1)^\mu\tau_a$ with $\zeta\in\mu_4$ and $\mu$ a non-constant affine form. Let $e\ge0$ be such that $\varpi^ec_l\in R$ for every $t=\sum_lc_l\tau_l\in L_V$ and every $l\ne a,b$. Then $a_{\max}(V)\le e$.

## Description

Sharper form of the last step of S3786, with no independence hypothesis on a hyperplane. By S4374(2), a dual vector whose unit support is $\{a,b\}$ forces this shape of the pair, and then that vector's own depth does not matter.

Proof: with $H_j=\{\mu=j\}$ the states $\phi_j=\tau_a\mathbf 1_{H_j}$ lie in $\Sigma(V)$, since $\tau_a=\phi_0+\phi_1$ and $\tau_b=\zeta(\phi_0-\phi_1)$. For $t\in L_V$, $\varpi^e(c_a\tau_a+c_b\tau_b)=\varpi^et-\sum_{l\ne a,b}\varpi^ec_l\tau_l$ is integral and equals $g_0\phi_0+g_1\phi_1$. As $\phi_j$ has unit entries on the non-empty $H_j$, $g_0,g_1\in R$. So $\varpi^et\in L_S(V)$.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S2465.

## History

- 2026-10-31 created in round 38 by agent P06.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q12.md`): Correct. $\phi_0,\phi_1\in\Sigma(V)$ with disjoint non-empty supports; $h=g_0\phi_0+g_1\phi_1$ integral forces $g_j\in R$. Checked at $M=2$, $e=0$. |
- 2026-10-31 Created in round 38: a character pair needs no bound on its own coefficients; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
