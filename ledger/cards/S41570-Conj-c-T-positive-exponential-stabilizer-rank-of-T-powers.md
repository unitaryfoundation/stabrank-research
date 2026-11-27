---
id: S41570
aliases: [S41570]
kind: conjecture
title: c_T > 0 - the magic-state conjecture, chi(T^n) >= 2^(cn) for all n
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0300]
related: [S0023, S0006, S0304, S0308, S41565, S41574]
proofs: []
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, open, round64]
lean:
statement_sha: b84830210d4a0551
---

## Statement

$c_T>0$ ([[S0300]]). Equivalently, there is $c>0$ with $\chi(T^{\otimes n})\ge2^{cn}$ for every $n\ge1$.

## Description

Conjectured by Bravyi, Smith and Smolin (Phys. Rev. X 6, 021043 (2016), Section II). The two forms agree because $c_T=\inf_nn^{-1}\log_2\chi(T^{\otimes n})$ ([[S0300]]). Known: $c_T\le\log_2(3)/4$ ([[S0006]]). It was implicit in the ledger ([[S0300]] calls it the magic-state conjecture, and [[S0304]], [[S0308]] give equivalent forms) but had no card of its own.

Equivalent forms already carded: $\chi(D^{2m}_m)=2^{\Omega(m)}$ ([[S0304]]); exponential rank for the tensor powers of some, or of every, non-stabilizer state on boundedly many qubits ([[S0308]]). Consequences for all Dicke layers: [[S41574]].

Status on 2026-11-26. Liu and Zhou (`hexagon:2611.01073v1`) derive it from three statements of an OpenAI preprint that has not been checked here: [[S41566]] and [[S41569]] are the proved reductions, [[S41562]], [[S41563]], [[S41564]] the open inputs. It implies the exact goal ([[S41571]]). The earlier conditional route, from #ETH (Huang, Newman and Szegedy), is recorded in the project notes only.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`.

## History

- 2026-11-26 created while carding Liu–Zhou. Searched before stating: the object index of [[S0300]] and the `t-state` tag page of [[S0001]] hold no card with this statement.
