---
id: S3688
aliases: [S3688]
kind: lemma
title: Realization lemma for deep patterns off the layer
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240]
assumes: []
concludes: []
related: [S2400, S3341, S3342, S3344, S3689]
proofs: [attacks/round35-repair/succ-05a-note.md#sharp]
referees: [attacks/round36-referee/referee-N77.md]
superseded_by:
tags: [gaussian-integers, overlap-stratification, valuation-stratification, counterexample-construction]
lean:
statement_sha: e939686c2aa7f237
---

## Statement

Fix $n \ge k$, $T_* \ge k$, $e_{\mathrm{sh}} \ge 0$. Let $D$ be a finite family of pieces $(c_l, \tau_l, A_l)$ with $A_l \subseteq \mathbb{F}_2^n$ a flat of dimension $> T_*$, $\tau_l : A_l \to \mu_4$ a stabilizer phase, and $v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1$. Suppose $f := \sum_{l \in D} c_l \tau_l \mathbf{1}_{A_l}$ takes values in $\varpi^{-e_{\mathrm{sh}}} R$ and is constant on each block of a partition of $\mathbb{F}_2^n$ into flats of dimension $> T_*$. Then there is a decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ containing the pieces of $D$, in the setting of [[S2240]], with $H_{\mathrm{deep}} = D$ and $U_{\le T_*} = \Lambda_k$. In particular every $x \notin \Lambda_k$ has $x \notin U_{\le T_*}$ and $T_{\mathrm{deep}}(x) = \{l \in D : x \in A_l\}$.

## Description

Proof: add the blocks $B$ with $f|_B \ne 0$ as constant-phase pieces with coefficient $-f|_B \in \varpi^{-e_{\mathrm{sh}}} R$ (shallow, high), and add a singleton of coefficient $1$ at each point of $\Lambda_k$ (low, since $0 \le T_*$). The sum is $\mathbf{1}_{\Lambda_k}$ at every point.

Consequence: off $\Lambda_k$, the balance of S2240(1) is the only constraint on a deep pattern, whenever the deep sum is piecewise constant on high flats. So a local phase pattern that passes the balance at the given depth is a counterexample to any universal cell statement that forbids it. This turns the review's local patterns for S3341, S3342, S3344 into true decompositions.

It also shows the route's alternative hypothesis "or on $A \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$" fails in general: there S2240(1) gives $t_{\mathrm{deep}}(x) = -t_{\mathrm{sh}}^H(x)$, which need not vanish.

The decompositions are far from minimal: the point is that the cards quantify over all decompositions. A statement that needs minimality, or a bound on $M$, must say so.

## Evidence

Note section 5.

## History

- 2026-10-30 created in round 35 by agent succ-05a.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N77.md`): Correct. Explicit identity sums to $\mathbf{1}_{\Lambda_k}$ pointwise; blocks are high and shallow, singletons low, so $H_{\mathrm{deep}} = D$ and $U_{\le T_*} = \Lambda_k$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
