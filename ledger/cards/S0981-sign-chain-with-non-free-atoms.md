---
id: S0981
aliases: [S0981]
kind: computation
title: a sign chain with M = 6 on 5 qubits whose atom closure is V itself and has a_max 2 - non-free top atoms exist
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562, S0825, S0822, S0100]
related: [S0980, S0827, S0983, S0984]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [computation, chain, atoms, counterexample, round29]
statement_sha: f655d1f0dc298468
---

## Statement

Exact finite computation. The sign chain with $m=4$, $L=1$: $T^0=\mathbb F_2^4$, $q^0=x_1x_4$, $F^0_1=\{x_1=0\}$, $F^0_2=\{x_1=1,x_4=0\}$, all $c_j=0$, $e_j=+1$; $T^1_1=\{x_1=0\}$ with $q^1_1=x_2x_3+x_4$, $T^1_2=F^0_2$ with $q^1_2=0$ ($n=5$, $M=6$, target $t=-\mathbf 1_{Z_1\times1}$) has $6$ nonzero atoms, so $V^{\rm at}=V$; its two non-flat atoms (the level sets of $x_2x_3+x_4$ on $\{x_1=0\}\times1$) are not free; $\Sigma(V)$ has $38$ rays, the exponents of $L_V/L_S(V)$ are $[0,0,0,0,0,2]$ and $e^{\min}(V,t)=2$. Adding one ladder state $\mathbf 1_{\{x_1=0,x_4=1\}\times1}$ gives $V'$ of dimension $7$ with $96$ rays and $a_{\max}(V')=0$. Command: `uv run --with numpy python scripts/r29_19_chain.py` (about 1 s).

## Description

Refutes the hand-back form of route 11's Conjecture B3.5: "every non-flat atom of a sign chain is free, so $V^{\rm at}$ has relaxed exponent $0$". Here the atom closure adds nothing and the depth stays $2$. It does not refute B3.5's linear-dimension form (route 11 Computed B3.4, Question [[S0984]]), since $\dim V'=M+1$ works here. The cause is the top quadric (half-rank $1$, balanced), exactly as [[S0980]] predicts; the ladder ([[S0822]]) repairs it with one state. Ray enumeration and Smith exponents by `scripts/r26_04_amax.py` (complete $5^M$ enumeration); the depth of $t$ is the least $e$ for which adjoining $\varpi^et$ does not change the elementary divisors of $L_S$.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Example 3.3; `scripts/r29_19_chain.py`.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0981 section). Rebuilt from the S0562 definition with independent code: `uv run --with numpy python scripts/r29_32_chain.py s0981` reproduces the chain sum $-\mathbf 1_{Z_1\times1}$, $6$ atoms, $2$ non-free atoms, $38$ rays, exponents $[0^5,2]$, $e^{\min}=2$, and $\dim V'=7$ with $96$ rays and $a_{\max}=0$. A half-rank-2 variant (`... hr2`) behaves the same way. Description clarified (which form of B3.5 is refuted); S0984 added to `related`. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
