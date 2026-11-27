---
id: S3700
aliases: [S3700]
kind: theorem
title: Two-step equal-depth phantom-subflat immunity with the exact condition on the coefficient difference
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S3970]
assumes: []
concludes: []
related: [S3384, S3701, S3702, S2880]
proofs: [attacks/round35-repair/succ-07-note.md#sec-1, attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md#thm-51]
referees: [attacks/round36-referee/referee-N103.md]
superseded_by:
tags: [round35, Dicke, phantom-immunity, unit-modulus-indicator, 2-step-extension]
lean:
statement_sha: e6105b493fcbd7e3
---

## Statement

In the setting of [[S3970]], let $T \subseteq H$ and $T' \supsetneq T$ with $A_{T'} \ne \emptyset$ and $g_{T'}^H \equiv 0$ on $A_{T'}$, where $S := T' \setminus T = \{l'_1, l'_2\} \subseteq H_{\mathrm{deep}}$ and $c_{l'_j} = \varpi^{-e}(1 + \varpi^3 r_j)$ ([[S2342]]) with the same $e \ge 3$. For $x \in A_{T'}$ put $\omega(x) := \overline{\tau_{l'_1}(x)}\tau_{l'_2}(x)$. Then $v_\varpi(g_S^H(x)) = 2 - e$ if $\omega(x) = 1$, $v_\varpi(g_S^H(x)) = 1 - e$ if $\omega(x) = \pm i$, and $g_S^H(x) = (c_{l'_1} - c_{l'_2})\tau_{l'_1}(x)$ if $\omega(x) = -1$. Consequently
$$P_T^{\in \mu_4}\big|_{A_{T'}} \equiv 0 \ \text{ whenever } c_{l'_1} - c_{l'_2} \notin \mu_4, \qquad P_T^{\in R^\times}\big|_{A_{T'}} \equiv 0 \ \text{ whenever } v_\varpi(r_1 - r_2) \ne e - 3,$$
the last condition being equivalent to $v_\varpi(c_{l'_1} - c_{l'_2}) \ne 0$ and holding in particular when $c_{l'_1} = c_{l'_2}$.

## Description

Successor of the second bullet of S3384(1). The valuations and the two displayed sufficient conditions of S3384(1) were right; its "in particular" list was not. The clause "$e' \ge 4$ and $r'_1 \equiv r'_2 \pmod{\varpi}$" is false at every $e' \ge 4$, because $v_\varpi(c_{l'_1} - c_{l'_2}) = 3 - e + v_\varpi(r_1 - r_2)$ vanishes at $v_\varpi(r_1 - r_2) = e - 3$. The clause "same connected component of $\widehat{\Gamma}_2^{\mathrm{deep}}$" is also false: S2880(1) gives only $c_{l'_1} - c_{l'_2} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$, and instance E4 of the note has $c_{l'_1} - c_{l'_2} = 1$ on an edge of that graph. Both clauses are dropped; the exact condition replaces them. The case $e'_1 > e'_2$ of S3384(1) is S3164(2)(c) and needs no successor. At $e = 2$ the conclusion fails, since $\omega = 1$ gives a unit.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 1; the valuation computation is the first paragraph of the proof of route 07 Theorem 5.1. Counterexamples to the dropped clauses: note Section 0, instances E3, E4, inside genuine decompositions by Lemma 0.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: replace S3160, S3164 by S3970.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: setting now S3970, which holds the same $H$, $g_T^H$ and indicators as S3164.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N103.md`): Correct. The three valuations follow from $1+\omega$ having valuation $2$, $1$ below $\varpi^3$; $g_T^H=-g_S^H$ on $A_{T'}$ gives both vanishings; the equivalence is $v_\varpi(c_1-c_2)=3-e+v_\varpi(r_1-r_2)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
