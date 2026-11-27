---
id: S3693
aliases: [S3693]
kind: theorem
title: Coefficient-shift web and discrepancy-locus layer slicing
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2240, S2880, S4170]
assumes: []
concludes: []
related: [S3348, S3351, S3356, S2942, S2952, S3691, S3692]
proofs: [attacks/round35-repair/succ-05b-note.md, attacks/round31-argon/30-telescoping-coset-hub-elimination.md]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [spanning-forest, discrepancy-locus, layer-slicing, zero-crosstalk, round35]
lean:
statement_sha: 4d1c66a87afe71a6
---

## Statement

In the setting of [[S2880]], let $d : H_{\mathrm{deep}} \to \mathbb{Q}(i)$ be any function with $c_l - d_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $l \in H_{\mathrm{deep}}$. Put
$$
\widetilde{G}_d := \sum_{l \in H_{\mathrm{sh}}} c_l \tau_l \mathbf{1}_{A_l} + \sum_{l \in H_{\mathrm{deep}}} (c_l - d_l) \tau_l \mathbf{1}_{A_l}, \qquad \Delta_d := \Bigl\{x \notin U_{\le T_*} : \sum_{l \in T_{\mathrm{deep}}(x)} d_l \tau_l(x) \ne 0\Bigr\}.
$$
Then $\widetilde{G}_d = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \Delta_d)$, and for $T_* = a_N - 1 + \lceil \frac{k}{2}(e_{\mathrm{sh}} + 5) \rceil$,
$$
\binom{n}{k} \le |L|\, D_k(T_*) + h_{\Delta_d}(k).
$$

## Description

The true form of the "zero-cost absorption" of refuted S3348 part 3, of the pairwise absorption of refuted S3351 part 3, and of route Thm 4.1 and 6.3 without their gaps. It is the proof of [[S2880]](2),(3) with the single root shift replaced by an arbitrary $d$: that proof uses only that the shifted coefficients have depth at most $e_{\mathrm{sh}} + 2$ on the original high flats.

What was wrong before. S3348 part 3 is false as sealed: on the atom every indicator in $\Delta_{T_4}$ equals $1$, so $\Delta_{T_4}(x) = c_{l_1}$. S3351 part 3 subtracts $c_{l_j} \tau_{l_j} \mathbf{1}_{B_{l_1 l_j}}$, which changes the value by a deep term on cells through $l_1, l_j$ outside the atom, and leaves a deep term on the atom itself. Here the flats are the original ones, nothing is subtracted on a subflat, and every point where the shift fails to cancel is charged to $\Delta_d$.

Admissible $d$ (note, section 5): for a parent map on constant-depth classes of $H_{\ge e_{\mathrm{sh}}+3}$ with $c_{r_{\mathcal{K}}} - \varpi^{e_{p(\mathcal{K})} - e_{\mathcal{K}}} c_{r_{p(\mathcal{K})}} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ along each edge, set $d_l = \varpi^{e_{\mathcal{K}_*} - e_{\mathcal{K}}} c_{r_{\mathcal{K}_*}}$ at the end $\mathcal{K}_*$ of the chain, and $d_l = 0$ on $H_{\le e_{\mathrm{sh}}+2}$. Then the cells of [[S3691]] (on $\ell_{34} = 1$) and [[S3692]], in single classes on one tree, and all anti-aligned pairings, lie outside $\Delta_d$.

Not claimed. Route Thm 4.1(1) takes undirected spanning forests; along an up-step the depth bound is lost, hence the parent map. Route Thm 6.3 adds high-cell corrections; a low fibre with a high sub-tuple receives those corrections, so zero $\Delta_T$ does not give exactness there, and the family $\mathcal{F}^{\max}_{\mathrm{lo,unlinked}}$ is not justified. Combining shifts with [[S2942]] needs that accounting and is open.

## Evidence

`attacks/round35-repair/succ-05b-note.md`, section 5; route 30 Thm 1.1 for the last step, referee of S2880.

## History

- 2026-10-30 created in round 35 by agent succ-05b, as successor of S3348 part 3 and of the slicing content of S3356.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Minor. Both clauses hold. The last step needs S3783: sealed S0052 has no exceptional set and its threshold fails at this $T_*$. $a_N$ is undefined on the card; read $\lceil\log_2\binom nk\rceil$ (route 30 line 198). |
- 2026-10-30 $k\ge2$: S4170(3) at $e=e_{\mathrm{sh}}+2$ is the closure N30 asks for; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
