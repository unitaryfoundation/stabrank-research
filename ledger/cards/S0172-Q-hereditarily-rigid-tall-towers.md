---
id: S0172
aliases: [S0172]
kind: question
title: do hereditarily rigid tall towers exist (rank-attaining depth e with fewer than 2^(e/2) deep pieces)?
status: deprecated
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0164, S0165, S0169]
related: [S0171, S0168, S0057, S0106]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: []
superseded_by: S0383
tags: [exact, 2-adic, question, exchange]
statement_sha: ad737e82b619aaaa
---

## Statement

Is there, for arbitrarily large $e$, a rank-attaining exact decomposition of some integral target with 2-adic depth $e$ whose deep web has $|W_{e-1}|<2^{e/2}$ pieces (equivalently, a nested chain of classes with rank-attaining carries, [[S0169]], of length $e$ on fewer than $2^{e/2}$ pieces)?

## Description

The obstruction to an exchange lemma for [[S0057]]: extra $\mathbb F_2$-dependences do not certify replaceability ([[S0168]]), so the only remaining constraint is that every carry be rank-attaining in its class ([[S0165]]). A positive answer refutes the logarithmic tower law [[S0171]]; a negative answer proves it and hence the log form of Conj 10.7a. Candidates for "yes": nested rigid pairs with non-flat carries (the chain uses flat carries and fails); candidates for "no": a growth argument showing that a rank-attaining carry whose shadow is a sum of $|J_j|$ flats forces $|J_j|$ comparable to $|W_{j-1}|$.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Question 3.9.

Answered "yes" in its literal (presented-depth) form by [[S0383]] (round 26 route 02, §2 Cor 2.2): rank-attaining decompositions of depth $e=2L$ with $|W_{e-1}|=2L<2^{e/2}$ exist for every $L\ge3$ (perturbed deep chain), and by [[S0380]] every carry condition of [[S0165]]/[[S0169]] is automatic. These towers have $e^{\min}=0$. The meaningful (exchange-stable / $e^{\min}$) form is equivalent to $A(M)>2\log_2M$ for some $M$ ([[S0384]], [[S0381]]); that question belongs to [[S0106]].

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-05 claimed by round 26 route 02 (`attacks/round26-towers/00-brief.md`).
- 2026-10-05 answered (literal form: yes) by S0383, round 26 route 02; exchange-stable form reduced to S0106 via S0381/S0384.
- 2026-10-05 coordinator: status set to deprecated with superseded_by S0383 (the builder does not allow a question to be proved; an answered question is closed by its answer card).
