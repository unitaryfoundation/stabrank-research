---
id: S3790
aliases: [S3790]
kind: lemma
title: Parity-lattice dichotomy for sign matrices of rank at most 4
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S2464, S2903, S2904, S2941, S2462]
proofs: [attacks/round35-repair/W2-A-note.md#sec-8]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, parity-lattice, smith-normal-form]
lean:
statement_sha: cfcb06296092ed08
---

## Statement

Let $N$ be a $\pm1$ matrix with rows $Y$ and columns $[M]$, of rank $\rho\le4$. Then exactly one of the following holds.

1. $N$ has a nonsingular $\rho\times\rho$ submatrix $B$, on rows $Z$ and columns $I$, with $|\det B|=2^{\rho-1}$. Then $2B^{-1}$ and $B^{-1}N_Z$ are integer matrices. Consequently $\ker_{\mathbb Q}N$ has an integer basis of the form $e_c-\sum_{l\in I}f_{l,c}e_l$ ($c\notin I$), and every $c\in\mathbb Q(i)^M$ with $Nc\in R^Y$ lies in $\ker N\otimes\mathbb Q(i)+\frac12R^M$.
2. $\rho=4$ and every nonsingular $4\times4$ submatrix is Hadamard. Then $N$ has exactly four rows up to sign, and each of its columns equals, up to sign, one of four columns forming a $4\times4$ Hadamard matrix on those rows. If $N$ has an all-ones row and a constant column, all these signs are $+$.

## Description

Successor of S2464(2), which R02 found correct. It is re-carded because S2464 falls with its clause 1. Two slips are repaired: $B^{-1}N$ is meant on the rows of $B$ only, and $4H_4^{-1}=H_4^T$. The generalisations are harmless: any number of columns, no all-ones row is needed for the dichotomy. S2941 needs this, since its punctured fibres need not contain an all-ones row, and it has 4 columns.

In the case at hand ($M=6$, first column and one row all $+1$), alternative 2 is the $H_4$-fibre of the root: columns 5 and 6 duplicate two of the first four, and $\epsilon=4$. In alternative 1, $\epsilon\le2$.

The proof needs no script. For $\rho\le3$ the only nonsingular determinant is $\pm2^{\rho-1}$. For $\rho=4$ it is $\pm8$ or $\pm16$; if no minor has $\pm8$, an exchange argument forces every other column and row to repeat one of the Hadamard block.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 8.
- `attacks/round31-argon/09-single-flat-l1-code-merging.md`, Lemma 3.2(2).
- `attacks/round35-repair/referee-R02.md`, S2464; `attacks/round35-repair/referee-R08.md`, S2941.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2464(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. $B$ is a basis of the parity lattice when $|\det B|=2^{\rho-1}$; in case 2, Cramer exchange and $\|y\|=1$ force columns and rows $\pm$; all-ones row and column fix signs. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
