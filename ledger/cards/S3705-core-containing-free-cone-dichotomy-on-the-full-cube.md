---
id: S3705
aliases: [S3705]
kind: lemma
title: Core-containing free-cone versus origin-avoiding dichotomy for a flat on the sunflower cube
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3360, S3703]
assumes: []
concludes: []
related: [S3362, S3704, S2820]
proofs: [attacks/round35-repair/succ-07-note.md#sec-4, attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-21]
referees: [attacks/round37-referee/referee-R28.md]
superseded_by:
tags: [round35, Dicke, sunflower, free-cone-dichotomy]
lean:
statement_sha: 92bdf86931f7be17
---

## Statement

In the setting of [[S3703]], let $\widetilde{W}_A := \tilde{\iota}^{-1}(\widetilde{F}_p \cap A) \subseteq \mathbb{F}_2^p$. If $\mathbf{1}_S = \tilde{\iota}(0) \in A$, then $\widetilde{W}_A \cap \mathbb{F}_2^{I_A} = \mathbb{F}_2^{I_A}$, so that $A$ contains the $s_A$-dimensional subcube $\mathbf{1}_S + \mathrm{span}_{\mathbb{F}_2}(\mathbf{1}_{P_i} : i \in I_A)$. If $\mathbf{1}_S \notin A$, then $\widetilde{W}_A \cap \mathbb{F}_2^{I_A} = \mathrm{Odd}(\mathbb{F}_2^{I_A})$.

## Description

Clause (3) of S3362, which is true, as a separate card. No mathematical change; the phrase "zero free coordinates" of the sealed text is dropped because it is not a defined term.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 4; the same as the route's.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R28.md`): Correct. $\widetilde W_A\cap\mathbb F_2^{I_A}$ is a flat containing the hyperplane Odd, so it is Odd or everything, decided by $0$; $\tilde\iota(\mathbb F_2^{I_A})$ is the stated subcube. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
