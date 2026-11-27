---
id: S33251
aliases: [S33251]
kind: theorem
title: reduction - the pure case S32940 with eps gives lambda(3) >= 1/2 + 5 eps / 61; so S32940 is equivalent to R1, and pi(b) <= gamma(3,b) + (56/5)(gamma(3,b) - ceil(b/2))
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0030, S0326, S0350, S32800, S33250]
assumes: [S32940]
concludes: [S32804]
related: [S32805, S32806, S32807, S33252]
proofs: [attacks/round52-first-rungs/14-pure-case-adversary.md]
referees: [attacks/round52-first-rungs/28-referee-14.md]
superseded_by:
tags: [W-state, lower-bound, reduction, entangled-terms]
lean:
statement_sha: 886b166d1c1f6be3
---

## Statement

Let $\pi(b)$ be the least number of terms of $\mathcal D(3,b)$ with rank-$4$ reduced state on the $W_3$ qubits whose span contains $\psi_{3,b}$. Then $\pi(b)\le\gamma(3,b)+\frac{56}5(\gamma(3,b)-\lceil b/2\rceil)$ for $b\ge3$. Hence if [[S32940]] holds with constants $\varepsilon,C$ ($\pi(b)\ge(\frac12+\varepsilon)b-C$), then $\gamma(3,b)\ge(\frac12+\frac{5\varepsilon}{61})b-\frac{5C}{61}$ and $\lambda(3)\ge\frac12+\frac{5\varepsilon}{61}$.

## Description

Route file Section 2.2, Theorem 2. Take an optimal decomposition over $\mathcal D(3,b)$ ([[S0326]]); [[S32800]] (Theorem A) bounds its terms of Schmidt rank at most 2 by $\frac{56}5$ times the excess; [[S33250]] replaces each by two pure terms. Since R1 trivially implies S32940, the two are equivalent; the unrestricted first form of S32807 lies between them and is equivalent too. This answers the Description of [[S32940]] ("the converse is unknown"). Also $\pi$ is subadditive, so $\lambda_{\rm pure}=\lim\pi(b)/b$ exists, with $\lambda(3)\le\lambda_{\rm pure}\le\frac{61}5\lambda(3)-\frac{28}5$; in particular $\lambda_{\rm pure}=\frac12$ iff $\lambda(3)=\frac12$. Like [[S32806]], this localises R1 rather than weakening it: a proof of S32940 may assume every term is a Clifford encoder, but it is a proof of R1.

## Evidence

`attacks/round52-first-rungs/14-pure-case-adversary.md`, Lemma 0 (subadditivity) and Theorem 2.

## History

- 2026-11-21 created in round 52 by line 14.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/28-referee-14.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
