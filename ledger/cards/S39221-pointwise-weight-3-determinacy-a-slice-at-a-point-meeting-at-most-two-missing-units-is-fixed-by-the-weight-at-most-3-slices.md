---
id: S39221
aliases: [S39221]
kind: proposition
title: Pointwise weight-3 determinacy - a slice at a point meeting at most two missing units of the term is fixed by the slices at weight at most 3, sharp at three and four missing units
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S39220, S39020, S38642, S38330]
assumes: []
concludes: []
related: [S38250, S39021, S39222]
proofs: [attacks/round59-bk-star/17-incomplete-terms.md]
referees: [attacks/round59-bk-star/19-referee-17.md]
superseded_by:
tags: [W-tower, incomplete-terms, weight-five, determinacy]
lean:
statement_sha: 845bb524dc70631e
---

## Statement

Let $t,t'$ be stabilizer states on $C\cup R$ with $P_t,P_{t'}\subseteq O$ (notation of S39220), and suppose $\langle y|_Ct=\langle y|_Ct'$ for every $y\in O$ with $|y|\le3$. Then $S_t=S_{t'}=:S$, and:

(a) $\langle x|_Ct=\langle x|_Ct'$ for every $x\in O$ with $|\mathrm{supp}\,x\setminus S|\le2$.

(b) If $S\ne\emptyset$, let $G$ be the graph on $C\setminus S$ with an edge $\{k,k'\}$ iff $e_k+e_{k'}\in B_t$. Then $B_{t'}$ defines the same graph $G$, and $\langle x|_Ct=\langle x|_Ct'$ for every $x\in(\mathbb F_2^S\oplus E_K)\cap O$ and every connected component $K$ of $G$, where $E_K$ is the set of even-weight strings supported in $K$.

(c) Statement (a) fails for points meeting 3 or 4 missing units. For $|S|\ge2$, $a,a'\in S$, distinct $k_1,\dots,k_4\notin S$, $\rho\in R$, and $u=\sum_{x\in F}|x\rangle_C\otimes|0\rangle_R$ for the flat $F$ named, each pair below agrees at every point of weight $\le4$ and differs at the point of weight 5 named:
- $u$ on $(\mathbb F_2^S\oplus\langle e_{k_1}+e_{k_2}+e_{k_3}\rangle)\cap O$ and $\mathrm{CZ}_{a,k_1}u$, at $e_a+e_{a'}+e_{k_1}+e_{k_2}+e_{k_3}$;
- $u$ on $(\mathbb F_2^S\oplus\langle e_{k_1}+\dots+e_{k_4}\rangle)\cap O$ and $\Lambda_{k_1}(X_\rho)u$, at $e_a+e_{k_1}+\dots+e_{k_4}$;
- $u$ on $(\mathbb F_2^S\oplus\langle e_{k_1}+e_{k_2},e_{k_3}+e_{k_4}\rangle)\cap O$ and $\mathrm{CZ}_{k_1,k_3}u$, at $e_a+e_{k_1}+\dots+e_{k_4}$.

## Description

Refines referee 14's correction of S39020 ("terms missing at most 2 units are fixed by weight $\le3$; terms missing $\ge3$ are not") to a pointwise statement: the free weight-$\ge5$ data of an incomplete term live exactly at points meeting $\ge3$ of its missing units, or across components of its weight-2 codeword graph. The second example is referee 14's: it changes the entanglement ($r_u=0$, $r=1$) and the kill status under the weight-5 two-point map $\langle e_a|-\langle e_a+e_{k_1}+\dots+e_{k_4}|$, legal for $W_m$ (S38250). The third example is new: all four missing units lie in weight-2 codewords, yet a cross-component sign is free at weight 5.

Proof. Units are weight 1 and edges of $G$ are read at weight 3, so $S$ and $G$ agree. On $Q_K=(\mathbb F_2^S\oplus E_K)\cap O\subseteq P_t\cap P_{t'}$ take base $e_a$ and directions $e_a+e_l$ ($l\in S\setminus a$), $e_{k_0}+e_k$ ($k\in K\setminus k_0$). Base, single-step and two-step points all have weight $\le3$. Both terms have the twisted-product representation of S38642 Lemma 3 on this affine frame (normal form S38330), so the cube-lemma induction of S39020 Theorem 2 gives (b); $K=\emptyset$ is S39020. For (a), a point meeting one missing unit lies in neither support (no weight-1 codewords, S39220(a)); a point meeting a pair lies in $Q_K$ if the pair is an edge and in neither support otherwise. (c): each modified state is a diagonal or controlled Clifford image of $u$, with the same support; the modified amplitudes sit at points whose $M$-part is $e_{k_1}+e_{k_2}+e_{k_3}$ with an even $S$-part containing $a$, or $e_{k_1}+\dots+e_{k_4}$ with an odd $S$-part, all of weight $\ge5$.

## Evidence

`attacks/round59-bk-star/17-incomplete-terms.md` §1.2 (Proposition 2). Referee 14 §1.1(i) for the first two examples.

## History

- 2026-11-23 created in round 59 (wave 3) by line 17.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/19-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
