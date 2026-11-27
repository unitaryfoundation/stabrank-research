---
id: S3726
aliases: [S3726]
kind: lemma
title: recursive gap-at-least-3 pair collapse on a cell terminates with step 1 or 2, an even flat top, or shallow terms
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2501, S3720]
assumes: []
concludes: []
related: [S3524, S2500, S2506]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N72.md]
superseded_by:
tags: [m-cells, phantom-collapse, no-gap-3, 01-depth, round35]
lean:
statement_sha: 1a948b2268547a82
---

## Statement

Let $\Omega\ne\emptyset$, $t:\Omega\to R$, and let $(b_j,\tau_j)_{j\in J}$ be a finite family with $b_j\in\mathbb Q(i)^\times$, $\tau_j:\Omega\to\mu_4$ and $\sum_{j\in J}b_j\tau_j=t$ on $\Omega$. Call a collapse the following move: if $e=\max_j(-v_\varpi(b_j))\ge3$ is attained by exactly two indices $j_1,j_2$, and $-v_\varpi(b_j)\le e-3$ for every other $j$, then $\tau_{j_1}=\zeta\tau_{j_2}$ on $\Omega$ for a constant $\zeta\in\mu_4$; replace the two terms by the term $(b_{j_1}\zeta+b_{j_2},\tau_{j_2})$, deleting it if its coefficient is $0$. Every collapse preserves the equation on $\Omega$, and $b_{j_1}\zeta+b_{j_2}\in\varpi^{-(e-3)}R$. After at most $|J|$ collapses none applies, and then one of the following holds, with $e^*=\max_j(-v_\varpi(b_j))$: $J=\emptyset$; or $e^*\le2$; or $e^*\ge3$ and the number of top terms is even and at least $4$; or $e^*\ge3$, there are exactly two top terms, and the next shell is $e^*-1$ or $e^*-2$.

## Description

Successor of [[S3524]], which is refuted only in the words "on $W_T=\mathrm{aff}(\Omega_T)$" of its clause (2): Example E of the note has a gap-$3$ cell whose top pair has ratio $(-1)^{q_0}$ on $W_T$. Clauses (1) and (3) of the root are true, with an inconsistent stopping rule in (3). Here the family is an arbitrary set of terms on $\Omega$, so effective pieces need no special treatment, and the stopping rule is the absence of a collapse. Only the $d=3$ case of the pair lock is used ([[S3720]]); the parity at the end is [[S2501]](2), proved as in [[S2500]]. Depth is not bounded by this card: it is a local statement on one cell.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 4.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Correct. Each clause rechecked: $e\ge3$ puts $t$ in $\varpi^{-(e-3)}R$; S3720 at $d=3$; $\lvert J\rvert$ drops; parity mod $\varpi$; two top terms and no collapse force a term in shell $e^*-1$ or $e^*-2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
