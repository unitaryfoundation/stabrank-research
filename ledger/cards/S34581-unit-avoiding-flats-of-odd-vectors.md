---
id: S34581
aliases: [S34581]
kind: lemma
title: unit-avoiding flats of the odd vectors are the zero sets of full-support subspaces not containing the all-ones vector; codimension 2 ones are the 3-partition flats
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34342]
assumes: []
concludes: []
related: [S34343, S34345]
proofs: [attacks/round52-first-rungs/63-window-charge-rho.md]
referees: [attacks/round52-first-rungs/70-referee-63.md]
superseded_by:
tags: [flats, cleaning, combinatorics]
lean:
statement_sha: 830dc8555821c38b
---

## Statement

Let $O_\mu\subseteq\mathbb F_2^\mu$ be the odd vectors and $e_1,\dots,e_\mu$ the units. The flats $B\subseteq O_\mu$ containing no unit are exactly the sets $B_U=\{y\in O_\mu:\langle S,y\rangle=0\ \forall S\in U\}$ with $U$ a linear subspace, $\mathbf 1\notin U$, $\bigcup_{S\in U}S=[\mu]$; $U$ is determined by $B$ and $\dim U=\operatorname{codim}_{O_\mu}B\ge2$. Those of codimension $2$ are exactly $\{y:|y\cap X|,|y\cap Y|,|y\cap Z|\text{ all odd}\}$ for partitions $X\sqcup Y\sqcup Z=[\mu]$ into nonempty parts. On $O_\mu$, $\mathbf 1_{B_U}=2^{-\dim U}\sum_{S\in U}(-1)^{\langle S,y\rangle}$.

## Description

Equivalently $B=\{y\in O_\mu:\sum_jy_jw_j=0\}$ for a labelling $w:[\mu]\to\mathbb F_2^c\setminus\{0\}$ (odd zero-sum subsets). The proof: the annihilator of the direction space of $B$ splits as $U\sqcup(U+\mathbf 1)$, and $e_j\in B_U$ iff coordinate $j$ is outside every $S\in U$. Since the units are an affine basis of $O_\mu$, no hyperplane of $O_\mu$ avoids them, which is why the 3-partition flats of [[S34343]](e) are the maximal cleaner supports.

## Evidence

`attacks/round52-first-rungs/63-window-charge-rho.md`, Section 1.2.

## History

- 2026-11-22 created in round 52 by line 63.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/70-referee-63.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
