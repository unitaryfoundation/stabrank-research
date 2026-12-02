---
id: S42222
aliases: [S42222]
kind: lemma
title: the stabilizer Renyi moments are Lipschitz with an n-free constant, |Psi_q(v) - Psi_q(w)| <= 4q ||v - w||
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42221-sre-poly-te
uses: [S41400]
related: [S42221, S42223, S41165]
proofs: [attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te]
referees: [attacks/auto-S42221-sre-poly-te/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, continuity, lemma]
lean:
statement_sha: 78a5fd0199efc26b
---

## Statement

For every $n\ge1$, every real $q\ge1$ and all unit vectors $|v\rangle,|w\rangle\in(\mathbb C^2)^{\otimes n}$, $|\Psi_q(|v\rangle)-\Psi_q(|w\rangle)|\le4q\,\||v\rangle-|w\rangle\|$, with $\Psi_q$ as in [[S41400]].

## Description

Mean value theorem on each Pauli term, Cauchy-Schwarz over the $4^n$ Paulis, and Parseval $\sum_P\mathrm{tr}(PX)^2=2^n\mathrm{tr}X^2$, which turns both sums into $2^n$ times a Hilbert-Schmidt norm, so the $2^{-n}$ normalisation cancels. The input $\|\rho-\sigma\|_2\le\sqrt2\|v-w\|$ is elementary.

The point is that the constant does not depend on $n$, while $\Psi_q(T^{\otimes m})=2^{-\lambda_qm}$ is exponentially small: perturbations smaller than $2^{-\lambda_qm}$ keep $\Psi_q$ exponentially small. This is what [[S42223]] uses.

## Evidence

`attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te`, Lemma 1.

## History

- 2026-12-02 proved by agent E (claim S42221, PR 82).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
