---
id: S0703
aliases: [S0703]
kind: proposition
title: adjoining, Pauli splitting and disjoint supports are glue bounds - gamma = k_0, gamma <= 2, gamma = 0
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0540, S0563, S0700, S0701]
assumes: []
concludes: []
related: [S0541, S0205, S0543]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [lattice, a-max, splitting, glue, Pauli]
lean:
statement_sha: ebebd8bb67b1637f
---

## Statement

(i) If $s\notin W'$ is a stabilizer state then $\gamma(W',\mathbb Q(i)s)=k_0(W',s)$ ([[S0540]]). (ii) If $P$ is a Hermitian Pauli with $PV=V$ and $V_\pm=\frac12(1\pm P)V$ ([[S0563]]), then $\gamma(V_+,V_-)\le2$. (iii) If $W'$ and $W''$ have disjoint supports then $\gamma(W',W'')=0$. With [[S0701]] these give [[S0540]], [[S0563]] and [[S0543]] respectively.

## Description

(i) $L_{\mathbb Q(i)s}=Rs$; if $y'+cs\in\varpi^kR^{2^n}$ with $k\ge1$ and $y'$ primitive then $c$ is a unit and $s\equiv-c^{-1}y'$; conversely a congruence $s\equiv t\pmod{\varpi^k}$, $t\in L_{W'}$, makes $t$ primitive. (ii) $P$ is monomial with entries in $\mu_4$, so $y'+y''\in\varpi^kR^{2^n}$ implies $y'-y''=P(y'+y'')\in\varpi^kR^{2^n}$, hence $2y'\in\varpi^kR^{2^n}$ and $k\le2$ for primitive $y'$. (iii) $y'+y''\equiv0\pmod\varpi$ with disjoint supports forces $y'\equiv0$. The glue is thus the common currency of the three ways round 28 bounded $a_{\max}$ from above.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Corollary 2.2.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 3): (i) $\gamma=k_0$ exactly (symmetric form of S0701(1) with $y''=cs$, $c$ a unit), (ii) $\gamma\le2$, (iii) $\gamma=0$ re-derived. Fix: S0543 moved from `uses` to `related` (its bound is a consequence of (iii), not an ingredient); S0540 kept for the symbol $k_0$, S0563 for the stabilizer-spannedness of $V_\pm$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
