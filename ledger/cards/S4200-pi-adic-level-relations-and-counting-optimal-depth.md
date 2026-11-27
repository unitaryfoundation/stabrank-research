---
id: S4200
aliases: [S4200]
kind: theorem
title: closed route, pi-adic level relations and level counting for 0/1 targets; depth <= 1 forces r >= rho_2; at k = 2 the counts are met by r = n/2 + O(log n) at depth 2 or 3 and by O(n^(2^(1 - floor(D/2)))) at depth D; optimal decompositions at five cells have depth >= 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S0341, S0371, S4230]
assumes: []
concludes: []
related: [S0346, S0347, S0054, S0164, S0165]
proofs: [writeup/series/08f_filtration.tex, writeup/series/08b_obstructions_analytic.tex, attacks/round29-depth/42-referee-29.md, attacks/round29-depth/40-referee-37.md, attacks/round36-referee/referee-N44.md]
referees: [attacks/round36-referee/referee-N49.md]
superseded_by:
tags: [Dicke, obstruction, closed-route, 2-adic]
lean:
statement_sha: 4d68f38040ab75b8
---

## Statement

Let $f\ne0$ be a $0/1$ vector of length $N=2^n$ and $\bar f$ the same vector in $\mathbb F_2^N$. Write a decomposition $f=\sum_{i\le r}c_is_i$, $c_i\in\mathbb Q(i)^\times$, into primitive stabilizer states $s_i=i^{q_i}\mathbf 1_{A_i}$ with depth $D=-\min_iv_\pi(c_i)$, $\pi=1+i$, levels $\lambda_i=v_\pi(c_i)+D$ and $I_j=\{i:\lambda_i=j\}$, in normal form: after multiplying each $s_i$ by a power of $i$, $\pi^Df=\sum_i\pi^{\lambda_i}(1+\pi^3z_i)s_i$ with $v_\pi(z_i)\ge0$. Each $s_i$ has the digit sets $A_i$, a hyperplane or trivial $H_i$, and a quadric $Q_i$ with $s_i=\mathbf 1_{A_i}+i\pi\mathbf 1_{H_i}+i\pi^2\mathbf 1_{Q_i}-\pi^3\mathbf 1_{H_i\cap Q_i}$. Then $D\ge0$, and in $\mathbb F_2^N$:

- (L0) $\sum_{i\in I_0}\mathbf 1_{A_i}=[D=0]\,\bar f$;
- (L1) if $D\ge1$, $\sum_{i\in I_0}\mathbf 1_{H_i}+\sum_{i\in I_1}\mathbf 1_{A_i}=[D=1]\,\bar f$;
- (L2) if $D\ge2$, $\sum_{i\in I_0}(\mathbf 1_{H_i}+\mathbf 1_{Q_i})+\sum_{\{i,k\}\subseteq I_0}\mathbf 1_{A_i\cap A_k}+\sum_{i\in I_1}\mathbf 1_{H_i}+\sum_{i\in I_2}\mathbf 1_{A_i}=[D=2]\,\bar f$.

Consequently: (1) if $D\le1$ then $r\ge\rho_2(\bar f)$; (2) if $D=2$ then $\bar f$ is a sum over $\mathbb F_2$ of at most $r(r+3)/2$ indicators of flats and quadrics of flats; (3) for every $D$, $\bar f$ is a sum of indicators of intersections of at most $2^{\lfloor D/2\rfloor}$ of the $4r$ sets $A_i,H_i,Q_i,H_i\cap Q_i$; (4) for $f=\delta_{n,2}$ these inequalities are satisfied by every $r\ge r_D(n)$ with $r_0=r_1=\rho_2(\delta_{n,2})\le n^2/8+O(n\log n)$, $r_2=r_3=n/2+O(\log n)$, and $r_D=O(n^{2^{1-\lfloor D/2\rfloor}})$ for $D\ge4$, so no lower bound deduced from them by counting sets exceeds these functions.

Moreover, for $f=\delta_{n,k}$: at $(5,2)$, $(6,2)$, $(5,3)$, $(6,3)$, $(7,3)$ every optimal decomposition, that is every decomposition with $r=\chi(D^n_k)$ terms, has depth $\ge2$, and the known optimal decompositions have depth exactly $2$; and at $(7,2)$ every decomposition with at most five terms has depth $\ge2$.

## Description

Successor of [[S0346]]. The fix: S0346 said "every minimal decomposition" at the five cells, and the proof compares $\rho_2$ with $\chi$, so it covers only $r=\chi$. Counterexample to the sealed text (referee N44): the ten point masses of $\delta_{5,2}$ are an irredundant decomposition of depth $0$, with $r=10\ge\rho_2=3$. Here the clause says optimal. Items (1) to (4) and the $(7,2)$ clause are unchanged, and keep their numbers.

Two widenings, both for exact re-pointing. First, the preamble and items (1) to (3) hold for every nonzero $0/1$ vector, not only $\delta_{n,k}$. The proofs in Note 8f use of $\delta$ only that it is integral and $\bar\delta=\mathrm{red}(\delta)$: route 42 records this for the level relations, route 40 for item 3. [[S1182]], [[S1346]], [[S1349]], [[S1429]], [[S1622]] apply them to general $0/1$ targets. $D\ge0$ because $f\in\pi R^N$ is impossible for a nonzero $0/1$ vector. Second, the level relations of Note 8f Theorem 2 are sealed as (L0) to (L2). S0346 kept them in its proof only, though [[S0347]], [[S1180]], [[S1182]], [[S1622]], [[S1623]], [[S1624]] cite them. Where a user says "relation (0), (1), (2) of S0346", read (L0), (L1), (L2).

Proof: Note 8f Lemma 1 (digits, normal form), Theorem 2 (the level relations, with the carry term $\sum\mathbf 1_{A_i\cap A_k}$), Theorem 4 (items 1 to 4; the bound on $\rho_2(\delta_{n,2})$ in item 4 is Note 8b Proposition 3), Corollary 5 (the last paragraph, with "minimal" read as optimal: the proof uses $\rho_2=3,4,3,3,5$ against $\chi=2,3,2,2,3$, and $\rho_2(\delta_{7,2})\ge6$). An optimal decomposition has independent terms, so coefficients in $\mathbb Q(i)$ (Note 8b Lemma 1). The known optimal decompositions are the sieve pairs, with a point at $(6,2)$ and $(7,3)$, and their $X^{\otimes n}$ images; their coefficients have valuations $-2$ and $0$.

The counting route is closed at depth $\ge2$; what it leaves is the structure of level zero, used in [[S0347]]. Farrokh's exact-residual program ([[S0054]], [[S0164]], [[S0165]]) is the same filtration at $k=5$ with optimality as the extra input.

## Evidence

`writeup/series/08f_filtration.tex` (Lemma 1, Theorems 2 and 4, Corollary 5; its abstract and Corollary 5 still say "minimal"); `writeup/series/08b_obstructions_analytic.tex` (Lemma 1, Proposition 3). Referee checks: `attacks/round36-referee/referee-N44.md` (digit identity, level relations 0 to 2, carry lemma, item 4's arithmetic, Note 8b Proposition 3's recursion); `attacks/round29-depth/42-referee-29.md` section (a), level relations for any integral target; `attacks/round29-depth/40-referee-37.md` section S1346 Step 1, item 3 for every $f\in R^{2^n}$. Script as in S0346: `attacks/dicke-program/proofs/filtration_levels.py`.

## History

- 2026-10-30 created in round 36 by agent Y4 as the successor of [[S0346]] (`attacks/round36-referee/Y4-report.md`).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N49.md`): Correct. Digit identity, unit lemma, (L0) to (L2), items 1 to 4, carry lemma and the optimal-depth clauses rechecked, for any nonzero $0/1$ target. |
- 2026-10-31 Takes the values and $(\rho_2,\chi)$ pairs only (N49), which stand in S4230; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
