---
id: S0047
aliases: [S0047]
kind: lemma
title: closure lemma (round 24, 02 Lemma 2.2)
status: refereed
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041]
proofs: [attacks/round24-k5/02-schur.md]
referees: [attacks/round24-k5/06-referee-02.md, attacks/round36-referee/referee-N35.md]
tags: [exact, capture, technique]
statement_sha: 4da601b6b4fddb4a
---

## Statement

Let $O\subseteq\mathbb F_2^n$ with $\mathbf 1_O\perp\mathrm{RM}(D,n)$, let $U\subseteq\mathbb F_2^n$ and $P=O\setminus U$, and suppose $D\ge k+\lceil\log_2|P|\rceil$. Then $P\subseteq\mathrm{cl}_k(U)$ (the degree-$k$ polynomial closure of $U$), hence $|(P\cup U)\cap\Lambda_k|\le h_U(k)\le\sum_{\text{flats covering }U}D_k(\dim)$.

## Description

Proof: multiply a separating degree-$k$ polynomial by $\lceil\log_2|P|\rceil$ affine forms that isolate the point; layer points are independent because the monomials $x^S$, $|S|=k$, separate them. It bypasses Target 4.2 and proves the tiling conjecture [[S0048]] and 41 Conj 4.7 ([[S0049]]) at every $k$. Referee 06: all Correct; fixes to Cor 3.2(2) and §7.2 only.

## Evidence

`attacks/round24-k5/02-schur.md` §2; `06-referee-02.md`.

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Correct. Lemma 2.2 proves every clause: isolation, degree count, closure, monomial separation, cover bound. $h_U(k)$ is defined only in the pointer. |
