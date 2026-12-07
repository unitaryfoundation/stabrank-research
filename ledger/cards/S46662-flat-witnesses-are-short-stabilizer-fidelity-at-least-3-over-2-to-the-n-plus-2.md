---
id: S46662
aliases: [S46662]
kind: proposition
title: flat witnesses are short - every w with |<s|w>| <= 1 on all n-qubit stabilizer states has ||w||^2 <= (2^n+2)/3, so the stabilizer fidelity is at least 3/(2^n+2) and xi(v) <= (2^n+2)/3 ||v||^2 for every v
status: proved
priority: normal
date: 2026-12-07
round: attacks/auto-S42216-dual-witnesses
uses: [S0001, S2301]
related: [S42216, S46660]
proofs: [attacks/auto-S42216-dual-witnesses/README.md#01-agent-dual]
referees: []
superseded_by:
tags: [extent, stabilizer-fidelity, NORM-BASED]
lean:
statement_sha: a22531ffc837fb9a
---

## Statement

Let $n\ge1$. Every $w\in(\mathbb C^2)^{\otimes n}$ with $|\langle s|w\rangle|\le1$ for all unit stabilizer states $s$ on $n$ qubits has $\|w\|^2\le(2^n+2)/3$. Hence every unit $\psi$ has stabilizer fidelity $F(\psi)=\max_s|\langle s|\psi\rangle|^2\ge3/(2^n+2)$, and every $v$ has $\xi(v)\le\frac{2^n+2}3\|v\|^2$, with $\xi$ the extent of [[S2301]].

## Description

**Proof** (`README.md#01-agent-dual`, section P1). Uniform stabilizer states form a projective 3-design (Kueng and Gross, Webb, Zhu, 2015). With $x_s=|\langle s|w\rangle|^2\le1$ and $D=2^n$, $x^3\le x^2$ gives $\frac{6\|w\|^6}{D(D+1)(D+2)}=\mathbb E\,x^3\le\mathbb E\,x^2=\frac{2\|w\|^4}{D(D+1)}$. The extent bound is the dual form $\xi(v)=\max_w|\langle w|v\rangle|^2$ over flat $w$.

**What it says for [[S42216]].** A maximizing witness of the span extent has $\|w\|^2\ge\xi_V$, so EXT_lin concerns only witnesses with $2^{\theta'n}<\|w\|^2\le(2^n+2)/3$. Moments of order at most 3 do not use the dimension of the span, and the Clifford group is not a 4-design, so this route does not go further.

**Novelty.** Likely folklore; the bound on the min-relative entropy of magic by 3-design moments may appear in the literature (for instance work of Liu and Winter on many-body magic); not checked. At $n=1$ the bound is $4/3$ against the true maximum $2/(1+3^{-1/2})\approx1.268$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42216, run 96, PR 197, ids S46660-S46699); awaiting a referee.
