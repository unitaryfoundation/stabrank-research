---
id: S3703
aliases: [S3703]
kind: lemma
title: Sub-sunflower full-support law for an affine flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3360]
assumes: []
concludes: []
related: [S3362, S3704, S3705, S3120]
proofs: [attacks/round35-repair/succ-07-note.md#sec-4, attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-21]
referees: [attacks/round36-referee/referee-N44.md]
superseded_by:
tags: [round35, Dicke, sunflower, full-support-law]
lean:
statement_sha: 6ed1b78b47e1dbe3
---

## Statement

In the setting of [[S3360]] (a $p$-sunflower $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq \Lambda_k(\mathbb{F}_2^n)$ with core $S$, $|S| = r$, and the maps $\iota, \tilde{\iota}$), let $A \subseteq \mathbb{F}_2^n$ be an affine flat, $A^{(k)} := \mathrm{aff}_{\mathbb{F}_2}(A \cap \Lambda_k)$, $I_A := \{i : x_i \in A\}$, $s_A := |I_A| \ge 1$, and $\mathbb{F}_2^{I_A} := \{c \in \mathbb{F}_2^p : \mathrm{supp}(c) \subseteq I_A\}$. Then
$$F_{I_A} := \mathrm{aff}_{\mathbb{F}_2}\{x_i : i \in I_A\} = \iota\big(\mathrm{Odd}(\mathbb{F}_2^{I_A})\big) \subseteq F_p \cap A^{(k)}, \qquad |F_{I_A}| = 2^{s_A - 1},$$
and $\iota(c)$ for $c \in \mathrm{Odd}(\mathbb{F}_2^{I_A})$ of weight $2j + 1$ has Hamming weight $k + 2j(k - r)$. In particular $F_{I_A} \cap \Lambda_k = \{x_i : i \in I_A\}$.

## Description

Clause (1) of S3362, which is true, as a separate card. This is the clause every later card of route 06 uses: S3363, S3364, S3365, S3366, S3367 need only that a flat containing petals contains their affine hull, of dimension one less than the number of petals, and that the hull meets $\Lambda_k$ in exactly those petals.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 4, resting on the weight identity of S3360(1).

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N44.md`): Correct. Odd sums of the $x_i$, injectivity of $\tilde\iota$ and S3360(1) give every clause; $p\ge2$ from S3360 forces $k>r$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
