---
id: S0825
aliases: [S0825]
kind: theorem
title: atom closure - L_V sits in the R-span of the atom indicators, so integral atoms give relaxed exponent 0 at dimension #atoms
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0541, S0741, S0820]
related: [S0544, S0746, S0743, S0714, S0690, S0500]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [relaxed, atoms, enlargement, round29]
statement_sha: b6d8ea8ee1a38549
---

## Statement

Let $V$ be stabilizer-spanned, $\mathcal A$ its atoms (level sets of the nonzero signature of a basis, [[S0541]]) and $V^{\rm at}=\mathrm{span}\{\mathbf 1_a:a\in\mathcal A\}$. Then $V\subseteq V^{\rm at}$, $L_V\subseteq\bigoplus_{a}R\mathbf 1_a$, and $L_V\subseteq L_S(V')$ for some stabilizer-spanned $V'\supseteq V$ with $\dim V'\le\sum_{a\in\mathcal A}\chi_R(\mathbf 1_a)$. If every non-flat atom $N$ lies in a flat $C$ that is a union of atoms all flat except $N$, then $L_V\subseteq L_S(V^{\rm at})$ and $\dim V^{\rm at}=|\mathcal A|$.

## Description

Vectors of $V$ are functions of the signature, hence atom-constant, and integral ones have values in $R$. In the last case $\mathbf 1_N=\mathbf 1_C-\sum_{a\subseteq C,a\ne N}\mathbf 1_a$ with $\mathbf 1_C$ a stabilizer state of $V^{\rm at}$. The closure is polynomial exactly when the number of atoms and their integral ranks ([[S0820]]) are; for quadric-level-set atoms the ladder [[S0822]] costs $\le n/2+1$ each. Prior results: the first part is the refereed [[S0714]] with $E_F$ an integral-rank representation of $\mathbf 1_F$; the last clause extends [[S0690]](i) (one non-flat atom) to several free non-flat atoms. The atoms are those of [[S0541]] (exact signature), not the $\mu_4$-projective atoms of [[S0500]].

## Evidence

`attacks/round29-depth/11-enlargement.md` Theorem B3.1; tool `scripts/r29_11_atoms.py`.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct after fixes by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 6). Statement corrected before first build: "(classes of equal nonzero signature, [[S0500]])" replaced by "(level sets of the nonzero signature of a basis, [[S0541]])", since S0500's atoms are classes up to a common $\mu_4$ factor, on which vectors of $V$ need not be constant; `uses` S0500 replaced by S0541; overlap with S0714, S0690 recorded. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Correct. Atom-constancy and the free-atom identity are direct; $V^{\rm at}$ is stabilizer-spanned by flat atoms and the $\mathbf 1_C$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
