---
id: S38640
aliases: [S38640]
kind: lemma
title: At a stall every rank-preserving admissible map is injective on the span up to Delta dimensions, and the W identities supply only the one coefficient vector c
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38501, S38502, S38250, S38253, S38332]
proofs: [attacks/round59-bk-star/02-entangled-regime.md]
referees: [attacks/round59-bk-star/08-referee-02.md]
superseded_by:
tags: [W-tower, admissible-map, collapse, kernel, stall]
lean:
statement_sha: 3c39eadccb1acd04
---

## Statement

Let $\Psi\ne0$ be a vector on qubits $R$, $C$ a disjoint block of $m$ qubits, $\Phi=W_m\otimes\Psi$, and $\Phi=\sum_{t\in T}c_tt$ with $T$ a finite set of stabilizer states on $C\cup R$, $c_t\ne0$, $V=\mathrm{span}\,T$. Call a linear map $F$ from vectors on $C\cup R$ to vectors on some qubit set *admissible* if it sends every stabilizer state to a stabilizer state or $0$. (a) Every admissible $F$ satisfies $\chi(F\Phi)\le\dim F(V)$; if $T$ is linearly independent and $\chi(F\Phi)\ge\chi(\Psi)$, then $\dim(V\cap\ker F)\le|T|-\chi(\Psi)$. (b) $\Phi\in W_m\otimes\mathbb C^{2^{|R|}}$ holds iff $\sum_tc_t(\langle\phi|_C\otimes I)t=0$ for every vector $\phi$ on $C$ orthogonal to $W_m$.

## Description

(a) $F(V)$ is spanned by the nonzero $Ft$, so it has a basis of stabilizer states, and it contains $F\Phi$. (b) is linearity. Meaning: at a stall ($|T|<(1+\delta)\chi(\Psi)$, $T$ optimal) every rank-preserving admissible map (unit bras, two-point and flat bras with one unit, twisted contractions with any Pauli on $R$, controlled-Pauli maps, restrictions to sub-blocks, compositions with Cliffords and Pauli projectors on $R$) has kernel at most $\Delta<\delta\chi(\Psi)$ on $V$. So BK$^*_{\dim}$ (round 59 brief, remark 1) at a stalling decomposition is a contradiction, not a checkable property, and the W identities give, for each map, only the one relation $\sum_tc_tFt=F\Phi$, never a kernel vector of a rank-preserving map. The $\delta'|T|$ kernel vectors needed for BK$^*_{\dim}$ must come from the stabilizer structure of the terms.

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §1.1 (Lemma 1).

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
