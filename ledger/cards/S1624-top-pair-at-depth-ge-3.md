---
id: S1624
aliases: [S1624]
kind: proposition
title: a same-flat top pair at depth >= 3 - valuation pattern of the pair sum, the level-1 supports sum to the odd set H_1 xor H_2, and levels 1-2 carry the agreement set
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S1622, S4200]
assumes: []
concludes: []
related: [S0110, S0144, S0347, S1160, S1181, S1623]
proofs: [attacks/round30-structure/01-bounded-depth.md]
referees: [attacks/round30-structure/10-referee-01.md]
superseded_by:
tags: [Dicke, 2-adic, F2, structure]
statement_sha: cb169945cad7cab2
---

## Statement

In the setting of [[S1622]] let $D\ge3$ and $I_0=\{1,2\}$. Then $A_1=A_2=:A$; let $q=q'_2-q'_1:A\to\mathbb Z_4$ be the phase difference of the normal-form pieces $s'_j=i^{q'_j}\mathbf 1_A$, and $G=\{q\equiv0\}$. Then (a) with $g_j=1+\varpi^3z_j$ the normal-form units of the two terms, $g_1s'_1+g_2s'_2=g_1s'_1(1+\rho\,i^q)$ with $\rho=g_2/g_1\equiv1\pmod{\varpi^3}$ has valuation exactly $1$ on $\{q\text{ odd}\}=H_1\triangle H_2$, exactly $2$ on $G$, and $\ge3$ on $\{q\equiv2\}$; (b) $\sum_{j\in I_1}\mathbf 1_{A_j}=\mathbf 1_{H_1\triangle H_2}$, which is $0$, $\mathbf 1_A$ or the indicator of a hyperplane coset of $A$; (c) $\sum_{j\in I_1}\mathbf 1_{H_j}+\sum_{k\in I_2}\mathbf 1_{A_k}=\mathbf 1_G+\mathbf 1_{H_1\triangle H_2}(\mathbf 1_{Q_1}+\mathbf 1_{Q_2})$. In particular, for an even pair ($H_1=H_2$) with $I_1=\emptyset$, $\sum_{I_2}\mathbf 1_{A_k}=\mathbf 1_{A\setminus(Q_1\triangle Q_2)}$.

## Description

Proof: (0) with two terms gives $A_1=A_2$. (a) $1+\rho i^c\equiv1+i^c\pmod{\varpi^3}$; $v(2)=2$, $v(1\pm i)=1$, $1-\rho\in\varpi^3R$. (b) is relation (1), with $H_1\triangle H_2=\{\ell_1+\ell_2=1\}$ for the affine odd digits $\ell_j$. (c): in relation (2) the top terms are $\ell_1+\ell_2+B_1+B_2+1$ on $A$ ($e_2(A,A)=\mathbf 1_A$); on $\{\ell_1=\ell_2\}$, $q=2(B_2-B_1)$ and the sum is $\mathbf 1_G$; on $\{\ell_1\ne\ell_2\}$ it is $B_1+B_2$. $G=A\setminus(Q_1\triangle Q_2)$ when $H_1=H_2$.

Reading: at depth $2$ the agreement set of the sieve pair plus the next class is the target ([[S1160]]: $\mathbf 1_{\{|x|\equiv2(4)\}}$ plus the higher mod-4 layers). At depth $\ge3$ the same agreement set must instead be an $\mathbb F_2$-sum of the level-2 supports (and the level-1 odd parts), with no target in between: a deep even top pair forces its agreement set to have flat rank $\rho_2(\mathbf 1_G)\le|I_1|+|I_2|$ (by (c), the $H_j$ being flats or empty). The generalisation of route 29's Remark 2.6 (profile E0 at $(7,2)$, where slices force $D\in\{3,4\}$) to every $n$ without slice information; the depth itself is not bounded by (a)-(c).

## Evidence

`attacks/round30-structure/01-bounded-depth.md` Proposition 3.2.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct after fix by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): (a) to (c) re-derived from relations (0) to (2). Statement fix before the first build (undefined symbols): old "Then (a) $g_1s'_1+g_2s'_2=g_1s'_1(1+\rho\,i^q)$ with $\rho\equiv1\pmod{\varpi^3}$ has", new "Then (a) with $g_j=1+\varpi^3z_j$ the normal-form units of the two terms, $g_1s'_1+g_2s'_2=g_1s'_1(1+\rho\,i^q)$ with $\rho=g_2/g_1\equiv1\pmod{\varpi^3}$ has". Status set to refereed.
- 2026-10-30 Round 36: uses level relations (0) to (2) only, which are (L0) to (L2) of S4200. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
