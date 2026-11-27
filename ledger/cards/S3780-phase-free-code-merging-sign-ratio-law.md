---
id: S3780
aliases: [S3780]
kind: lemma
title: Phase-free code merging - sign-ratio homomorphism and merged code dimension
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001]
assumes: []
concludes: []
related: [S2361, S2360, S0543]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md#lem-21, attacks/round35-repair/W2-A-note.md#sec-1]
referees: [attacks/round37-referee/referee-R28.md]
superseded_by:
tags: [round35, stabilizer-codes, code-merging, pauli-group]
lean:
statement_sha: fd2a966490f0fe19
---

## Statement

Let $\mathcal C_1,\mathcal C_2\subseteq(\mathbb C^2)^{\otimes n}$ be stabilizer codes of dimensions $d_1,d_2$ with stabilizer groups $H_1,H_2$, and let $G_i\le\mathbb F_2^{2n}$ be the image of $H_i$ under $\pm i^{a\cdot u}X^aZ^u\mapsto(a,u)$. For $p\in G_1\cap G_2$ let $\epsilon_i(p)\in\{\pm1\}$ be the sign with $\epsilon_i(p)i^{a\cdot u}X^aZ^u\in H_i$. Then $\delta_{12}=\epsilon_1\epsilon_2$ is a homomorphism $G_1\cap G_2\to\{\pm1\}$ with kernel the image of $H_1\cap H_2$; it is trivial if and only if $P_{\mathcal C_1}P_{\mathcal C_2}\ne0$. The code $\mathcal C_{12}$ with stabilizer group $H_1\cap H_2$ is the smallest stabilizer code containing $\mathcal C_1+\mathcal C_2$, and
$$\dim\mathcal C_{12}=\frac{2^n}{|H_1\cap H_2|}\le\frac{2^{n+1}}{|G_1\cap G_2|}.$$
If $G_1+G_2$ is isotropic, then $\dim\mathcal C_{12}\le\min\{2^n,\,2d_1d_2\}$.

## Description

Successor of S2361 Parts 1 and 2. What was wrong with the root: the isotropic bound was sealed as $2d_1d_2/2^n$, an arithmetic slip; $n=2$, $\mathcal C_1=\mathcal C_2=\mathbb C|00\rangle$ gives $1\le\frac12$ (R01). The true bound is $2d_1d_2$.

The rest is route 04 Lemma 2.1. Two lines the route omits are in the note: a Pauli fixing $\mathcal C_i$ pointwise lies in $H_i$, and $|G_1\cap G_2|\ge2^n/(d_1d_2)$.

S2361 Part 3 (iterated merging) gets no successor: it has no dependent, and the route has a different Part 3.

## Evidence

- `attacks/round31-argon/04-telescoping-block-elimination-dicke.md`, Lemma 2.1.
- `attacks/round35-repair/W2-A-note.md`, section 1.
- `attacks/round35-repair/referee-R01.md`, S2361.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2361.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R28.md`): Correct. Sign ratio, kernel and trace expansion check; a Pauli fixing $\mathcal C_i$ lies in $H_i$ by Pauli independence; $|G_1\cap G_2|\ge2^n/(d_1d_2)$ gives $2d_1d_2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
