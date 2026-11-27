---
id: S39020
aliases: [S39020]
kind: lemma
title: Termwise weight-3 determinacy - a stabilizer state on C and R supported on odd strings and complete on a unit set I is determined on the hull of I by its slices at the units of I and at the weight-3 points through one unit, so weight 5 and higher can enter only through legality of maps or the coefficient vector
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38642, S38330, S38645, S38646, S38850, S38251, S38252]
proofs: [attacks/round59-bk-star/11-weight-five.md]
referees: [attacks/round59-bk-star/14-referee-11.md]
superseded_by:
tags: [W-tower, vanishing, weight, twist, determinacy, calibration]
lean:
statement_sha: 7c540f549d0246a1
---

## Statement

Let $C$ be a block of $m$ qubits, $R$ disjoint, $O\subseteq\mathbb F_2^C$ the odd-weight strings, and for a stabilizer state $t$ on $C\cup R$ let $P_t$ be the projection of its support to $C$, $S_t=\{i:e_i\in P_t\}$ and $t_x=(\langle x|_C\otimes I_R)t$. Let $t,t'$ be stabilizer states with $P_t,P_{t'}\subseteq O$, let $I\subseteq S_t\cap S_{t'}$ and $i\in I$. If $t_x=t'_x$ for every $x\in\{e_i\}\cup\{e_l:l\in I\setminus i\}\cup\{e_i+e_l+e_k:l\ne k\in I\setminus i\}$, then $t_x=t'_x$ for every odd string $x$ supported in $I$.

## Description

Proof: by S38642 the slices over the odd hull $O_I$ are $t_{x(L)}=(-1)^{B(L)}\prod_{l\in L}O_l\,t_{e_i}$ with commuting scalar-times-Pauli $O_l$ and $B(L)=\sum_{\{l,k\}\subseteq L}b_{lk}$; the listed points are the $x(L)$ with $|L|\le2$. Induct on $|L|$ through 3-cubes. Cube lemma: if two such representations $(O_l,b)$, $(O'_l,b')$, $l=1,2,3$, with the same base $v$ agree at all $|M|\le2$, write $O'_l=O_lg_l$ with $g_l$ a Pauli fixing $v$ and $g_lO_k=\varepsilon_{lk}O_kg_l$; the pair slices give $(-1)^{b'_{lk}}\varepsilon_{lk}=(-1)^{b_{lk}}$, and $O'_1O'_2O'_3v=\varepsilon_{12}\varepsilon_{13}\varepsilon_{23}O_1O_2O_3v$, so the triple slices agree.

Meaning (route file Corollary 3, "three channels"). For terms complete on $I$, every map $F$ that factors through the restriction to $I$ sends $t$ to a function of its weight-$\le3$ slices, so kill sets, merges, image dimensions, entanglement across $I|R$, frames and twist classes are weight-3 data. The vanishing of $W_m\otimes\Psi$ at weights $\ge5$ can enter an argument only (A) through which admissible maps are rank-preserving (legality, as in RB or the maps of S39021), or (B) through the coefficient vector, i.e. through which stabilizer spans contain $W_m\otimes\Psi$; there each weight-5 slice of a term is the multiplicative extension of its weight-3 data, so the weight-5 identity on a 5-set is a degree-4 consistency condition, linear in the coefficients. Explains why every termwise stall consequence (S38251, S38252) holds for relaxed families. Sharp in the weight: a CZ network on $C$ fixes all unit slices and changes a term.

## Evidence

`attacks/round59-bk-star/11-weight-five.md` §1.1 (Lemma 1, Theorem 2, Corollary 3).

## History

- 2026-11-23 created in round 59 by line 11.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/14-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
