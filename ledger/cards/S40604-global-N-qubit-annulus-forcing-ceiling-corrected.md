---
id: S40604
aliases: [S40604]
kind: proposition
title: global N-qubit annulus-forcing ceiling (corrects S40409) - sign-free Lemma P escapes S37853(a), but single-annulus forcing with threshold F(K) >= a K^lambda caps R5 descents on N qubits at O(N^(2/(1+lambda))) (O(N^(4/3)) for Lambda)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S35821, S36660, S37853, S37880, S38018, S40403, S40404, S40602]
assumes: []
concludes: []
related: [S37742, S37782, S37881, S37911, S37942, S38297, S40407, S40409]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md, attacks/round62-dicke-beyond-32-25/06-referee-01.md]
referees: []
superseded_by:
tags: [barrier, ceiling, descent, multi-block, W-state, tower]
lean:
statement_sha: 3ed37c41ee219a27
---

## Statement

(a) Unlike [[S37381]] (whose $+|N|$ budget caps certified sets at $\pi_u-1$, [[S37853]](a)), sign-refined Lemma P ([[S37880]]) and multi-block Lemma P$^{\pm}_J$ ([[S40602]]) certify fixed sets of size at least $\frac{25}{57}|N\setminus\{u\}|$ (resp. $\frac{1319}{3367}|N\setminus\{u\}|$) in $N\setminus\{u\}$ with no upper bound on $|N|$ whenever $u\in N$ and $\mathrm{MST}_\delta(N)\le\pi_u-6$ (resp. $\le\pi_u^B-J-6$).
(b) In any descent on $W_m^{\otimes J}$ ($N=Jm$ qubits) by single-Pauli R5 moves across arbitrary active blocks (at most $s\le N/2$ stages, active qubit count $N_i\le N$, rank $K_i$ obeying $K_i\ge G_i+K_{i+1}$ with $K_s\ge0$ and $G_i\ge0$), if each stage $i$ certifies $G_i<\frac{N_i}{3F(K_i)}+1$ fixed terms where $F(K)\ge aK^\lambda$ ($a>0$, $\lambda\in[0,1]$) — as holds for the $\lceil k/3\rceil+1$ certificate of [[S40403]], or for [[S40403]] on decompositions of Lagrangian-class multiplicity $\mu\le3$ (general bounded multiplicity $\mu$ rescales $a$ to $a/\mu$) — then
$$\sum_{i=0}^{s-1}G_i\ \le\ \max\left((1+\lambda)N,\ \left(\frac{(1+\lambda)N^2}{3a}\right)^{\frac{1}{1+\lambda}}\right).$$
With $F=\Lambda$ of [[S36660]] ($a=24$, $\lambda=\frac12$), this is at most $\max(\frac32N,\,(N^2/48)^{2/3})\le\max(\frac32N,\,\frac{1}{13}N^{4/3})$ (strictly $<$ for $N\ge7415$).

## Description

Corrected replacement for [[S40409]]. Adds the missing hypothesis $u\in N$ in (a) (without which $\mathrm{MST}_\delta(N)$ does not connect $u$ to $N$), states the telescoping R5 inequality $K_i\ge G_i+K_{i+1}$ explicitly in (b), clarifies that the literal constant $1/3$ in (b) corresponds to [[S40403]]'s $\lceil k/3\rceil+1$ certificate or multiplicity $\mu\le3$ while general bounded multiplicity $\mu=O(1)$ rescales $a$ by $1/\mu$ (still $O_\mu(N^{4/3})$), and fixes the strict inequality $\max(\frac32N,(N^2/48)^{2/3})<\max(\frac32N,\frac{1}{13}N^{4/3})$ which fails (both equal $\frac32N$) for all $1\le N\le7414$. Proof unchanged from `01-signfree-directional-closure.md` §1.7 (Proposition 1.10).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.7 (Proposition 1.10); referee audit in `attacks/round62-dicke-beyond-32-25/06-referee-01.md`.

## History

- 2026-11-25 created in round 62 by referee 06 as corrected replacement for S40409.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
