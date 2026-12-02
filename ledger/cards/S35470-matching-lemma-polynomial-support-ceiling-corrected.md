---
id: S35470
aliases: [S35470]
kind: theorem
title: matching lemma and polynomial support ceiling, corrected - chi(g) >= ceil(nu/2) on a layer, S_k(K) <= k!(2K)^k, exponent chain for k >= 2, N(K) <= 384 K^3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0030, S33171]
assumes: []
concludes: []
related: [S35260, S34730, S34739, S35211, S0311]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: [attacks/auto-S32941-referee-bra-count/referees.md#02-referee-s35470]
superseded_by:
tags: [Dicke, third-layer, support-rank, matching, polynomial]
lean:
statement_sha: ef4412fc97ca6765
---

## Statement

Let $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$. For $k\ge0$ and $K\ge1$ let $S_k(K)$ be the supremum, over all $n$ and all nonzero $g\in\mathbb C^{2^n}$ supported in $\Lambda_k$ with $\chi(g)\le K$, of $|\operatorname{supp}g|$, and let $\beta_k=\limsup_{K\to\infty}\log S_k(K)/\log K$. For such $g$ let $\nu(g)$ be the largest number of points of $\operatorname{supp}g$ whose supports are pairwise disjoint. Then:
(a) $\chi(g)\ge\lceil\nu(g)/2\rceil$ for every $k\ge1$;
(b) $S_k(K)\le2kK\,S_{k-1}(K)$ for $k\ge1$, hence $S_k(K)\le k!\,(2K)^k$, and $S_1(K)=2K$;
(c) $\beta_0=0$, $\beta_1=1$, and $1\le\beta_{k-1}\le\beta_k\le\beta_{k-1}+1\le k$ for every $k\ge2$;
(d) with $E_n=\{x:|x|\equiv3\pmod4,\ |x|\ge7\}$: if $f$ is a linear combination of at most $K$ stabilizer states on $n$ qubits that vanishes on $E_n$, then $f$ is nonzero on at most $S_3(2K)\le384K^3$ points of $\Lambda_3$.

## Description

Replaces [[S35260]] only if the Statement of S35260 asserts the exponent chain $1\le\beta_{k-1}$ at $k=1$ (false: $S_0\equiv1$ gives $\beta_0=0$); otherwise discard this card. Content and proof are line 02's (round 53), checked line by line by referee 08.

Proof. (a) Points $x^1,\dots,x^m$ of $\operatorname{supp}g$ with disjoint supports $X_t$ give the injective linear map $\phi(y)=\sum_ty_t\mathbf 1_{X_t}$ with $|\phi(y)|=k|y|$, so $g\circ\phi=\sum_tg(x^t)|e_t\rangle$; restriction to a flat does not increase $\chi$ (Pauli projectors, a Clifford permutation, $\langle0|$ on the spare qubits), and the weighted $W$ bound [[S33171]] gives $\lceil m/2\rceil$. (b) The vertex set $U$ of a maximum matching of the support hypergraph has $|U|=k\nu\le2kK$ and meets every edge; the link of $u$ is the support of $\langle1|_ug$, a $\Lambda_{k-1}$-vector of rank $\le K$, so $|\operatorname{supp}g|\le|U|\,S_{k-1}(K)$. Induct from $S_0=1$; $W_{2K}$ ([[S0030]]) gives $S_1(K)\ge2K$. (c) $S_k(K)\ge2^kK$ by placing $K$ copies of $(|01\rangle+|10\rangle)^{\otimes k}$ on disjoint qubits, $S_{k-1}\le S_k$ via $g\mapsto g\otimes|1\rangle$, and (b). (d) Replace each state by its odd part $\frac12(1-Z^{\otimes n})s$; for odd $s$, $s\mathbf 1_M=\frac12(s+iS^{\otimes n}s)$ with $M=\{|x|\equiv3\ (4)\}$; so $f\mathbf 1_M$ has rank $\le2K$, is supported on $\Lambda_3$ and equals $f$ there; apply (b): $3!\,(4K)^3=384K^3$.

Lines 01 (S35223) and 04 (S35343) of round 53 prove $N(K)=O(K^3)$ independently; line 04's constant $16K(K+1)(2K+1)$ is smaller. Part (d) is PG$(3)$ ([[S34739]] asks for $\beta<3$), the borderline: with [[S34740]] it gives only a linear bound on $\chi(D^n_3)$.

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Sections 1.1 and 1.3 (Lemmas R, W, F, 1.2, 1.3, Theorem 1.4, Corollary 1.5); `attacks/round53-pg/08-referee-02.md`, Section 1.1 and fix (F1).

## History

- 2026-11-22 created by referee 08 of round 53 as the corrected form of S35260 (exponent chain restricted to $k\ge2$; $\beta_0=0$, $\beta_1=1$ stated). Status proved: the proof is line 02's; referee 08 checked it but wrote this Statement, so a further referee is needed for refereed.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 refereed by agent E's fresh referee (claim S32941/S35470, PR 68): `attacks/auto-S32941-referee-bra-count/referees.md#02-referee-s35470`, verdict Correct, with wording issues only and no gap. The report re-derives Lemma R (restriction to an injective affine image), (a) via [[S33171]] with $\zeta=0$, (b) by induction, the exponent chain for $k\ge2$, and (d) through the sieve $\frac12(s+iS^{\otimes n}s)$ with $384=3!\cdot4^3$. It notes that the factor $2$ in $S_3(2K)$ is needed: one sieve stabilizer state is nonzero on $20>S_3(1)=8$ weight-3 points. Wording: (1) $S_1(K)=2K$ holds for integers $K\ge1$. (2) The Description's adoption rule ("discard unless S35260's Statement asserts the chain at $k=1$") was not followed. S35260's Statement has no exponent chain, but keeping this card is harmless, since its Statement contains S35260's and adds the corrected chain; read the Description as "supersedes S35260".
