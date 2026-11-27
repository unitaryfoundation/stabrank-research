---
id: S2163
aliases: [S2163]
kind: theorem
title: Functorial Mobius decoupling on affine-phase-cell closure V^acell up to mu = 7
status: refereed
priority: archived
date: 2026-04-14
round: attacks/round30-structure
uses: [S0100, S0425, S0544, S0710, S2100, S2101, S2162]
assumes: []
concludes: []
related: [S1908, S2161, S2220, S2221]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md]
referees: [attacks/round30-structure/28-referee25-general-mu-cells.md, attacks/round36-referee/referee-N50.md]
superseded_by:
tags: [cell-closure, affine-phase-cell, Mobius-inversion, log-depth, S1908]
statement_sha: ed8bea2d4bf7853e
---

## Statement

Let $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ be any finite family of unit-entry stabilizer states with $\tau_l(x) = \kappa_l i^{\lambda_l(x)} (-1)^{q_l(x)}$ ($\kappa_l \in \mu_4$, $\lambda_l : A_l \to \mathbb{F}_2$ affine, $q_l : A_l \to \mathbb{F}_2$ quadratic), overlap multiplicity $\mu = \mu_B$, and $N = |\{A_T \ne \emptyset : \emptyset \ne T \subseteq [M]\}|$. For each nonempty $T \subseteq [M]$ and $a \in \mathbb{F}_2^T$, let $A_{T, a} = A_T \cap \bigcap_{l \in T}\{x \in A_l : \lambda_l(x) = a_l\}$, $\Omega_{T, a} = \Omega_T \cap A_{T, a}$, and define the **affine-phase-cell closure**
$$B^{\mathrm{acell}} = \big\{\sigma_{l, T, a} := (-1)^{q_l}\mathbf{1}_{A_{T, a}} : \emptyset \ne T \subseteq [M],\ l \in T,\ a \in \mathbb{F}_2^T,\ A_{T, a} \ne \emptyset\big\}, \qquad V^{\mathrm{acell}} = \mathrm{span}_K(B^{\mathrm{acell}}).$$
Then $V \subseteq V^{\mathrm{cell}} \subseteq V^{\mathrm{acell}}$, $|B^{\mathrm{acell}}| \le \mu 2^\mu N$ (independent of $n$), and:
1. $e(V, B^{\mathrm{acell}}) = \max_{(T, a)\ \mathrm{realised}} \epsilon_{T, a}^{\mathbb{R}}(V) \le \max_{(T, a)\ \mathrm{realised}} \epsilon_{T, a}^{\mathbb{R}} \le s_{\mathbb{R}}(\mu)$, where $\epsilon_{T, a}^{\mathbb{R}} = v_\varpi(d_{\rho_{T, a}}(N_{T, a}^{\mathbb{R}}))$ for the real $\{\pm 1\}$-matrix $N_{T, a}^{\mathbb{R}} = ((-1)^{q_l(x)})_{x \in \Omega_{T, a}, l \in T}$.
2. $r(V, V^{\mathrm{acell}}) \le \max\big(\max_{(T, a)\ \text{non-flat}} \epsilon_{T, a}^{\mathbb{R}},\ \max_{(T, a)\ \text{flat}} a_{\max}(V_{T, a}^{\mathbb{R}})\big)$.
3. Consequently, for **every** stabilizer basis $B$ of multiplicity $\mu$ (with arbitrary $\mu_4$ phases):
   $$\varpi^{2\lceil\log_2 \mu\rceil} L_V \subseteq L_{B^{\mathrm{acell}}} \quad (\forall \mu \le 6), \qquad \text{and} \qquad \varpi^{2\lceil\log_2 \mu\rceil} L_V \subseteq L_S(V^{\mathrm{acell}}) \quad (\forall \mu \le 7).$$

## Description

Eliminates the gap between general $\mu_4$-phase and real-phase cell closures at an $n$-free blowup factor $\le 2^\mu$. Because the affine $\mathbb{Z}_4$-linear phase assignment $b = (\lambda_l(x))_{l \in T(x)}$ is functorial under subset restriction ($(b|_T)|_{T'} = b|_{T'}$ for $T' \subseteq T \subseteq T(x)$), Boolean Möbius inversion on the poset of pairs $(T, b|_T)$ decouples the global basis-relative exponent of $B^{\mathrm{acell}}$ into purely real local matrices $N_{T, a}^{\mathbb{R}}$. Combining this with $s_{\mathbb{R}}(\mu) \le 2\lceil\log_2 \mu\rceil$ for $\mu \le 6$ (`S0425`, `S0544`) and the real $M = 7$ single-flat theorem (`S2162`) proves the $2\lceil\log_2 \mu\rceil$ ceiling on $V^{\mathrm{acell}}$ for all general $\mu_4$ stabilizer bases up to $\mu = 7$.

## Evidence

- Proved in `attacks/round30-structure/25-single-flat-thin-cells.md` (Theorem 2.1 and Theorem 1.9(3)); see also `attacks/round30-structure/22-cell-closure.md` (Theorem 3.1).

## History

- 2026-04-14 created in round 30 by agent 4 (route 25).
- 2026-10-15 refereed Correct by round 30 route 28 (attacks/round30-structure/28-referee25-general-mu-cells.md Section 1): proof and computational verification audited; extended to arbitrary subflat punctures in S2220 and real M=8 / mu <= 8 in S2221. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Minor. Moebius decoupling both ways, flat splitting and $\mu=7$ all check. $N$ must count index sets $T$, and $\epsilon^{\mathbb R}_{T,a}(V)$, flat, $V^{\mathbb R}_{T,a}$ are defined only by analogy. |
- 2026-10-31 Per attacks/round36-referee/referee-N50.md, S0741 is never invoked and S2103 is not needed, since route Theorem 2.1 reproves its $\mu\le6$ content directly.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
