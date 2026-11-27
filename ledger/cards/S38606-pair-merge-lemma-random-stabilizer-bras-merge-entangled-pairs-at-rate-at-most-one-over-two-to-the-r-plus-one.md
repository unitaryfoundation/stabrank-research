---
id: S38606
aliases: [S38606]
kind: theorem
title: Pair-merge lemma - a uniform stabilizer bra on the block maps two stabilizer states with different R-slice spaces to parallel nonzero states with probability at most 1/(2^min(r,r') + 1); Pauli partners (P tensor I) t merge with probability exactly (1 - p_t)/(2^r + 1)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S38331, S38605]
assumes: []
concludes: []
related: [S38330, S38334, S38607, S38500]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [merge, random-bra, symplectic, entanglement]
lean:
statement_sha: edb0a38414b8d723
---

## Statement

Let $C$ ($|C|=m$) and $R$ be disjoint qubit sets and $\sigma$ a uniformly random stabilizer state on $C$. For a stabilizer state $t$ on $C\cup R$ with stabilizer group $G_t$, let $r_t$ be its entanglement across $C|R$, $L_t$ (resp. $L^R_t$) the group of Paulis $g$ on $C$ (resp. on $R$) with $\pm g\otimes I\in G_t$ (resp. $\pm I\otimes g\in G_t$), viewed in $\mathbb F_2^{2m}$ (resp. $\mathbb F_2^{2|R|}$), $Y_t$ the span of its slices $(\langle x|_C\otimes I)t$, and $p_t=\Pr_\sigma[\langle\sigma|_Ct=0]$. Then:
(a) the reduction $((S_\sigma\cap L_t^\perp)+L_t)/L_t$ of the Lagrangian $S_\sigma$ of $\sigma$ is a uniformly random Lagrangian of $L_t^\perp/L_t$, also conditionally on the event $\langle\sigma|_Ct=0$ and on its complement; when $\langle\sigma|_Ct\ne0$ its stabilizer group is a Lagrangian containing $L^R_t$ whose quotient by $L^R_t$ is the image of that reduction under the symplectic isomorphism $L_t^\perp/L_t\to(L^R_t)^\perp/L^R_t$ induced by $G_t$;
(b) if $t'$ is a stabilizer state on $C\cup R$ with $Y_{t'}\ne Y_t$, then $\Pr_\sigma[\langle\sigma|_Ct,\ \langle\sigma|_Ct'\text{ are nonzero and parallel}]\le\frac1{2^{\min(r_t,r_{t'})}+1}$;
(c) if $r_t\ge1$ and $t'=(P\otimes I)t$ for a Pauli $P$ on $C$ whose class lies in $L_t^\perp\setminus L_t$, then $Y_{t'}=Y_t$, $\langle\sigma|_Ct'=0$ iff $\langle\sigma|_Ct=0$, and $\Pr_\sigma[\langle\sigma|_Ct,\langle\sigma|_Ct'\text{ nonzero and parallel}]=\frac{1-p_t}{2^{r_t}+1}$.

## Description

Proof sketch of the steps (full proof in the file). (a) For $g_C\otimes g_R\in G_t$ with $g_C\in S_\sigma$, $g_R$ stabilizes $\langle\sigma|t$ up to sign; counting with $\pi_C(G_t)=L_t^\perp$, $\ker\pi_C=L^R_t$ and symplectic reduction gives a Lagrangian. The stabilizer of $L_t$ in $\mathrm{Sp}_{2m}(\mathbb F_2)$ contains, for a splitting $L_t\oplus M\oplus L'$, every $\phi\in\mathrm{Sp}(M)$ extended by the identity; realized by a Clifford corrected by a Pauli, it preserves the uniform measure and the kill event (which depends only on $S_\sigma\cap L_t$ and its signs, S38331(i)) and acts on the reduction by $\phi$; $\mathrm{Sp}(M)$ is transitive on Lagrangians. (b) Equal unsigned $R$-local groups with different signs give orthogonal slice spaces. Otherwise some $Q$ lies in one $R$-local group and not the other; a merge forces $Q$ into the other term's Lagrangian, i.e. a fixed nonzero vector into a uniform Lagrangian of a $2r$-dimensional space: probability $\frac1{2^r+1}$, with $r\ge\min$. (c) $\langle\sigma|Pt=\langle P\sigma|t$; kill events agree because $P$ commutes with $L_t$; parallel iff the class of $P$ lies in the reduction (else an element of $S_\sigma\cap L_t^\perp$ anticommuting with $P$ separates the two images by its $R$-partner's eigenvalue); then (a).

Meaning. One pair at a time, merges under bra distributions fixed in advance live at the kill scale $2^{-r}$ (S38331); only pairs with equal slice spaces escape, and among those closed families of Pauli partners are seen at the product rate $\frac13$ by S38607(iii).

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.3; on $T\otimes T$ no pair of terms are Pauli partners and the merge rate is $0$ (§1.5).

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
