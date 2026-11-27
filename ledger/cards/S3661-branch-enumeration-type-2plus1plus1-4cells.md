---
id: S3661
aliases: [S3661]
kind: lemma
title: Branch enumeration and multiplicity cap on Type 2+1+1 deep 4-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S2680, S3660]
assumes: []
concludes: []
related: [S3320, S3321, S3082]
proofs: [attacks/round35-repair/succ-04-note.md#sec-1]
referees: [attacks/round36-referee/referee-N21.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus1plus1, branch-count]
lean:
statement_sha: 4e68055f75d4d814
---

## Statement

In the setting of S3660 let $\delta_{13} := e_1 - e_3$, $\delta_{34} := e_3 - e_4$, and let $\mathcal{B}(T) \subseteq \mu_4^2$ be the set of $(\zeta, \eta)$ with $\Omega_{T,(\zeta,\eta)}^\circ \ne \emptyset$. For $(\zeta, \eta) \in \mathcal{B}(T)$:

1. $\zeta = -1$ if $\delta_{13} \ge 3$, $\zeta = +1$ if $\delta_{13} = 2$, and $\zeta \in \{+i, -i\}$ if $\delta_{13} = 1$.
2. Let $\eta^*(\zeta) \in \mu_4$ be defined by $\varpi^{e_3}(c_{l_1} + \zeta c_{l_2}) \equiv -\eta^*(\zeta) \pmod{\varpi^3 R}$. Then $\eta = \eta^*(\zeta)$ if $\delta_{34} \ge 3$, $\eta = -\eta^*(\zeta)$ if $\delta_{34} = 2$, and $\eta \in \{+i\eta^*(\zeta), -i\eta^*(\zeta)\}$ if $\delta_{34} = 1$.

In particular $|\mathcal{B}(T)| \le 2^{[\delta_{13} = 1] + [\delta_{34} = 1]}$.

## Description

Successor of the last clause of S3320, whose count ($B_T \le 4$, $B_T \le 2$ unless $e_1 - e_3 = 1$, $B_T = 4$ only at $\delta_{13} = \delta_{34} = 1$) is true but was tied to a mis-stated branch system. Note the secondary lower branches differ by $-1$ among themselves ($\pm i\eta^*$), not by $i$: S3320 and S3326 write $\eta_{(b_1,2)} = i\eta_{(b_1,1)}$, which no pair of realized branches of one cell satisfies.

Proof: S3660 gives $v_\varpi(c_{l_1} + \zeta c_{l_2}) = -e_3$ and $v_\varpi(\tilde{c}_{123}) = -e_4$ on a realized branch. Normalization gives the depth of $c_{l_1} + \zeta c_{l_2}$ as $e_1 - 1$, $e_1 - 2$, or at most $e_1 - 3$ for $\zeta = \pm i, +1, -1$. And $\varpi^{e_3}\tilde{c}_{123} \equiv 1 - \overline{\eta}\eta^* \pmod{\varpi^3 R}$ has valuation $\ge 3$, exactly $2$, exactly $1$ for $\overline{\eta}\eta^* = 1, -1, \pm i$.

The route's section 1.2 reaches the same list, but with a conjugate in (1.4) and an unnecessary "unit alignment" alternative at $\delta_{34} = 2$; both are removed here.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 1.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3320 (branch count).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N21.md`): Correct. Depths $e_1 - 1$, $e_1 - 2$, at most $e_1 - 3$ fix $\zeta$; $\varpi^{e_3}\tilde{c}_{123} \equiv 1 - \overline{\eta}\eta^*$ with valuation $\delta_{34}$ fixes $\eta$; the cap is the product. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
