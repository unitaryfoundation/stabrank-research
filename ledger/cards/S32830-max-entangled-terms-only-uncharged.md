---
id: S32830
aliases: [S32830]
kind: theorem
title: W product - (a-1+K_a)|T| >= a ceil(b/2) + K_a gamma(a-2,b) - |T_max|, only the terms of Schmidt rank 2^(a-1) across L|R are uncharged
status: refereed
priority: high
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0326, S0317, S0318, S0363, S0367]
assumes: []
concludes: []
related: [S0368, S0336, S0320, S0350, S32831]
proofs: [attacks/round52-first-rungs/02-fixed-a-slope.md, attacks/dicke-program/proofs/separability_3b/REPORT.md]
referees: [attacks/round52-first-rungs/05-referee-02.md]
superseded_by:
tags: [W-state, lower-bound, structure]
lean:
statement_sha: d47de26b8416dd00
---

## Statement

Let $a\ge3$, $b\ge1$, $B=\lceil b/2\rceil$, $K_a=(2^{a-1}-1)2^a$, and let $T\subseteq\mathcal D(a,b)$ ([[S0326]]) be a decomposition of $\psi_{a,b}$ ([[S0301]]). Let $T_{\max}$ be the set of $s\in T$ of Schmidt rank $2^{a-1}$ across the cut between the first $a$ and the last $b$ qubits; equivalently, the $L$-support of $s$ is the set of all odd-weight strings of $\mathbb F_2^a$ and no Hermitian Pauli acting on the first $a$ qubits only with nonzero $X$-part fixes $s$ up to sign. Then
$$(a-1+K_a)\,|T|\ \ge\ aB+K_a\,\gamma(a-2,b)-|T_{\max}|,\qquad\text{so}\qquad |T|\ \ge\ B+\frac{B-|T_{\max}|}{a-1+K_a}.$$
Consequently every decomposition of $\psi_{a,b}$ into stabilizer states of Schmidt rank less than $2^{a-1}$ across that cut has at least $(1+\frac1{a-1+K_a})B$ terms. At $a=3$: $26|T|\ge27B-|T_{\max}|$.

## Description

Lemma 1, Lemma 2 and Theorem 3 of `02-fixed-a-slope.md`. Proof: the row count of `quadratic_weight2.tex` gives $\sum_s m_s\ge aB$ ($m_s$ the number of rows $e_i$ in the $L$-support), so at most $a(|T|-B)$ terms are absent from some row. The pigeonhole of the report (Proposition 4, the general-$a$ form behind [[S0367]]) with the cap [[S0363]] gives at most $K_a(|T|-\gamma(a-2,b))$ terms with an $L$-local $X$-symmetry. Every remaining term has full $L$-support and no such symmetry, which by the slice structure (slices pairwise Pauli translates in a common Lagrangian basis, a linear map $\ell_s$ on the direction space) is Schmidt rank $2^{a-1}$. Then $\gamma(a-2,b)\ge B$ ([[S0318]], [[S0317]]). The general case of the class statement uses $\Pi^-_{Z_L}\Pi^-_{Z_R}$, which acts on each side separately and so does not raise Schmidt rank.

Compared with [[S0367]] ($49|T|\ge51B-2|T_E|$ at $a=3$): the entangled terms on two-point $L$-supports (Schmidt rank $2$), which $T_E$ contains, are now charged by the row count, and the result holds for every $a$. The class of decompositions with all Schmidt ranks at most $2$ at $a=3$ contains the class $T_E=\emptyset$ and gets $\frac{27}{26}\lceil b/2\rceil$. What is left open is a bound on $|T_{\max}|$ ([[S32831]]).

## Evidence

`attacks/round52-first-rungs/02-fixed-a-slope.md` (Section 1.1 to 1.3); the pigeonhole and cap from `attacks/dicke-program/proofs/separability_3b/REPORT.md` (Propositions 1 and 4). Sanity: the block decompositions at $(3,3)$ and $(3,6)$ have $T_{\max}=\emptyset$ and satisfy the inequality with room.

## History

- 2026-11-21 created in round 52 by line 02; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/05-referee-02.md (fixes listed there).
