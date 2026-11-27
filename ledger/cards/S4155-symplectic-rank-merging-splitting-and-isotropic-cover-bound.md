---
id: S4155
aliases: [S4155]
kind: theorem
title: Merged-code bound, Lagrangian splitting and isotropic cover count on equal-depth deep intersections
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2524, S2860, S4154, S4261]
assumes: []
concludes: []
related: [S2865, S2864, S3906]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round36-referee/referee-N13.md]
referees: [attacks/round37-referee/referee-R33.md]
superseded_by:
tags: [round36, symplectic-rank, code-merging, lagrangian-subflat, isotropic-dimension-drop, dicke-state, fixed-k]
lean:
statement_sha: b75d7350a2950623
---

## Statement

In the setting of `S4152`, let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces with $A_{12} = A_{l_1} \cap A_{l_2} \ne \emptyset$ of dimension $d_{12}$ and relative symplectic rank $2r_{12}$, let $c_j := \mathrm{codim}_{A_{l_j}}(A_{12})$, and fix an integer $R_0 \ge 1$.
1. **(Merged code.)** If $r_{12} \le R_0$, the merged stabilizer code $\mathcal{C}(s_{l_1}, s_{l_2})$ has dimension at most $2^{c_1 + c_2 + 2R_0 + 3}$.
2. **(Splitting.)** Let $2r'$ be the rank of $B_{\beta_{12}}$ on all of $W_{12}$. Then $r' = r_{12}$ if $\ell_{12}$ is constant on $A_{12}$, and $r' \in \{r_{12}, r_{12} + 1\}$ otherwise. And $A_{12}$ partitions into $2^{r'}$ disjoint affine subflats of dimension $d_{12} - r'$, on each of which $\beta_{12}$ is affine-linear.
3. **(Isotropic cover count.)** Suppose $r_{12} \ge 1$, and let $S_{12}$, $m$ be as in `S4154`, under the hypotheses on $d_{12}$ there. If at least half of $S_{12}$ is covered by flats $A_{123}$ of the kind in `S4154`(1) with $l_3 \in H_{=E-1} \cup H_{=E-2}$, then $m \ge 2^{r_{12} - 3}$. In particular this cannot happen when $r_{12} > R_0 \ge \lceil\log_2 M\rceil + 3$.

## Description

Successor of refuted S2865. The sealed card is a trichotomy, "at least one of Regimes I, II, III holds". The disjunction is false, and nothing here restates it. Two counterexamples in `attacks/round36-referee/referee-N13.md`.

- Not exhaustive: $k = 3$, $n = 64$, $R_0 = 1$, all deep pieces at depth 3, $r_{12} = 2 > R_0$. No piece has depth $E - 1$ or $E - 2$, so Regimes II and III are void, and Regime I needs $r_{12} \le R_0$.
- Regime I's partition fails: $\psi_1 = (-1)^{x_1 x_2}$, $\tau_2 = \psi_1 i^{x_1}$ give $\ell_{12} = x_1$, $\beta_{12} = x_1 x_2$, $r_{12} = 0$, and $\beta_{12}$ is affine only on fibres of $\ell_{12}$, since S2524(1) uses the rank on $W_{12}$.

What stands is the three conditional statements above. Regime III is not kept: it rests on S2863(2), whose 4-tuple is unproved (see S4154), and it needs $r_{12} \ge \lceil\log_2 m\rceil + 4$, which the route's proof does not supply for every $r_{12} > R_0$. The reduction of Regime I to S2864 on each subflat is dropped as a remark with no proof.

The threshold $T_* = a_2 - 1 + \lceil 5k/2 \rceil$ is dropped: the symbol $a_2$ is undefined in S2865 (S3906 reads it as $a_N$), and only the hypotheses of S4154 are used. Any $T_* \ge k$ works.

Proof. (1) S2860(1) gives $\tilde{r}_{12} \le 2r_{12} + 2 \le 2R_0 + 2$, and S2340(2) gives $\dim \mathcal{C}(s_{l_1}, s_{l_2}) = 2^{\mathbf{1}_{\langle s_{l_1} | s_{l_2} \rangle = 0} + c_1 + c_2 + \tilde{r}_{12}}$. (2) $W_{12}^0$ is $W_{12}$ or a hyperplane of it, and restricting an alternating form to a hyperplane lowers its rank by $0$ or $2$. Apply S2524(1) to the flat $A_{12}$ with quadratic part $\beta_{12}$ and $q_* = 0$: that clause is Dickson's normal form of a quadratic on a flat. (3) The covering flats are distinct third pieces of $H_{=E-1} \cup H_{=E-2}$ up to repeats, so $m \ge |\mathcal{F}_{\mathrm{iso}}| \ge 2^{r_{12} - 3}$ by S4154(1). If $r_{12} > R_0 \ge \lceil\log_2 M\rceil + 3$ then $2^{r_{12} - 3} > M \ge m$.

`uses`: everything else on S2865 is not needed for these three clauses. S4061 and S2341 were never invoked.

## Evidence

Route 29 Theorem 5.2 and Proposition 5.1. Clauses that stand: `attacks/round36-referee/referee-N13.md`, sections 2 and 4.

## History

- 2026-10-30 created in round 36 by agent Z8 as the successor of S2865.
- 2026-10-30 Created as successor of S2865: three conditional clauses, no disjunction; attacks/round36-referee/Z8-report.md.
- 2026-10-31 Clause 1 uses the merged-code dimension, which stands in S4261(2); see attacks/round36-referee/Y10-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R33.md`): Correct. $\tilde r_{12}\le2r_{12}+2$ with S4261(2) gives clause 1. Hyperplane rank drop and Dickson give clause 2. Clause 3 is S4154(1) with $|\mathcal F_{\mathrm{iso}}|\le m\le M$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
