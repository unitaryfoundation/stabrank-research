---
id: S4190
aliases: [S4190]
kind: theorem
title: classification of 2-way cells for 0/1 targets with the corrected depth-0 family and phases
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0100, S2100]
assumes: []
concludes: []
related: [S2122, S2120, S2121, S2123, S2124, S2126, S3815, S4191]
proofs: [attacks/round30-structure/23-cell-01-rank.md, attacks/round36-referee/referee-N38.md, attacks/round36-referee/Y3-note.md#n1]
referees: [attacks/round36-referee/referee-N43.md]
superseded_by:
tags: [zero-one-target, two-way-cell, local-rank, valuation-pinning, cell-classification, round36]
lean:
statement_sha: d480c9732fe0d824
---

## Statement

Let $C$ be a non-empty set, $\tau_1,\tau_2:C\to\mu_4$, $b_1,b_2\in K$, and suppose $t:=b_1\tau_1+b_2\tau_2$ takes values in $\{0,1\}$ on $C$. This covers every realised $2$-way cell $C=C_T$, $T=\{1,2\}\in\mathcal T$, of $t=\sum_{l=1}^Mb_ls_l\in V\cap\{0,1\}^{2^n}$. Put $\omega=\tau_2/\tau_1$, $C^{(\nu)}=\{x\in C:t(x)=\nu\}$, $\Lambda=R\tau_1+R\tau_2\subseteq R^C$, and $\epsilon:=\min\{e\ge0:\varpi^et\in\Lambda\}$, which is $\epsilon_T(V,t)$ on a cell.

1. **(Rank $1$: $\omega\equiv\omega_0$ on $C$.)** Then $t=(b_1+b_2\omega_0)\tau_1$ on $C$, and $\epsilon=0$.
   - **(1a)** If $b_1+b_2\omega_0=0$, then $t|_C\equiv0$; $\tau_1|_C$ and $\tau_2|_C=\omega_0\tau_1|_C$ are unrestricted, and so is the common value $v_\varpi(b_1)=v_\varpi(b_2)$ when $b_2\ne0$.
   - **(1b)** Otherwise $u:=b_1+b_2\omega_0\in\mu_4$, $t|_C\equiv1$, $\tau_1|_C\equiv u^{-1}$ and $\tau_2|_C\equiv\omega_0u^{-1}$.

2. **(Rank $2$: $\omega$ non-constant on $C$, and $b_1,b_2\ne0$.)** Then $C^{(1)}\ne\emptyset$; $\omega$ takes at most one value on $C^{(0)}$; and for each $\zeta\in\omega(C^{(1)})$ one has $b_1+b_2\zeta\in\mu_4$ and $\tau_1\equiv(b_1+b_2\zeta)^{-1}$ on $\{x\in C^{(1)}:\omega(x)=\zeta\}$. Moreover, after replacing $\tau_l,b_l$ by $\kappa_l\tau_l,\kappa_l^{-1}b_l$ with $\kappa_l\in\mu_4$, and swapping indices if needed, exactly one of the following holds.
   - **(2a)** $(b_1,b_2)=(\frac12,\frac12)$, $\epsilon=2$, $C^{(0)}\ne\emptyset$, $(\tau_1,\tau_2)=(1,1)$ on $C^{(1)}$, and $\tau_2=-\tau_1$ on $C^{(0)}$.
   - **(2b)** $(b_1,b_2)=(\frac{1-i}2,\frac{1+i}2)$, $\epsilon=1$, $(\tau_1,\tau_2)\in\{(1,1),(i,-i)\}$ on $C^{(1)}$, $\omega=i$ on $C^{(0)}$, and $\omega$ never takes the value $-i$.
   - **(2c)** $(b_1,b_2)=(1,\varpi)$, $\epsilon=0$, $C^{(0)}=\emptyset$, and $(\tau_1,\tau_2)$ takes exactly the two values $(-i,1)$, $(i,-i)$ on $C$.

   In all cases $2b_1,2b_2\in R$ and $(v_\varpi(b_1),v_\varpi(b_2))\in\{(-2,-2),(-1,-1),(0,1),(1,0)\}$. So $\min(v_\varpi(b_1),v_\varpi(b_2))\in\{0,-1,-2\}$, if this minimum is negative then $v_\varpi(b_1)=v_\varpi(b_2)$, and no piece of depth at least $3$ lies in such a cell. If $b_1,b_2,\tau_1,\tau_2$ are real, then $|b_1|=|b_2|=\frac12$ and only (2a) occurs.

## Description

Successor of [[S2122]], which round 36 refuted (referees N29, N38). The labels (1a) to (2c) are kept, so citations carry over. What was wrong in S2122, with what changed:

- Sealed (2c), the pair $(-1\pm i,2\mp i)$, is false. $-1\pm i$ is not a unit, and the pair never arises, since $|b_1+b_2\omega|=1$ only at $\omega=1$. The route's Cramer step slips: $\frac{1-i}{-1-i}=i$, $\frac{-2}{-1-i}=1-i$. The true third family has valuations $(0,1)$, not $(0,0)$. Example: $n=1$, $s_1=(1,-1)$, $s_2=(1,i)$, $t=(1,1)=is_1+(1-i)s_2$.
- "$v_\varpi(b_1)=v_\varpi(b_2)$ on every rank-2 cell" is false at minimum $0$, by the same example. It holds at negative minimum.
- Sealed (2b)'s phases on $\{\omega=i\}$ are false: there $t=0$. The route's phases are the right ones.
- The last sentence of sealed (2a) is false: $\tau_1$ may take several values on $C^{(0)}$.
- The real parenthesis $b_1=b_2=\pm\frac12$ holds only after sign normalisation.
- $\epsilon_T(V,t)$ is now defined in the Statement; it was only in route 23.

New: the Statement is local to a set $C$, so it applies to effective two-term sums, and item 1 needs no non-vanishing hypothesis. Neither independence of the $s_l$ nor anything outside $C$ is used.

What users need survives: rank-1 structure (1a), (1b), and $2b_l\in R$ on rank-2 cells, so depth $\ge3$ forces rank $1$. The clause lost is the tie of valuations at depth $0$.

Proof. For $x\in C$, $t(x)=(b_1+b_2\omega(x))\tau_1(x)$, so $b_1+b_2\omega(x)\in\{0\}\cup\mu_4$. Two values $\omega_1\ne\omega_2$ give $b_2$, $b_1$ by Cramer from the two values $u_r\in\{0\}\cup\mu_4$; the table of cases is `attacks/round36-referee/Y3-note.md`, N1.

## Evidence

- `attacks/round30-structure/23-cell-01-rank.md` Theorem 1.3 (item 1, opening of item 2, and Case I of its proof stand).
- `attacks/round36-referee/referee-N38.md`, S2122: counterexamples, clauses that stand, third family.
- `attacks/round36-referee/referee-N29.md`, flags and S3815 notes: the valuation list.
- `attacks/round36-referee/Y3-note.md`, N1: full proof.

## History

- 2026-10-30 created in round 36 by agent Y3 as the successor of S2122.
- 2026-10-30 Created by Y3 as the successor of S2122. attacks/round36-referee/Y3-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N43.md`): Correct. Cramer table and normal forms rechecked row by row; no row is missing, phases, $\epsilon$, valuations and the real case all follow. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
