---
id: S0371
aliases: [S0371]
kind: computation
title: exact chi(D^n_k) for n <= 8: all cells except (7,2), (8,2), (8,3), which lie in {5, 6}; D^5_2, D^6_2, D^7_3, D^8_4 have exactly one optimal decomposition
status: proved
priority: archived
date: 2026-10-04
round: attacks/dicke-program
uses: [S0001, S0004, S0311, S0314, S0315, S0328, S0329, S0373]
related: [S0035, S0034, S0349, S0346, S0347, S0326]
proofs: [writeup/dicke-proxy/paper/main.tex, writeup/series/05_exact_values.tex, lean/status.json, attacks/dicke-program/pipelines/exact_certify.py, attacks/dicke-program/pipelines/results/exact_certificate.json]
referees: []
superseded_by:
tags: [Dicke, exact-values, computation]
lean: partial: Dicke.W.Pairing.w_theorem, Dicke.W.Lower.dicke_linear_lower, Dicke.DickeD42Rank2.dicke_4_2_stabRankP_le_two, Dicke.DickeD52Rank2.dicke_5_2_stabRankP_le_two, Dicke.DickeD63Rank2.dicke_6_3_stabRankP_le_two, Dicke.DickeD62Rank3.dicke_6_2_stabRankP_le_three, Dicke.DickeD73Rank3.dicke_7_3_stabRankP_le_three, Dicke.DickeD84Rank3.dicke_8_4_stabRankP_le_three, Dicke.DickeD72Rank6.dicke_7_2_stabRankP_le_six, Dicke.DickeD82Rank6.dicke_8_2_stabRankP_le_six, Dicke.DickeD83Rank6.dicke_8_3_stabRankP_le_six (the row chi(D^n_1) = ceil(n/2), the six exact cells with values 2 and 3, and the upper bounds 6 at (7,2), (8,2), (8,3); the lower bounds 5 at those three cells and at (9,4), from S0328, and the uniqueness of the four optimal decompositions are not formalized)
statement_sha: 99e9e9db7330cbd2
---

## Statement

For $n\le8$ and $1\le k\le n/2$: $\chi(D^n_1)=\lceil n/2\rceil$; $\chi(D^4_2)=\chi(D^5_2)=\chi(D^6_3)=2$; $\chi(D^6_2)=\chi(D^7_3)=\chi(D^8_4)=3$; $5\le\chi(D^7_2)\le6$, $5\le\chi(D^8_2)\le6$, $5\le\chi(D^8_3)\le6$; and $\chi(D^9_4)\ge5$. Each of $D^5_2$, $D^6_2$, $D^7_3$, and $D^8_4$ has exactly one optimal decomposition, that is, exactly one decomposition with $\chi$ terms.

## Description

Replaces [[S0327]], whose last sentence said that the minimal decompositions of these four states are unique. What is proved is uniqueness of the optimal decompositions: the paper's theorem on the table of values (`thm:table` in `writeup/dicke-proxy/paper/main.tex`) and its proposition on exact computation (`prop:exact`, appendix "Uniqueness by exact computation") list the complete sets of two-term decompositions (exactly one for $D^5_2$) and of three-term decompositions (exactly one each for $D^6_2$, $D^7_3$, and $D^8_4$), and these are the optimal decompositions because the four ranks are $2$, $3$, $3$, and $3$. A minimal decomposition (one with no proper sub-sum equal to the target) need not be optimal, and no list of minimal decompositions is computed; [[S0326]] records in a neighboring setting that optimality cannot be weakened to minimality.

Values: upper bounds are explicit decompositions, machine-checked in Lean (modules `Dicke.DickeW4Rank2` through `Dicke.DickeD82Rank6`, fourteen cells; table in `pipelines/lean/status.json`). Lower bounds: the linear bound [[S0311]] where it is tight, [[S0328]] at $(7,2)$ propagated by slice monotonicity [[S0314]] to $(8,2)$, $(8,3)$, and $(9,4)$. The uniqueness statements and the bound $\chi(D^7_2)\ge4$ (not carded on its own) are exact dictionary computations: every vector is a Gaussian-integer vector, every decision is an equality of such vectors or an exact linear solve over $\mathbb Q(i)$, and hashing only groups equal vectors, the groups being split by comparing the vectors themselves (paper, appendix "Uniqueness by exact computation" and the Certificates paragraph). The three open cells are decided together by a rank-$5$ exclusion at $(7,2)$. The equality cells of the linear bound are classified in [[S0349]]; the depth and pair structure of any five-term decomposition of $\delta_{7,2}$ is [[S0346]] and [[S0347]].

## Evidence

`writeup/dicke-proxy/paper/main.tex` (`thm:table`, `prop:exact`, proof of `cor:propagate` and `thm:table`, the Certificates paragraph of the appendix on exact values); `writeup/series/05_exact_values.tex` (Theorem 1, Table 1, Proposition 5); Lean cell modules in `lean/Dicke/` with the table in `lean/status.json`; `attacks/dicke-program/pipelines/exact_certify.py` and its record `attacks/dicke-program/pipelines/results/exact_certificate.json`.

Lean (2026-10-05): with `Dicke.W.Pairing.w_theorem` and `Dicke.W.Lower.dicke_linear_lower` (`lean/Dicke/W/`) the lower bounds of the exact cells are now in Lean too, so every value of the table other than the three cells in {5, 6} is kernel-checked; the witness modules are at `lean/Dicke/Dicke*Rank*.lean` (table `lean/status.json`); axioms audited in `lean/Dicke/W/Audit.lean` (propext, Classical.choice, Quot.sound only), axioms audited in `lean/Dicke/Audit.lean` (propext, Classical.choice, Quot.sound only).

## History

- 2026-10-04 created as the replacement of [[S0327]] after the paper review of issue 1: the uniqueness clause now says optimal, as the paper proves; the values are unchanged.
- 2026-10-05 `lean:` field added (partial); Lean pointers moved from `attacks/dicke-program/pipelines/lean/` to `lean/`, the modules' tracked home since 2026-10-05.
- 2026-10-05 `uses` gains [[S0373]] (the slice lemma `lem:slice`, which this proof invokes; now machine-checked).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
