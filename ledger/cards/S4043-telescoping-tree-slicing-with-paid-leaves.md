---
id: S4043
aliases: [S4043]
kind: theorem
title: Additive layer bound on a telescoping tree whose leaves pay M at cost D_k(T*)
status: proved
priority: high
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2420, S2881, S3797, S3887]
assumes: []
concludes: []
related: [S2887, S2890, S3225, S3892, S4041]
proofs: [attacks/round35-repair/W3-B-note.md#sec-2]
referees: []
superseded_by:
tags: [round35, dicke, telescoping-tree, additive-hub-bound]
lean:
statement_sha: 81a7a66a9b0015d5
---

## Statement

In the setting of [[S3887]], let $\mathcal T$ be a rooted telescoping coset decision tree with terminal leaves $\mathcal L_{\mathrm{term}}=\mathcal L_{\mathrm{lo}}\sqcup\mathcal L_{\mathrm{reg}}$, $\dim F_v\le T_*$ on $\mathcal L_{\mathrm{lo}}$ and $\dim F_v>T_*$ on $\mathcal L_{\mathrm{reg}}$. If every $v\in\mathcal L_{\mathrm{reg}}$ satisfies $|F_v\cap\Lambda_k|\le M\,D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k)$, then
$$\binom nk\le\big(|\mathcal L_{\mathrm{lo}}|+|\mathcal L_{\mathrm{reg}}|\,M\big)D_k(T_*)+\sum_{v\in\mathcal L_{\mathrm{reg}}}h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k).$$
If the last sum is at most $(1-\delta)\binom nk$ for some $\delta\in(0,1]$, then $M\ge\delta\binom nk\big/\big(|\mathcal L_{\mathrm{term}}|\,D_k(T_*)\big)$.

## Description

What survives of the "In particular" of S2887(2). The first display of S2887(2), with $\sum|L(F_v)|$, is false (`attacks/round35-repair/referee-X2.md`, Examples E, E''); this bound on $M$ is not.

The hypothesis on a leaf holds under S4041(2), that is, for $g_{\mathrm{full},F_v}^{\mathrm{deep}}$ congruent on $F_v$ and $a_{\mathrm{full}}(F_v)\le2$, and in every regime of S3885, since $|L(F_v)|\le M$. So S3892's inequality holds under this weaker leaf hypothesis, with the same proof of the rate.

Whether a leaf with $a_{\mathrm{full}}(F_v)\ge3$ and no regime of S3885 obeys the hypothesis is open. That is the missing step of S2890(1).

Proof: the leaves partition $\mathbb F_2^n$ (S2881(1)). A low leaf costs $\le D_k(T_*)$ (S2420(1)). Sum. For the last line, $|\mathcal L_{\mathrm{lo}}|+|\mathcal L_{\mathrm{reg}}|M\le|\mathcal L_{\mathrm{term}}|M$.

## Evidence

- `attacks/round35-repair/W3-B-note.md`, section 2.
- `attacks/round35-repair/referee-X2.md`, section "Repair of the slicing inequality".

## History

- 2026-10-30 created in round 35 by agent W3-B, from the repair in `attacks/round35-repair/referee-X2.md`, for S2890(1) and S3225 Route C.
