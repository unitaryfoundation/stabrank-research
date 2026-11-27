---
id: S36513
aliases: [S36513]
kind: proposition
title: restricted loneliness is the target - the statement that every decomposition of W_a (x) W_b with at most N terms has with probability eta a restricted lonely term of dimension D is equivalent to gamma > N above the S35822 threshold and implies gamma > N/2 whenever eta > N^2 2^(-D)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S35822, S36512]
assumes: []
concludes: []
related: [S1125, S36093, S36092, S35610, S36514, S36515]
proofs: [attacks/round55-beyond-linear/02-random-restrictions.md]
referees: [attacks/round55-beyond-linear/08-referee-02.md]
superseded_by:
tags: [barrier, restatement, restriction, second-layer, W-state, NORM-BASED]
lean:
statement_sha: 14952c29bc9bd89a
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$, $D_W(N)=2+12\sqrt{32N\log_2(64N)}$, and fix a probability distribution $\mathcal D$ on subsets $R$ of the qubits. For $N\ge1$, $D\ge4$, $\eta>0$ let $\mathrm{LR}(N,D,\eta)$ be: every decomposition $T$ of $W_a\otimes W_b$ with $|T|\le N$ satisfies, with $\mathcal D$-probability $\ge\eta$, that the merged restriction of $T$ to $x_R=0$ contains a term of support dimension $\ge D$ sharing no Hermitian Pauli of $X$-weight $\ge3$ with any other term whose support meets its own. Then (i) $\gamma(a,b)>N$ implies $\mathrm{LR}(N,D,\eta)$; (ii) if $D>D_W(N)$, $\mathrm{LR}(N,D,\eta)$ implies $\gamma(a,b)>N$; (iii) if $\eta>N^22^{-D}$, $\mathrm{LR}(N,D,\eta)$ implies $\gamma(a,b)>N/2$.

## Description

The mandatory restatement check of round 55 for the random-restriction line, proved: target (a) of the brief ("with positive probability a term of dimension $n^{1/2+\epsilon}$ becomes lonely") is, as a statement about all decompositions of bounded size, the lower bound itself, in every range of parameters. (i) is vacuous truth, (ii) is [[S35822]] applied to the restricted decomposition (its proof uses only terms meeting the face), (iii) applies the twin padding [[S36512]] to a hypothetical decomposition with $\le N/2$ terms. The same proof covers the dichotomy "lonely, or all restricted partnerships single-partner or cut type" (a twin is neither). Consequence: a random-restriction mechanism must use a property of the decomposition that padding destroys, such as optimality or split-reducedness ([[S36514]]); whether a constant-factor robust padding survives split reduction is [[S36515]]. Compare round 53's UD (S35610), which padding also showed to be global.

## Evidence

`attacks/round55-beyond-linear/02-random-restrictions.md`, Section 1.4 (Corollary D1) and 1.7.

## History

- 2026-11-22 created in round 55 by line 02.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
