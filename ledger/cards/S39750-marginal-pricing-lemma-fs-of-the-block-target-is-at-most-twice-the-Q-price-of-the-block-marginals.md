---
id: S39750
aliases: [S39750]
kind: lemma
title: marginal pricing lemma - for any decomposition of phi (x) Psi, fs(phi) is at most twice the sum of Q(codim of the C-marginal) over the terms; for W_m with odd marginals the sum is at least fs(W_m)/4, twist-free and base-uniform
status: proved
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2306, S2321, S4483, S39400, S39442, S39601]
assumes: []
concludes: []
related: [S39443, S39603, S39751, S39752, S39753, S39522, S39600, S38333]
proofs: [attacks/round60-skeleton-uncertainty/11-referee-06-cards.md]
referees: []
superseded_by:
tags: [full-support, W-state, frame, price, base-uniform, round60]
lean:
statement_sha: 8b8f34a018bfe4c8
---

## Statement

Let $C$, $R$ be disjoint sets of qubits, $\varphi\ne0$ a function on $\mathbb F_2^C$, $\Psi\ne0$ a function on $\mathbb F_2^R$, and $\varphi\otimes\Psi=\sum_{t\in T}c_tt$ with stabilizer states $t$. Let $e_t$ be the codimension in $\mathbb F_2^C$ of the affine flat $\pi_C(\mathrm{supp}\,t)$ and $Q(c)=\mathrm{fs}(|0^c\rangle)$. Then $\mathrm{fs}(\varphi)\le2\sum_{t\in T}Q(e_t)$. If moreover $|C|=m\ge2$, $\varphi=W_m$, and every $\pi_C(\mathrm{supp}\,t)$ lies in the odd-weight coset $O$, with codimension $c_t$ in $O$, then $\mathrm{ph}_O(W_m|_O)\le2\sum_{t\in T}Q(c_t)$, hence $\sum_{t\in T}Q(c_t)\ge\frac14\mathrm{fs}(W_m)$.

## Description

A frame acting on the base $R$ alone prices each term by its marginal on the block $C$ only: twists, entanglement and the base are free, and the target $\varphi$ is kept whole. For $R=\emptyset$ it is [[S4483]] (with factor 1).

Proof. Let $B$ be uniform in $\mathrm{Sym}(R)$ and $D_B$ its diagonal Clifford on $R$ ($S$ gates on the diagonal, CZ off it), followed by $H_R$. Conjugation sends $X^uZ^w$ to $X^uZ^{w+Bu}$ with $Bu=(0,B_{RR}u_R)$; after $H_R$ the image is $Z$-type iff $u_C=0$ and $w_R=B_{RR}u_R$. The number of $Z$-type elements of a stabilizer group is $2^{\text{codim of the support}}$ ([[S2306]](1)). Elements with $u=0$ and $w\in Z_t\cap\mathbb F_2^C$ (there are $2^{e_t}$) are always kept, so the rotated codimension $c'_t\ge e_t$. For $0\ne u\in X_t\cap\mathbb F_2^R$ the elements form a coset of $Z_t$, each kept with probability $2^{-|R|}$ because $B_{RR}u_R$ is uniform ([[S2321]]); and $\dim(X_t\cap\mathbb F_2^R)=|R|-\dim Z_t+e_t$ since $X_t=Z_t^\perp$. So $\mathbb E_B2^{c'_t}=2^{e_t+1}-2^{\dim Z_t-|R|}$ (the count of [[S39442]](a) with $S=R$), and $\mathbb E_BQ(c'_t)\le Q(e_t)2^{-e_t}\mathbb E_B2^{c'_t}<2Q(e_t)$, using $Q(c')\le Q(e)Q(c'-e)\le Q(e)2^{c'-e}$. Fix $B$ with $\sum_tQ(c'_t)<2\sum_tQ(e_t)$. The rotation acts on $R$ only, so the target becomes $\varphi\otimes\Psi'$ with $\Psi'\ne0$; restrict to a point $y_0$ with $\Psi'(y_0)\ne0$. Each rotated term is a combination of $Q(c'_t)$ phases ([[S4483]]), and phases restrict to phases, so $\Psi'(y_0)\varphi$ is in the span of fewer than $2\sum_tQ(e_t)$ phases on $\mathbb F_2^C$.
For the $O$-form, restrict every function to the flat $O\times\mathbb F_2^R$, which contains all supports, and use affine coordinates $O\cong\mathbb F_2^{m-1}$; phases on $O$ are as in [[S39400]]. Then $\mathrm{ph}_O(W_m|_O)\ge\frac12\mathrm{fs}(W_m)$ by [[S39601]](b).

Relation to S39443. That bound uses the full $D_B$ on $C\cup R$, which weights the units of $W_m$ unequally, so it slices to one unit and lands on $\delta_{e_u}$ (the AND problem, $Q(m-2)$) with a survival-weighted price. A frame on $R$ alone already makes the average work, so no slice is needed and the target stays $W_m$; the price loses the survival discount. The two certificates agree within one power of $m$ ([[S39753]]).

Use. With the single-block compression [[S39751]] and FSW [[S39600]] it gives TG$'$ ([[S39752]]); this dominates [[S39603]], whose all-block price $c_t$ in $O^{j+1}$ is at least every block's $c_{t,b}$.

Novelty: elementary from S39442 and S4483; round 51 `23-codimension-ladder.md` §0 lists full and computational frames but no frame local to the base.

## Evidence

`attacks/round60-skeleton-uncertainty/11-referee-06-cards.md` §2.1.

## History

- 2026-11-23 created in round 60 by referee 11 (of referee 06's cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
