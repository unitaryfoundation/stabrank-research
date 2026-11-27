---
id: S3701
aliases: [S3701]
kind: theorem
title: Three-step phantom-subflat immunity for a top pair at gap at least 3 over the third piece
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S3970]
assumes: []
concludes: []
related: [S3384, S3700, S3702]
proofs: [attacks/round35-repair/succ-07-note.md#sec-2]
referees: [attacks/round36-referee/referee-N103.md]
superseded_by:
tags: [round35, Dicke, phantom-immunity, unit-modulus-indicator, 3-step-extension]
lean:
statement_sha: a58ed24baf639106
---

## Statement

In the setting of [[S3970]], let $T \subseteq H$ and $T' \supsetneq T$ with $A_{T'} \ne \emptyset$ and $g_{T'}^H \equiv 0$ on $A_{T'}$, where $S := T' \setminus T = \{l'_1, l'_2, l'_3\} \subseteq H_{\mathrm{deep}}$ has $\varpi^3$-normalized coefficients ([[S2342]]) of depths $e_1 = e_2 \ge e_3 + 3$, $e_3 \ge 1$, and $v_\varpi(c_{l'_1} - c_{l'_2}) \ne -e_3$ (in particular $c_{l'_1} = c_{l'_2}$ is allowed). Then $v_\varpi(g_S^H(x)) \le -1$ for every $x \in A_{T'}$, and therefore
$$P_T^{\in \mu_4}\big|_{A_{T'}} \equiv P_T^{\in R^\times}\big|_{A_{T'}} \equiv 0.$$

## Description

Successor of the second bullet of S3384(2), which is false. That bullet assumed $e_1 = e_2 > e_3 \ge 3$ and $c_{l'_1} = c_{l'_2}$. The new hypothesis is the gap $e_1 - e_3 \ge 3$; the bound $e_3 \ge 3$ is relaxed to $e_3 \ge 1$, and $c_{l'_1} = c_{l'_2}$ to $v_\varpi(c_{l'_1} - c_{l'_2}) \ne -e_3$. At $\omega := \overline{\tau_{l'_1}}\tau_{l'_2} \in \{1, \pm i\}$ the top pair has valuation at most $2 - e_1 < -e_3$ and dominates the third piece; at $\omega = -1$ the valuations of $c_{l'_1} - c_{l'_2}$ and $c_{l'_3}$ differ, so no cancellation occurs.

All three hypotheses are sharp. Gap 2 fails at $e = (5,5,3)$ (the review's example, instance E1) and gap 1 at $e = (4,4,3)$ (instance E2), both with $c_{l'_1} = c_{l'_2}$. At gap 3 the condition on $c_{l'_1} - c_{l'_2}$ cannot be dropped (instance E6). The failures occur only at points with a specific $\overline{\tau_{l'_1}}\tau_{l'_3}$ and $v_\varpi(r_1 - r_3) = e_3 - 3$, so a grid with all $r = 0$ cannot see them; this is why the route's Suite 5 passed. The odd-shell bullet of S3384(2) is S3164(2)(c) and needs no successor.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 2. Counterexamples at gaps 1 and 2: note Section 0, placed in genuine decompositions by Lemma 0.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: replace S3160, S3164 by S3970.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: setting now S3970, which holds the same $H$, $g_T^H$ and indicators as S3164.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N103.md`): Correct. $\omega\ne-1$: top pair has valuation at most $2-e_1<-e_3$ and at most $-2$. $\omega=-1$: valuations differ by hypothesis, so the minimum is at most $-e_3\le-1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
