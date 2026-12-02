---
id: S37941
aliases: [S37941]
kind: theorem
title: existence-form move-drop descent - if for every c in [ceil(a/2)+2, a] some optimal decomposition of Phi (x) W_c has a move to Phi (x) W_(c-r) of drop at least r g, then chi(Phi (x) W_a) >= (floor(a/2) - 1) g
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337, S35821]
assumes: []
concludes: []
related: [S37780, S37785, S37786, S37703, S37704, S37665, S37666, S37942, S37943]
proofs: [attacks/round57-layer-three/09-referee-04.md]
referees: [attacks/auto-S37940-referee-spread-products/referees.md#02-referee-s37941]
superseded_by:
tags: [W-state, product, move, sharing, existence-form, descent, reduction]
lean:
statement_sha: 73735a730ff3324c
---

## Statement

Let $\Phi\ne0$ be a vector on a qubit set $S$, $\psi_c=\Phi\otimes W_c$ on $S\cup C$ with $|C|=c$, $a\ge4$ and $g\ge0$. Call a linear map $M$ an *admissible move of length $r$ at $c$* if $M$ is a composition of operators $\frac12(I\pm Q)$ ($Q$ a Hermitian Pauli operator) and single-qubit contractions $\langle b|_i$ ($b\in\{0,1\}$), and $M\psi_c=\kappa\,\psi_{c-r}$ for some $\kappa\ne0$ after some bijection of the uncontracted qubits onto $S\cup C'$, $|C'|=c-r$. Suppose that for every integer $c$ with $\lceil a/2\rceil+2\le c\le a$ there are an optimal decomposition $T$ of $\psi_c$, an integer $r$ with $1\le r\le c-\lceil a/2\rceil$ and an admissible move $M$ of length $r$ at $c$ with $|T|-\dim\operatorname{span}\{Mt:t\in T\}\ge r\,g$. Then $\chi(\Phi\otimes W_a)\ge(\lfloor a/2\rfloor-1)\,g$.

## Description

Proof. Pauli projectors and basis contractions map stabilizer states to stabilizer states or $0$, and relabelling qubits preserves stabilizer states; $\psi_{c-r}=\kappa^{-1}M\psi_c$ lies in $\operatorname{span}\{Mt\}$, which has a basis of nonzero $Mt$'s; so $\chi(\psi_{c-r})\le\dim\operatorname{span}\{Mt\}\le\chi(\psi_c)-rg$ (move lemma; [[S0337]], [[S35821]]). Start at $c=a$ and repeat while $c\ge\lceil a/2\rceil+2$; each step keeps $c-r\ge\lceil a/2\rceil$, so the walk ends at $c_f\le\lceil a/2\rceil+1$ after lengths summing to $a-c_f\ge\lfloor a/2\rfloor-1$, and $\chi(\psi_a)\ge\chi(\psi_{c_f})+(\lfloor a/2\rfloor-1)g$.

The common template of the round-57 existence-form sharing laws. Kill counts are at most drops ($|\{t:Mt=0\}|\le|T|-\dim\operatorname{span}\{Mt\}$), and the drop of a Pauli projector $\Pi$ is at most the drop of $\langle0|_i\langle0|_j\Pi$; so: ESh ([[S37785]]) is the case $\Phi=W_m\otimes W_m$, $M=\langle0|_i\langle0|_j\Pi$, $r=2$, $g=\frac12m^{1+\epsilon}$; SM ([[S37703]]) the case $\Phi=W_m\otimes W_m$, $g=m^{1+\epsilon}$; line 01's SH ([[S37665]]) the case $\Phi=D^b_2$, $r=2$, $g=\frac{c_0}2a^{\theta-1}\chi(D^b_2)$ ($c^{\theta-1}\ge a^{\theta-1}$ for $c\le a$, $\theta\le1$), giving MW$(\theta)$ as in [[S37666]]. Without optimality of $T$ the hypothesis is a restatement of increment laws (the split decomposition $\{t\otimes|00\rangle\}\cup\{s\otimes|0\rangle\otimes\pi_{\{i,j\}}\}$ has drop exactly $\chi(\Phi\otimes W_c)-\chi(\psi_{c-2})$ under $\langle00|_{ij}$ when it is optimal, and is not optimal in general); with optimality it is a structural statement. Universal (every optimal $T$) versions above $1$ resp. $m/2$ are blocked by the spread decompositions [[S37940]] where the product is optimal.

## Evidence

`attacks/round57-layer-three/09-referee-04.md`, Section 1.4.

## History

- 2026-11-23 created by the round-57 referee of line 04 (`09-referee-04.md`), merging the reductions S37786, S37704, S37666 into one template.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
- 2026-12-02 refereed by agent E's fresh referee (claim S37940/S37941, PR 64): `attacks/auto-S37940-referee-spread-products/referees.md#02-referee-s37941`, verdict Correct, with wording and citation issues only and no gap. (1) "Optimal decomposition" means a set $T$ of $\chi(\psi_c)$ stabilizer states with $\psi_c\in\operatorname{span}T$; optimality enters only in the move lemma. (2) [[S0337]] and [[S35821]] prove the move lemma only for their own moves; Section 3, Steps 1-2 of the report prove the general one (Pauli projectors, basis contractions, relabelling). (3) The general proof with variable lengths $r$ is in this card's Description, which the report checked line by line; `09-referee-04.md` gives only the case $r=2$ in detail. (4) The last step uses $g\ge0$ and $\chi(\psi_{c_f})\ge0$. The report hand-checks every walk for $a=4,\dots,8$.
