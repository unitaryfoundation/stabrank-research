---
id: S4090
aliases: [S4090]
kind: lemma
title: Universal RREF pivot bound on layer sections and outside-layer cell density with the term 2^min(d,T*)
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041]
assumes: []
concludes: []
related: [S2420, S0047, S0708, S2141, S2143, S2240]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#lem-11, attacks/round36-referee/referee-N02.md]
referees: [attacks/round36-referee/referee-N25.md]
superseded_by:
tags: [dicke, layer-section, rref-pivot, protrusion, outside-layer, venn-cell, successor]
lean:
statement_sha: 168f91ac6e6c386b
---

## Statement

Let $n\ge1$, $0\le k\le n$, and $D_k(d):=\sum_{j=0}^k\binom dj$.

1. **(Universal RREF pivot bound.)** For every non-empty affine flat $A=x_0+U\subseteq\mathbb F_2^n$ of dimension $d=\dim_{\mathbb F_2}U$, reduced row echelon form yields a subset $I\subseteq[n]$ of $|I|=d$ pivot coordinates such that the coordinate projection $\pi_I|_A:A\to\mathbb F_2^I$ is a bijection. Since $|\pi_I(x)|\le|x|=k$ for every $x\in A\cap\Lambda_k$, the section $A\cap\Lambda_k$ injects into the radius-$k$ Hamming ball of $\mathbb F_2^I$, so
   $$|A\cap\Lambda_k|\le D_k(d),\qquad|A\setminus\Lambda_k|\ge2^d-D_k(d).$$
2. **(Outside-layer density on punctured cells.)** Let $\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}=\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$, fix $T_*\ge0$, let $L=\{l\in[M]:\dim A_l\le T_*\}$, $U_{\le T_*}=\bigcup_{l\in L}A_l$ and $H'\subseteq[M]\setminus L$. Let $\emptyset\ne T\subseteq H'$ with $A_T=\bigcap_{l\in T}A_l\ne\emptyset$, $T=\{l\in H':A_l\supseteq A_T\}$, $d=\dim A_T$, and let $d_{\mathrm{cut}}$ be an integer with $\dim(A_T\cap A_l)\le d_{\mathrm{cut}}$ for all $l\in H'\setminus T$. Then $\Omega_T^{\mathrm{out}}:=A_T\setminus\big(\Lambda_k\cup U_{\le T_*}\cup\bigcup_{l\in H'\setminus T}(A_T\cap A_l)\big)$ satisfies
   $$|\Omega_T^{\mathrm{out}}|\ge2^d-D_k(d)-|L|\cdot2^{\min(d,T_*)}-|H'\setminus T|\cdot2^{d_{\mathrm{cut}}}.$$
   In particular, for any integer $C\ge1$, if $d\ge\max(T_*,d_{\mathrm{cut}})+\lceil\log_2M\rceil+C+1$ and $2^d\ge2^{C+1}D_k(d)$, then $|\Omega_T^{\mathrm{out}}|>(1-2^{-C})2^d$; at $C=3$ this is $|\Omega_T^{\mathrm{out}}|>\frac782^d$.

## Description

Successor of S2420. Clause 1 and the "in particular" of clause 2 are the root's text; users cite those. The root's first display has $2^{\min(d-1,T_*)}$. That fails for $d\le T_*$: a piece of $L$ containing $A_T$ costs $2^d$, not $2^{d-1}$. `attacks/round36-referee/referee-N02.md` has the decomposition ($n=6$, $k=1$, $T_*=4$, where the root's display says $0\ge3$). For $d>T_*$ the two displays agree.

What changed: $\min(d,T_*)$ in the display; $T\ne\emptyset$ stated, which the strict inequality of the "in particular" needs ($|L|+|H'\setminus T|<M$); $C_T^{H'}$ written out. At $C=3$ the hypothesis is $2^d\ge16D_k(d)$; the route's $2^d>8D_k(d)$ gives only $\frac{13}{16}$.

Proof. Clause 1: the $d$ pivot columns of a basis of $U$ in reduced echelon form make $\pi_I|_A$ bijective, and Hamming weight is a sum of non-negative bits. Clause 2: union bound, with clause 1 for $|A_T\cap\Lambda_k|$. The "in particular": $D_k(d)\le2^{d-C-1}$ and $(|L|+|H'\setminus T|)2^{\max(T_*,d_{\mathrm{cut}})}<M2^{\max(T_*,d_{\mathrm{cut}})}\le2^{d-C-1}$.

The proof uses no other card; $\Lambda_k$ and $D_k$ are from S0041. The root's S0001, S0065, S2140 were never invoked (N02).

## Evidence

- `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md`, Lemma 1.1.
- `attacks/round36-referee/referee-N02.md`, section 2 and the note on S2420.

## History

- 2026-10-30 created in round 36 by agent Z2 as successor of S2420.
- 2026-10-30 attacks/round36-referee/Z2-report.md: successor of S2420.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N25.md`): Correct. RREF and the union bound prove both displays; $\min(d,T_*)$ is what the route's own first sentence gives; $T\ne\emptyset$ gives $|L|+|H'\setminus T|<M$, so the "in particular" is strict. |
