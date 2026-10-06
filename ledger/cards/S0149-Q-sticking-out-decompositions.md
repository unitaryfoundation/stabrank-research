---
id: S0149
aliases: [S0149]
kind: question
title: do rank-attaining decompositions of a vector supported on a flat ever use pieces not contained in the flat?
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0140, S0142, S0204]
related: [S0055, S0057, S0401]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: []
superseded_by: S0401
tags: [exact, exchange, open, ground-truth]
statement_sha: 4909b2d7faa4cffb
---

## Statement

Does there exist an integral vector $f$ supported on a flat $F\subseteq\mathbb F_2^n$ with a rank-attaining decomposition $f=\sum_{l\le\chi(f)}b_ls_l$ in which some piece has $A_l\not\subseteq F$?

## Description

Question 2.14 of route 03. By [[S0142]](c) ([[S0204]]) the restrictions of the pieces to $F$ must be independent, but nothing forbids sticking out with cancellation outside $F$; the deep chain ([[S0055]]) sticks out but is not rank-attaining ([[S0143]]). If the answer is "never", every sub-web of a rank-attaining decomposition whose sum lives on a $T$-flat consists of pieces of dimension $\le T$, so the brief's local exchange lemma (sub-webs of high pieces with sums of small closure cost) is vacuous for a single flat and its content is entirely in the global statement ([[S0155]]). If "sometimes", the local lemma needs the depth hypothesis essentially. Route 05 ground truth at small rank would settle the direction.

## Evidence

`attacks/round25-exchange/03-compression.md` §2.4, Question 2.14.

Answered 2026-10-05 (round 26 route 03, `attacks/round26-towers/03-invariant-subwebs.md` Cor 1.3): **no such $f$ exists** ([[S0401]]). If $f\ne0$ is supported in a flat $F$, then $Z^bf=\pm f$ for every hyperplane $\{b\cdot x=c\}\supseteq F$, and Pauli symmetries pass to every piece of every rank-attaining decomposition with the same sign ([[S0400]], from [[S0316]]); so every piece lies in $F$. Integrality is not needed. Status `refuted` records that the existence asked for never occurs.

## History

- 2026-10-02 created in round 25 by agent 03.
- 2026-10-05 claimed by round 26 route 03 (`attacks/round26-towers/00-brief.md`).
- 2026-10-05 answered (no) by S0401, round 26 route 03; status set to refuted.
- 2026-10-06 coordinator review (round 26 close): status changed from `refuted` to `deprecated`, `superseded_by: S0401`, following the round-26 brief's convention for answered questions (as for S0187 -> S0421).
