---
id: S38982
aliases: [S38982]
kind: conjecture
title: Conj SML_loc - at every partial-block stall f(c) < (1+eta) chi(W_m^j), some optimal decomposition of W_m^j x W_c loses c0 r chi(W_m^j)/m dimensions under a move contracting r <= r0(m) block qubits onto W_m^j x W_(c-r); bounded-width form of SML_exists, implies PBIL_eta
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38762, S38980, S38983, S38984, S38985, S38986, S37853, S37852]
proofs: []
referees: []
superseded_by: S39100
tags: [W-tower, partial-block, move-law, shared-move, conjecture]
lean:
statement_sha: d244c4f434e704be
---

## Statement

There are $c_0>0$, $\eta\in(0,1]$, $\epsilon\in(0,1]$, $m_0$ and a function $r_0:\mathbb N\to\mathbb N$ with $2\le r_0(m)\le\frac m4$ such that for all integers $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, writing $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$ and $f(c)=\chi(\Psi\otimes W_c)$: for every integer $c$ with $\frac m2+1\le c\le m$ and $f(c)<(1+\eta)g$ there exist an optimal decomposition $B$ of $\Psi\otimes W_c$, an integer $r$ with $1\le r\le r_0(m)$, and a linear map $M$ that sends stabilizer states to stabilizer states or $0$, with $M(\Psi\otimes W_c)=\kappa\,\Psi\otimes W_{c-r}$ for some $\kappa\ne0$, such that $|B|-\dim\mathrm{span}\{Mb:b\in B\}\ge c_0\,r\,g/m$.

## Description

SML$_\exists$ (S38762) at partial-block stalls with bounded width $r\le r_0(m)$. The line-10 target "a move on $O(1)$ block qubits" is the case $r_0=O(1)$. It implies PBIL$_\eta$ (S38980) by S38983.

Structure (line 10). For $r=2$ and single-projection moves on a parity-projected optimal span, the kernel is a *twisted pair relation* $\{v:v_{00}=\lambda Pv_{11}\}$ (S38984). Its restriction part is budgeted by unit-slice conservation (S38985), and wider group moves aggregate at most $2^{r-1}-1$ R5 kill sets (S38986).

Restatement checks.
1. Stronger than PBIL$_\eta$, because the width is bounded.
2. Not excluded at a single partial-block stall: the demand $c_0rg/m$ is below the stall cap $\Delta_c$ once $c_0r_0<\eta m$. It fails at some stage of every chain at a TG$'$ stall, as PBIL$_\eta$ does.
3. Under product optimality it holds with $r=2$ at every $c\ge3$ (pair terms). The S37852 defect of S37703 is avoided because $r=2$ is always allowed.
4. Risk: it can fail while PBIL$_\eta$ holds, if $f$ has flat stretches longer than $r_0$. No known bound excludes them; only $f(c-1)\le f(c)\le f(c-2)+g$ and $f(c+c')\le f(c)+f(c')$ are known.
5. By S38986 any proof by single-Pauli cluster certificates needs $r_0(m)\ge\log_2(g/m^2)+O(\log\log m)$ with element-wise coherent certificates, and fails at every width with generator-wise certificates once $g\ge m^2/c_0$. So $r_0=O(1)$ is out of reach of certificates at the top of the window; $r_0\approx\epsilon\log_2m$ is the natural width.

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.1, §2.2.

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); deprecated in favour of S39100 (referee).
