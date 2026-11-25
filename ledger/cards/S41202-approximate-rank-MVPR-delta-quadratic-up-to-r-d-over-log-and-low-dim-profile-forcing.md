---
id: S41202
aliases: [S41202]
kind: theorem
title: approximate-rank MVPR_delta(2) holds unconditionally up to r < d / (8 log2(2K)) and forces Omega(B / log K) low-dim middle terms (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0040, S2300, S41200]
assumes: []
concludes: []
related: [S40920, S40926, S41081, S41201, S41204, S41207]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md]
referees: [attacks/round62-dicke-beyond-32-25/24-referee-21.md]
superseded_by:
tags: [point-rank, approximate-rank, entangled-terms, lower-bound, quadratic, NORM-BASED, round62]
lean:
statement_sha: 8f4dcfdc42b1f777
---

## Statement

Let $F,R$ be disjoint finite qubit sets ($|F|=w\ge d\ge 1$, $|R|=n_R\ge 0$), $r\ge 0$ an integer, $\delta\in(0,1)$, and $\Psi\in\mathbb C^{\mathbb F_2^{n_R}}$ a nonzero vector with $\chi_\delta(\hat\Psi)>r$ ([[S0040]], where $\hat\Psi:=\Psi/\|\Psi\|_2$). Suppose
$$|0^w\rangle_F\otimes|\Psi\rangle_R\ =\ \sum_{j=1}^r a_j\,|s_j\rangle\ +\ \sum_{t\in S_F}c_t\,|t\rangle$$
with (arbitrarily entangled) stabilizer states $s_1,\dots,s_r$ and $t\in S_F$ satisfying $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$. Put $K:=r+|S_F|$ (automatically $|S_F|\ge 1$ and $K\ge 2$), $\ell:=\log_2(2K)$, and $d_{\mathrm{eff}}:=d-2\log_2(1/\delta)$.
- (a) (Unconditional quadratic `MVPR_\delta(2)` up to $r=\Omega(d/\log d)$.) Whenever $d_{\mathrm{eff}}\ge 16\ell$ and $r<\left\lfloor\frac{d_{\mathrm{eff}}}{8\ell}\right\rfloor$,
  $$r+|S_F|\ \ge\ \frac{d_{\mathrm{eff}}^2}{128\log_2\big(2(r+|S_F|)\big)}.$$
  In particular, whenever $d_{\mathrm{eff}}\ge 16\log_2(2K)$ and $r<\left\lfloor\frac{d_{\mathrm{eff}}}{16\log_2(2d_{\mathrm{eff}})}\right\rfloor$, one has $r+|S_F|\ge\frac{d_{\mathrm{eff}}^2}{256\log_2(2d_{\mathrm{eff}})}$.
- (b) (Low-dimensional profile forcing for arbitrary $r$.) For every integer $B\in[1,d]$ with $B_{\mathrm{eff}}:=B-2\log_2(1/\delta)\ge 16\ell$: if $r+|S_F|<\frac{B_{\mathrm{eff}}^2}{128\ell}$, then at least $\left\lfloor\frac{B_{\mathrm{eff}}}{8\ell}\right\rfloor$ middle terms $s_j$ ($1\le j\le r$) satisfy $\dim\pi_F(\mathrm{supp}\,s_j)\le B$.

## Description

Completely bypasses BOTH the continuous-norm barrier [[S41081]](a) and the $\mathbb R^3$ code-merging cancellation barrier [[S41081]](b) under the approximate-rank hypothesis $\chi_\delta(\hat\Psi)>r$, proving full quadratic `MVPR_\delta(2)` with zero dimension gap and arbitrary entanglement all the way up to $r=\Omega(d/\log d)$ — expanding [[S40920]](c.2)'s range ($r=o(d^{1/3}/\sqrt{\log d})$) by a full factor of $d^{2/3}$, independently of the stabilizer fidelity $F_S(\Psi)$ (applying e.g. to $\Psi=W_m$, where $L_\Psi=O(\log m)$).

Proof idea: for (a), if $K<d_{\mathrm{eff}}^2/(128\ell)$ and $r<\lfloor d_{\mathrm{eff}}/(8\ell)\rfloor$, choose $q_0:=\min(K,\lfloor d_{\mathrm{eff}}/(8\ell)\rfloor)\in[2,K]$. Since $|S_F|\ge 1$, $r<q_0$ holds in both branches, so Subcase 2b of [[S41200]] never occurs and [[S41200]](3) yields $|\Psi\rangle=|\alpha\rangle+|\beta\rangle$ with exact stabilizer rank $\chi(|\alpha\rangle)\le r$ and $\|\beta\|_2\le\delta\|\Psi\|_2$, contradicting $\chi_\delta(\hat\Psi)>r$. Clause (b) follows by moving all $s_j$ with $\dim\pi_F(\mathrm{supp}\,s_j)>B$ into $S_F$ (preserving $K=r+|S_F|$ and $\chi_\delta(\hat\Psi)>r'\le r$) and applying (a) at dimension $B$. NORM-BASED via [[S41200]] / [[S2300]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.2 (Theorem 1.3).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
