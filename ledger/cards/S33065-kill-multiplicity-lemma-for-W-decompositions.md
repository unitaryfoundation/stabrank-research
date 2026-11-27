---
id: S33065
aliases: [S33065]
kind: lemma
title: kill multiplicity - in a decomposition of W_m with excess K a Pauli with nonzero X-part stabilizes at most K+1 terms with one sign; Lagrangian classes have size <= 2K+2
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0031]
assumes: []
concludes: []
related: [S32865, S32869, S33063, S0316, S0185]
proofs: [attacks/round52-first-rungs/11-w-stability-adversary.md]
referees: [attacks/round52-first-rungs/23-referee-11.md]
superseded_by:
tags: [W-state, structure, stability, lower-bound]
lean:
statement_sha: b93d39ef91c3fce5
---

## Statement

Let $m\ge3$ and $S$ a set of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $K=|S|-\lceil m/2\rceil$. (i) For every $q=(a,b)\in\mathbb F_2^{2m}$ with $a\ne0$ and every sign $\epsilon$, at most $K+1$ elements $s\in S$ satisfy $\sigma_qs=\epsilon s$. (ii) At most $2K+2$ elements of $S$ have the same Lagrangian $\mathcal L\ne L_Z$. (iii) If $K=0$, then for distinct $s,s'\in S$ with $\mathcal M=\mathcal L(s)\cap\mathcal L(s')$ one has $\dim\mathcal M\le\dim(\mathcal M\cap L_Z)+1$, the signs of $s,s'$ are opposite on $\mathcal M\setminus L_Z$, and two elements with the same Lagrangian both have support dimension $\le1$.

## Description

(i): $\Pi_{-\epsilon\sigma_q}$ kills those terms, and the weighted-$W$ step of `main.tex` (Prop. 3.1's proof) gives $\chi(\Pi_{\pm\sigma_q}W_m)\ge\lceil m/2\rceil-1$. (ii): states with a common Lagrangian are Pauli translates; one $q\in\mathcal L\setminus L_Z$ splits them into two sign classes. (iii): the sign ratio is a character of $\mathcal M$ whose kernel must lie in $L_Z$. Use: count-preserving merges of Pauli-translate families raise dimension by at most $\log_2(2K+2)$ and never apply to optimal decompositions; in particular line 09's gadget families cannot be merged to higher dimension. The lemma says nothing about terms whose Lagrangians meet only inside $L_Z$ (the round-52 wall).

## Evidence

`attacks/round52-first-rungs/11-w-stability-adversary.md` Section 1.5.

## History

- 2026-11-21 created in round 52 (wave 2) by line 11.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/23-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
