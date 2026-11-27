---
id: S41565
aliases: [S41565]
kind: conjecture
title: strict-gap spectral point (Liu-Zhou Claim 1) - EPR pairs cost at most 2^(2/3) and some tensor of format 2^j x 2^j x 2^j has value above 2^j
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561]
related: [S41562, S41563, S41564, S41570, S0023]
proofs: []
referees: []
superseded_by:
tags: [asymptotic-spectrum, tensor, T-state, lower-bound, open, round64]
lean:
statement_sha: a862595b6f72acf1
---

## Statement

There are a finite party set $S\supseteq\{A,B,C\}$, a spectral point $\phi$ on $S$ ([[S41561]]) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, an integer $j\ge1$ and a vector $\Psi\in V_j$ with $\phi(\Psi)>2^j$.

## Description

Claim 1 of Liu and Zhou (`hexagon:2611.01073v1`), stated there with $S=\{A,B,C,M\}$; any finite $S$ serves the same purpose. It is the whole content of their exponential lower bound: it implies $c_T>0$ ([[S41569]]), hence the exact goal ([[S41571]]), with every step in between proved. It follows from the three statements quoted from the OpenAI preprint ([[S41566]]).

Why it is hard. By [[S41572]] it implies that some tensor in $(\mathbb C^d)^{\otimes3}$, $d=2^j$, has asymptotic rank above $d$, which refutes the asymptotic rank conjecture in its extended form. No known spectral point does this: gauge points and the quantum functionals are bounded by flattening dimensions, so they are at most $2^j$ on $V_j$. With $S=\{A,B,C\}$ the uniform quantum functional satisfies the EPR condition with equality and has maximum exactly $2^j$ on $V_j$.

A proof would settle [[S0023]]. A proof that no such point exists would not refute $c_T>0$; it would close this route only.

## Evidence

Liu and Zhou, Section 2 ("A spectral point with a strict gap"). Analysis: `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 4 and 5.

## History

- 2026-11-26 created while carding Liu–Zhou.
