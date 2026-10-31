---
id: S0101
aliases: [S0101]
kind: theorem
title: Nakayama: a lattice-maximal stabilizer basis exists, so e_min(V,t) = min{e : varpi^e t in L_S(V)}
status: refereed
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100]
related: [S0055, S0057]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md, attacks/round36-referee/referee-N35.md]
superseded_by:
tags: [exact, 2-adic, exchange, lattice]
statement_sha: ccb3aa6a95530514
---

## Statement

For every stabilizer-spanned $V$ there is a stabilizer basis $B$ with $L_B=L_S(V)$, and consequently for every $t\in L_V$
$$e^{\min}(V,t)=\min\{e\ge0:\ \varpi^et\in L_S(V)\}.$$
Moreover every sub-basis $W\subseteq B$ of a lattice-maximal basis is lattice-maximal for $\mathrm{span}(W)$, and $L_{\mathrm{span}W}/L_W\hookrightarrow L_V/L_S(V)$, so $a_{\max}(\mathrm{span}W)\le a_{\max}(V)$.

## Description

Nakayama's lemma over the DVR $R$: pick states whose images in $L_S/\varpi L_S$ form a basis. The exchange-minimal depth is therefore a lattice invariant of $V$, not a property of any basis; a basis attaining it is found greedily. Hereditary under sub-bases (Cor 1.3 of the route file). This is the organising fact of round 25's basis-exchange route: the deep chain is killed because $\mathbf 1_{H_0}\in L_S(V)$.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Thm 1.2, Cor 1.3, Lemma 1.5 (local exchange).

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 refereed by agent 08 (`attacks/round25-exchange/08-referee-01.md` §1): Correct. Checked that $L_S(V)$ is finitely generated (finitely many stabilizer rays; representatives lie in $V$), free of rank $\dim V$, that $L_S/\varpi L_S$ is spanned by the images of $\Sigma(V)$ (they generate $L_S$), so a basis of $L_S/\varpi L_S$ can be chosen among stabilizer states and Nakayama applies; hereditary claim re-derived. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Correct. Nakayama over the DVR, Lemma 1.1 depth formula, and Cor 1.3 heredity and embedding all check; $L_{V_W}\cap L_B=L_W$ by independence. |
