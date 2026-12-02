---
id: S41565
aliases: [S41565]
kind: theorem
title: strict-gap spectral point (Liu-Zhou Claim 1) - EPR pairs cost at most 2^(2/3) and some tensor of format 2^j x 2^j x 2^j has value above 2^j
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561, S41562, S41563, S41564, S41566]
related: [S41562, S41563, S41564, S41570, S0023]
proofs: [attacks/round65-exponent/liu-zhou-source-check.md, attacks/round64-spectral-point/01-liu-zhou-analysis.md, "https://hexagonmath.org/pdf/2611.01073v1"]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/02-referee-S41565.md]
superseded_by:
tags: [asymptotic-spectrum, tensor, T-state, lower-bound, round64]
lean:
statement_sha: a862595b6f72acf1
---

## Statement

There are a finite party set $S\supseteq\{A,B,C\}$, a spectral point $\phi$ on $S$ ([[S41561]]) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, an integer $j\ge1$ and a vector $\Psi\in V_j$ with $\phi(\Psi)>2^j$.

## Description

Claim 1 of Liu and Zhou (`hexagon:2611.01073v1`), stated there with $S=\{A,B,C,M\}$; any finite $S$ serves the same purpose. It is the whole content of their exponential lower bound: it implies $c_T>0$ ([[S41569]]), hence the exact goal ([[S41571]]), with every step in between proved. It follows from the three statements quoted from the OpenAI preprint ([[S41566]]).

Consequence for asymptotic tensor rank. By [[S41572]] it implies that some tensor in $(\mathbb C^d)^{\otimes3}$, $d=2^j$, has asymptotic rank above $d$, which refutes the asymptotic rank conjecture in its extended form. The usual explicit examples obey the opposite bound: gauge points and the quantum functionals are bounded by flattening dimensions, so they are at most $2^j$ on $V_j$. With $S=\{A,B,C\}$ the uniform quantum functional satisfies the EPR condition with equality and has maximum exactly $2^j$ on $V_j$.

The four-site construction in [[S41566]] now supplies a witness. Its quantitative contribution to $c_T$ depends on the local dimension and the size of the gap ([[S41569]]).

## Evidence

Liu and Zhou, Section 2 ("A spectral point with a strict gap"). Analysis: `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 4 and 5.

## History

- 2026-11-26 created while carding Liu–Zhou.
- 2026-11-27 Settled by Liu–Zhou, Claim 1, using [[S41562]], [[S41563]], [[S41564]], and [[S41566]].
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/02-referee-S41565.md`, fresh-context subagent, agent B's pull request 28): Correct conditional on [[S41562]], [[S41563]], [[S41564]] as stated; the witness lies in $V_j$ for the point on $\{A,B,C,M\}$ and the EPR bound holds with equality. Minor: the first proof pointer is only a summary, so the round-64 analysis (Section 4) was added to `proofs`. The OAI26 inputs are checked separately (pull request 26). Status set to refereed.
