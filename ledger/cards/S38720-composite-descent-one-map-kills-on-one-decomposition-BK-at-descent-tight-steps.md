---
id: S38720
aliases: [S38720]
kind: theorem
title: composite descent - one move made of floor(m/4) R5 steps kills s(k_N + 1) terms of any linearly independent decomposition of W_m (x) Psi, image Psi; BK holds at descent-tight steps
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S37700, S37384]
assumes: []
concludes: []
related: [S38501, S38502, S38335, S37703, S36820, S2303, S38190]
proofs: [attacks/round59-bk-star/04-calibration-adversary.md]
referees: []
superseded_by: S38760
tags: [W-tower, kill, admissible-map, descent, BK, norm-based]
lean:
statement_sha: b7c5f4cea0433ea5
---

## Statement

Let $\Psi\ne0$ be a vector on a qubit set $R$, $C$ a disjoint block of $m\ge8$ qubits, $\Phi=W_m\otimes\Psi$ (with $W_m$ on $C$), $g=\chi(\Psi)$, $s=\lfloor m/4\rfloor$, and let $T$ be a linearly independent set of $N$ stabilizer states with $\Phi\in\mathrm{span}\,T$. Put $\pi_N=\frac{mg}{2N}-1$ and let $k_N\ge0$ be the largest integer $k$ with $2kH_k(2+\ln k)+k+1\le\pi_N$, where $H_k=\lfloor\Lambda(N)+\log_2k\rfloor+1$ and $\Lambda$ is the threshold used in [[S37700]] ($k_N=0$ if there is none). Then there are distinct qubits $a_i,b_i\in C$ and Hermitian Paulis $Q_i$ whose $X$-parts have ones at $a_i,b_i$ ($0\le i<s$) such that $M=M_{s-1}\cdots M_0$, $M_i=\langle00|_{a_ib_i}\tfrac12(I-Q_i)$, satisfies $M\Phi=2^{-s}\Psi\otimes W_{m-2s}$ and $Mt=0$ for at least $s(k_N+1)$ elements $t\in T$. With $F=\langle e_1|M$ (contracting the $m-2s$ remaining qubits of $C$), $F$ maps stabilizer states to stabilizer states or $0$, $F\Phi=2^{-s}\Psi$, and $F$ kills the same elements. If $N\le mg/4$, then $s(k_N+1)\ge\frac{m^2g}{32ND_N}$ with $D_N=2(\Lambda(N)+\log_2(2m)+1)(2+\ln(2m))+2$.

## Description

Corollary (in the proof file, §1.2): if $K=\chi(W_m\otimes\Psi)$ satisfies $K^2D_K\le\frac{m^2g}{32\delta'}$, which holds when $K\le(m^2g/\delta')^{2/5}2^{-C\sqrt{\log(mg)}}$, then every optimal decomposition admits this $F$ with at least $\delta'K$ kills. So BK ([[S38335]]), hence BK$^*$ ([[S38501]]), holds at *descent-tight* steps, where the true rank is within $2^{O(\sqrt{\log})}$ of the lower bound of [[S37700]]. The theorem also re-proves S37700's TG$'$ below $m^{4/3}$ as a kill-witness argument on one hypothetical stall decomposition.

Proof idea: rerun S37700 on the images of one decomposition instead of a fresh optimal decomposition at each stage. At stage $i$ keep a minimal subset $B_i$ of the nonzero images whose span contains $\Psi\otimes W_{m-2i}$. Minimality gives linear independence and nonzero coefficients, which is what Theorem CC ([[S37384]]) needs; each element carries a distinct unkilled label in $T$. Block reach (S37700 Lemma D0(iii)) gives a term with block projection $\ge\pi_N$ because $|B_i|\le N$. CC gives $Q_i$ fixing $k_N+1$ elements of $B_i$, and the R5 move $M_i$ kills them (Lemma D0(iv)). Kills at different stages carry different labels.

Scope: $F$ acts on $R$ through the $Q_i$, so it lies outside the $C$-only bras of S38334. Only linear independence of $T$ is used, not optimality. The certificate per stage is $k_N+1\le\pi_N\le m/2$, so $M$ certifies at most $m^2/8$ kills, whatever $N$ is: this is the 2-wall of single-cluster descents. At $j=1$ with $\gamma(m,m)\ge cm^2$ (conjectures [[S0338]], [[S0339]]) the certified fraction is $m^{-2+o(1)}$.

NORM-BASED, through Theorem CC (Lemma Q [[S36820]], [[S2303]](2)).

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.1 (Theorem 1 and proof), §1.2 (Corollary 2, calibrations).

## History

- 2026-11-23 created in round 59 by line 04 (calibration and adversary).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); deprecated in favour of S38760 (referee).
