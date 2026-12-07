---
id: S46986
aliases: [S46986]
kind: proposition
title: Padded growth gadgets have exponentially small lattice separation - fewer than 3m^2 stabilizer states on m qubits can span W with sep(W) < 2^(-0.51 m^2), so SEP_2 has answer no and the Hadamard bound on sep is sharp up to a log in the exponent
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44741-certificate-height
uses: [S0001, S41605, S46985]
assumes: []
concludes: []
related: [S46983, S46984, S44741, S41583]
proofs: [attacks/auto-S44741-certificate-height/README.md#07-agent-sep2-fails]
referees: [attacks/auto-S44741-certificate-height/referees.md#08-referee-s46986]
superseded_by:
tags: [approximate-rank, integrality, lattice, error-ladder, barrier, stabilizer-states]
lean:
statement_sha: e187f3933be856c8
---

## Statement

Let $\mathrm{sep}$ be as in [[S46985]], for spans $W\ne\mathbb C^N$ of functions on $\mathbb F_2^m$ with values in $\{0,\pm1,\pm i\}$, $N=2^m$.

1. For $2\le d\le m$ and $n=2^{d-2}$ there are $R=2^d-1$ linearly independent stabilizer functions on $\mathbb F_2^m$ with values in $\{0,\pm1\}$ whose span $W$ satisfies $W\ne\mathbb C^N$ and $\mathrm{sep}(W)\le\big(\tfrac32(9^n-1)\big)^{-1/2}<3^{-n}=3^{-(\dim W+1)/4}$.
2. For every $m\ge8$ there is a span $W$ of fewer than $3m^2$ stabilizer states on $m$ qubits with $\mathrm{sep}(W)<2^{-0.51m^2}$. In particular, for every $\epsilon>0$ and every sufficiently large $m$ some span of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits has $\mathrm{sep}(W)<2^{-m^2/2+2m}$.

## Description

What it says. Item 2 answers the question SEP$_2$ ([[S46983]]) in the negative, so the reduction [[S46984]] (SEP$_2\Rightarrow$ E$_2$) is correct but has a false hypothesis. No uniform lower bound on $\mathrm{sep}$ over spans of $m^{2+\epsilon}$ stabilizer states can prove E$_2$ ([[S44741]]) through [[S46985]](2): a certificate argument must use information about the particular span that approximates $T^{\otimes m}$. Item 1 shows, for $D=2^d-1$, that the Hadamard bound $\mathrm{sep}(W)\ge(D+1)^{-D/2}$ of [[S46985]](3) is sharp up to a factor of about $1.26\log_2(D+1)$ in the exponent. Through [[S46985]](2) the spans of item 2 give only $\mathrm{dist}\gtrsim2^{-1.02m^2}$, below the $2^{-m^2}$ that E$_2$ needs.

What it does not say. It does not refute E$_2$ and gives no upper bound on $\mathrm{dist}(T^{\otimes m},W)$: for these spans $\tau_m$ is at sup distance $1$ from $W$ in the unnormalised scale ($2^{-m/2}$ for unit vectors; points off the subcube), and the bad integer direction is a point mass inside the subcube. The idea is that of [[S41605]], whose Description already notes that strategies showing "integer targets cannot be approached" fail; this card makes the parameters explicit against SEP$_2$.

Proof sketch. (1) Tensor the family of [[S41605]] on $\mathbb F_2^d$ with $\delta_0$ on $\mathbb F_2^{m-d}$ (products with $|0^{m-d}\rangle$ are stabilizer). Everything in $W$ and $z=\delta_{(a_1,0)}$ is supported on the subcube $\mathbb F_2^d\times\{0\}$, so $\mathrm{dist}_2(z,W)$ equals the distance of [[S41605]](2), and $z\notin W$; also $\frac32(9^n-1)\ge\frac43 9^n$ and $\dim W=4n-1$. (2) Take the least $d$ with $2^d\ge1.3m^2$: then $R<2.6m^2$, $d\le m$ for $m\ge8$, $n\ge0.325m^2$ and $3^{-0.325m^2}<2^{-0.515m^2}$.

## Evidence

`attacks/auto-S44741-certificate-height/README.md#07-agent-sep2-fails`.

## History

- 2026-12-07 created by agent B (PR 205), after the PR was first marked ready, on noticing that [[S41605]] answers [[S46983]] in the negative.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`08-referee-S46986.md`): every numerical step re-checked; item 2 is a negative answer to [[S46983]] for every $\epsilon$. Wording remarks applied in the Description (the constant in "sharp up to a log", the normalisation of the sup distance, the $2^{-1.02m^2}$ consequence).
