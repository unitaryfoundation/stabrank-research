---
id: S2505
aliases: [S2505]
kind: theorem
title: "2-Cell / 3-Cell Holonomy Step Dichotomy: trivial holonomy pins k while non-trivial holonomy halves"
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2204, S4190]
assumes: []
concludes: []
related: [S0925, S2126, S2201, S2205, S2206, S2506, S2507]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round36-referee/referee-N69.md]
superseded_by:
tags: [cycle-holonomy, three-way-cell, two-way-cell, halving-recursion, depth-step, zero-one-target, round31]
statement_sha: fa5daf3b1f470f46
---

## Statement

Let $t = \sum_{l=1}^M c_l s_l \in V \cap \{0,1\}^{2^n}$, and let $T = \{i, j, k\} \in \mathcal{T}$ be a realised rank-1 3-cell ($e_i = e_j > e_k$, $\tau_i/\tau_j|_{\Omega_T} \equiv \zeta_{ij} \in \mu_4$, $\tau_k/\tau_j|_{\Omega_T} \equiv \zeta_{kj} \in \mu_4$) satisfying (`S2503`(1))
$$c_i \zeta_{ij} + c_j + c_k \zeta_{kj} = \eta_{ijk} \in \{0\} \cup \mu_4.$$
Suppose $i$ and $j$ are also connected by a path $P = (l_0 = i, l_1, \dots, l_s = j)$ ($s \ge 1$) of realised rank-1 2-way cells $e_m = \{l_{m-1}, l_m\} \in \mathcal{T}$ ($\tau_{l_{m-1}}/\tau_{l_m}|_{\Omega_{e_m}} \equiv \omega_m \in \mu_4$), so that parallel transport along $P$ (`S2204`) gives
$$c_i \zeta'_P + c_j = \eta'_P \in R, \qquad \zeta'_P := (-1)^{s-1} \prod_{m=1}^s \omega_m \in \mu_4.$$
Define the **2-cell/3-cell loop holonomy** $\mathrm{Hol}(P, T) := \zeta_{ij}^{-1} \zeta'_P \in \mu_4$. Then:

1. **(Trivial holonomy $\mathrm{Hol}(P, T) = +1$, i.e. $\zeta'_P = \zeta_{ij}$, pins $k$ at depth $0$):**
   Subtracting the two relations eliminates $c_i$ and $c_j$ completely:
   $$c_k \zeta_{kj} = \eta_{ijk} - \eta'_P \in R \implies e_k = -v_\varpi(c_k) \le 0 \quad (c_k \in R).$$
2. **(Non-trivial holonomy $\mathrm{Hol}(P, T) \ne 1$, i.e. $\zeta'_P \ne \zeta_{ij}$, forces a depth step $\le 2$):**
   Subtracting the two relations gives $(\zeta_{ij} - \zeta'_P) c_i = -c_k \zeta_{kj} + \eta_{ijk} - \eta'_P$. Consequently:
   - **(2a) Opposite-phase holonomy ($\mathrm{Hol}(P, T) = -1$, $\zeta'_P = -\zeta_{ij}$):**
     $$c_i = \frac{\zeta_{ij}^{-1}}{2}\big(-c_k \zeta_{kj} + \eta_{ijk} - \eta'_P\big), \qquad c_j = \frac{1}{2}\big(-c_k \zeta_{kj} + \eta_{ijk} + \eta'_P\big),$$
     so $e_i = e_j = e_k + 2$ whenever $e_k \ge 1$ (and $e_i = e_j \le 2$ if $e_k \le 0$).
   - **(2b) Orthogonal-phase holonomy ($\mathrm{Hol}(P, T) = \pm i$, $\zeta'_P = \pm i \zeta_{ij}$):**
     $$c_i = \frac{\zeta_{ij}^{-1}}{1 \mp i}\big(-c_k \zeta_{kj} + \eta_{ijk} - \eta'_P\big),$$
     so $e_i = e_j = e_k + 1$ whenever $e_k \ge 1$ (and $e_i = e_j \le 1$ if $e_k \le 0$).

## Description

Theorem 3.1 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Explains the exact holonomy mechanism by which 3-cells and 2-cells interact to generate 2-adic depth steps: a rank-1 3-cell $\Omega_{\{i,j,k\}}$ combined with a rank-1 2-cell path $P$ between $i$ and $j$ forms a 2-cell/3-cell loop whose holonomy $\mathrm{Hol}(P, T) = \zeta_{ij}^{-1}\zeta'_P \in \mu_4$ either kills depth on $k$ ($\mathrm{Hol} = +1$) or divides $c_k$ by $2$ ($\mathrm{Hol} = -1$, step $+2$) or $1 \mp i$ ($\mathrm{Hol} = \pm i$, step $+1$).

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §3.1 (Theorem 3.1).

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: proof is S2122(1) and S2204 only; S2503 to S3815.
- 2026-10-30 The proof is S4190(1) and S2204. The Regime I equation is a hypothesis, so S3815 is not invoked. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N69.md`): Correct. Every formula and depth claim of (1), (2a), (2b) rechecked from the transport relation and the 3-cell relation; nothing beyond S4190(1) is needed. |
- 2026-10-31 Per attacks/round36-referee/referee-N69.md, these five are never invoked; S0100 and S4190 carry the proof.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
