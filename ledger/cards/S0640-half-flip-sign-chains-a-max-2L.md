---
id: S0640
aliases: [S0640]
kind: computation
title: half-flip sign chains with L+1 levels have exact a_max = 2L at dim 4L+2 for L <= 9; A(22) >= 10 refutes S0426
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0392, S0562]
related: [S0426, S0388, S0106, S0585, S0660, S0663, S0664, S0667, S0561]
proofs: [attacks/round29-depth/02-sign-chains.md, scripts/r29_02_chain.py, scripts/r29_02_rays.py, scripts/r29_02_verify.py]
referees: [attacks/round29-depth/15-referee-02.md]
superseded_by:
tags: [exact, 2-adic, lattice, multiplicity, chain, computer-assisted, counterexample, round29]
statement_sha: 62ae0d8d71904cb7
---

## Statement

For each $L\in\{1,\dots,9\}$ there is a sign chain ([[S0562]]) on base $\mathbb F_2^{L+2}$ with $L+1$ levels, $T^0=\{G_0\}$ and exactly two flats in every other partition ($T^k$ for $k\ge1$, and $F^k$), multiplicity $3$, spanning $V\subseteq\mathbb Q(i)^{2^n}$ with $\dim V=4L+2$ on $n=L+2+\lceil\log_2(L+1)\rceil$ qubits and $L_V/L_S(V)\cong R/\varpi^{2L}$, so $a_{\max}(V)=2L$ ([[S0100]], [[S0392]]); this is an exact finite computation, one witness chain per $L$, listed in the Evidence. In particular $A(22)\ge10>2\log_222$ (on $10$ qubits), so [[S0426]] is false, and $A(4L+2)\ge2L$ for $L\le9$.

## Description

Half-flip chains: base $\mathbb F_2^m$, $m\ge L+2$; at level $0$ the quadratic is $\epsilon$-matching with flip set a codimension-$2$ subflat $P$ (so $Z_0=G_0\setminus P$ is a $2^{m-1}$-flat plus a $2^{m-2}$-flat), at every later level the flip on each $T$-flat is a hyperplane half (codimension $1$), the $T$-partition of $G_{k+1}$ equals the translated $F$-partition. No $Z_k$ or $G_{k+1}$ is a flat, so the collapse conditions of round 28 never hold; the lattice catches up only at level $0$ ($\mathbf 1_{P\times0}=\tfrac12(u-u')$ is a ray, the level-$0$ case of [[S0660]]), so the presented depth $2(L+1)$ drops to exactly $2L$. Exact data: $e^{\min}(V,\epsilon_k\mathbf 1_{Z_k})=2k$ for $k\ge1$ and $0$ for $k=0$; $|\Sigma(V)|=6L+7$ in the checked chains with $m=L+2$, $4\le L\le8$ (it varies, $21$ to $25$, at $L=3$, $m=5$); $L_V/L_B\cong R/\varpi^{2L+2}$. Route 03's two-strand chains ([[S0663]]) avoid the level-$0$ loss and reach $2L+2$ (proved there); this card is an independent family and an independent computation of a counterexample to [[S0426]]. Says nothing about $A_{01}$ ([[S0585]]): the chain target has rank $\le2$.

**Referee note (round 29 route 15).** The Statement is a finite exact computation: one explicit chain for each of the nine values of $L$, not a proof for general $L$. "Two flats per partition" is inaccurate for the level-$0$ partition $T^0=\{G_0\}$ (one flat). Precise form: *For each $L\in\{1,\dots,9\}$ there is a sign chain ([[S0562]]) on base $\mathbb F_2^{L+2}$ with $L+1$ levels, $T^0=\{G_0\}$ and exactly two flats in every other partition ($T^k$ for $k\ge1$, and $F^k$), multiplicity $3$, spanning $V$ with $\dim V=4L+2$ on $n=L+2+\lceil\log_2(L+1)\rceil$ qubits and $L_V/L_S(V)\cong R/\varpi^{2L}$, so $a_{\max}(V)=2L$ (exact finite computation, witnesses in the Evidence). In particular $A(22)\ge10>2\log_222$ and $A(4L+2)\ge2L$ for $L\le9$.* $|\Sigma(V)|=6L+7$ also holds at $L=1$ ($13$) and $L=9$ ($61$); at $L=2$, $m=4$, $M=10$ it is $17$ or $19$.

## Evidence

- `attacks/round29-depth/02-sign-chains.md` Computations 3.2, 3.3, 4.1 and Section 4.3. Scripts `scripts/r29_02_chain.py` (constructor, `fc=21`), `scripts/r29_02_rays.py` (exact closed-flat ray enumerator; validated against `sigma_and_amax` on 327 random spans and against the round-28 support enumeration on 337 chains), `scripts/r29_02_verify.py`.
- Scan over all $L\le9$, $m\in\{L+2,L+3\}$, about $280$ chains, every one with $a_{\max}=2L$: box log `logs/r29_02_halving_scan.log`.
- Witnesses with $m=L+2$, $M=4L+2$ (all `r29_02_chain.py L trials seed Mcap maxflats m same 1.0 0 0 21`, i.e. `fc=21`; seed, trial, maxflats): $L=1$: 3112, 0, 3; $L=2$: 3122, 1, 3; $L=3$: 3006, 1, 2; $L=4$: 3005, 1, 2; $L=5$: 3001, 2, 3; $L=6$: 3002, 0, 2; $L=7$: 3003, 4, 2; $L=8$: 3004, 0, 2; $L=9$: 3192, 2, 3.
- The $M=22$ counterexample (seed 3001, trial 2, `r29_02_chain.py 5 3 3001 30 3 7 same 1.0 0 0 21`), pieces dumped in `attacks/round29-depth/data/r29_02_chain_L5_s3001_t2.txt`: $|\Sigma|=37$ by the closed-flat enumerator and, independently, by the round-28 restricted support enumeration (`r28_02_exact_support.sigma_amax_support(restrict=True)`, 535 s, box log `logs/r29_02_verify_L5_s3001_t2.log`); every ray re-accepted and every rejected candidate re-rejected by the round-28 referee Clifford test; $\mathbb Z_2$-invariants $[5,5]$, $a_{\max}=10$, $e^{\min}(V,t)=10$ by the referee lattice code `r28_06_lattice.lattice_data`.
- Further dumps: `data/r29_02_chain_L6_s3002_t0.txt` ($M=26$, $a_{\max}=12$, 11 qubits), `data/r29_02_chain_L8_s3004_t0.txt` ($M=34$, $a_{\max}=16$, 14 qubits).

## History

- 2026-10-10 created in round 29 by route 02.
- 2026-10-10 refereed Correct after fixes by round 29 route 15 (`attacks/round29-depth/15-referee-02.md`): every $L=1,\dots,9$ re-computed with independent code `scripts/r29_15_ref.py` (own atoms, direction-method flat enumeration checked against brute force over all flats of $\mathbb F_2^n$ for $n\le8$, own closure search for $m\ge9$, own exact $\mu_4$ solver and Clifford test, own Smith form over $R$; $32$ chains, all $a_{\max}=2L$, Definition 2.3 verified from the pieces). Fixes: finiteness and the $T^0$ caveat recorded in the Description, seed added to the Evidence command, scripts added to `proofs`.
- 2026-10-10 coordinator: the referee's precise wording put into the Statement before the first build.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
