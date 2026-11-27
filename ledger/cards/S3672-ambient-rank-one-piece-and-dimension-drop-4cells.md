---
id: S3672
aliases: [S3672]
kind: theorem
title: Ambient rank-one piece and codimension-3 drop on deep Type 2+1+1 and coupled Type 2+2 branches
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2940, S3321, S3662, S3666, S3668, S3660, S3665]
assumes: []
concludes: []
related: [S3334, S3329, S3325, S3331]
proofs: [attacks/round35-repair/succ-04-note.md#sec-6, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-45]
referees: [attacks/round36-referee/referee-N73.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, codimension-drop, ambient-subflat, zero-crosstalk]
lean:
statement_sha: ff05d4d6990624b1
---

## Statement

Let $(T, b)$ be either a realized branch of S3660, with $l_* := l_4$, $L$ from S3662 and $A_{T,a(b)}$ from S3321; or a realized Type $(2+2)$ branch of S3665, with $l_* := l_3$, $L$ from S3668 and $A_{T,a(b)}$ from S3666. For $d \in K^4$ let $g_{T,b} := L(d)\,\tau_{l_*}\mathbf{1}_{A_{T,a(b)}}$. Then:

1. $\dim A_{T,a(b)} \ge \dim A_T - 3$;
2. $g_{T,b}(x) = \sum_{j=1}^4 d_{l_j}\tau_{l_j}(x)$ for every $x \in \Omega_{T,b}^\circ$;
3. $g_{T,b}$ vanishes on $\mathbb{F}_2^n \setminus \bigl(\Omega_{T,b}^\circ \cup U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr)$;
4. if all four $c_{l_j} - d_{l_j}$ lie in $\varpi^{-e_{\mathrm{sh}}} R$, then $L(d) \in \varpi^{-e_{\mathrm{sh}}} R$.

## Description

Corrected form of route 04 Theorem 4.5(1) and the local content of 4.5(2); successor of S3334, and of S3329 clause 1 on Type $(2+2)$. In particular $\dim A_{T,a(b)} > T_*$ whenever $\dim A_T \ge T_* + 4$, so $g_{T,b}$ is then a high flat piece with zero crosstalk outside $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.

What was wrong with S3334: it works with hyperplanes $W_l$, an intersection $I_T$ and a hull $W_T$ that are not the ledger's objects, and it says $\dim A_{T,a(b)} = n - 3$, which contradicts $A_{T,a(b)} \subseteq A_T$ for $\dim A_T < n - 3$. The codimension 3 is relative to $A_T$, and it is an upper bound.

What this card does not say: it does not claim that $T$ is "eliminated at zero closure cost" globally. The route derives that from Theorem 4.2 (S3331), which is `stated`; adding the pieces of many cells to a web needs the telescoping step there. Type $(4)$ is excluded because S3666 is: on a Type $(4)$ branch S3668 still gives the single term $L(d)\tau_{l_3}$ on the slice, but no ambient subflat is available.

Proof: the three parity conditions are affine-linear on $A_T$ and $A_{T,a(b)} \supseteq \Omega_{T,b}^\circ \ne \emptyset$, which gives 1. Clause 2 is S3662 or S3668. Clause 3 is S3321(3) or S3666. Clause 4 is S3662 or S3668.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3334 and of S3329 clause 1.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N73.md`): Minor. Clauses 1, 2, 4 immediate. Clause 3 needs S3321(3) for S3660 branches, but sealed S3321 indexes branches by refuted S3320. Note section 2 proves it for S3660 branches; I rechecked that proof. |
- 2026-10-31 Per attacks/round36-referee/referee-N73.md, the sealed text names these cards, which are now reached only through S3662 and S3668.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
