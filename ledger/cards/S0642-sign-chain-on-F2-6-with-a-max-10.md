---
id: S0642
aliases: [S0642]
kind: computation
title: a sign chain on base F_2^6 (9 qubits, dim 30) has a_max = 10 and one on F_2^7 (10 qubits, dim 40) has a_max = 12; refutes the room law S0669 and a_max <= n
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0392, S0562]
related: [S0669, S0667, S0640, S0663, S0426]
proofs: [attacks/round29-depth/02-sign-chains.md, scripts/r28_02_chain.py, scripts/r29_02_rays.py, scripts/r29_02_verify.py]
referees: [attacks/round29-depth/15-referee-02.md]
superseded_by:
tags: [exact, 2-adic, lattice, chain, computer-assisted, counterexample, round29]
statement_sha: ec8d1e16e72f506b
---

## Statement

There is a sign chain ([[S0562]]) with $6$ levels on base $\mathbb F_2^6$, multiplicity $3$, spanning $V\subseteq\mathbb Q(i)^{2^9}$ with $\dim V=30$, $|\Sigma(V)|=70$ and $L_V/L_S(V)\cong R/\varpi^{10}$, so $a_{\max}(V)=10$; and one with $7$ levels on base $\mathbb F_2^7$, $V\subseteq\mathbb Q(i)^{2^{10}}$, $\dim V=40$, $|\Sigma(V)|=130$, $L_V/L_S(V)\cong R/\varpi^{12}$. Hence the room law [[S0669]] ($a_{\max}\le2(m-2)$ on base $\mathbb F_2^m$) is false at $m=6,7$, and $a_{\max}(V)\le n$ fails already on $n=9$ qubits.

## Description

Both chains come from the round-28 random constructor (random codimension $1$ or $2$ for the $\epsilon$-matching flips, bias $0.95$, `same` partitions, up to four flats per partition). Codimension-$2$ flips keep $3/4$ of a flat per level instead of $1/2$, so more levels fit in the same base at the price of more flats: the first chain has structure $T^0=[64]$ ($|Z_0|=48$), $F^0=[16,32]$, $T^1$ ($|Z_1|=24$), $F^1=[8,16]$, $T^2$ ($|Z_2|=14$), $F^2=[2,4,8]$, $T^3$ ($|Z_3|=10$), $F^3=[2,2,2,4]$, $T^4$ ($|Z_4|=6$), $F^4=[2,2,2]$, $T^5$ ($|Z_5|=3$), and loses only level $0$ ($e^{\min}(V,\epsilon_k\mathbf 1_{Z_k})=0,2,4,6,8,10$). Also $a_{\max}=10>2\log_230$, a further counterexample to [[S0426]]. Room in the base still appears to bound the depth (route 03, [[S0669]] Description: $|Z_k|$ strictly decreases along a live run, giving $a_{\max}\le2(2^m-2)$ for the chain target), but the measure is not $m$ itself.

## Evidence

- `attacks/round29-depth/02-sign-chains.md` Sections 4.4 and 4.6.
- First chain: `python3 scripts/r29_02_chain.py 5 2000 2902 45 4 6 same 0.95`, trial 591 (box log `logs/r29_02_chain_L5_m6_same95.log`); rebuilt and checked by `scripts/r29_02_verify.py 5 2902 591 45 4 6 same 0.95 0 1`: closed-flat enumerator and round-28 restricted support enumeration agree ($70$ rays, $206$ atom-union flats), referee Clifford test re-accepts all $70$, referee lattice code gives $\mathbb Z_2$-invariants $[5,5]$, $a_{\max}=e^{\min}(V,t)=10$ (box log `logs/r29_02_verify_L5_s2902_t591.log`); pieces in `attacks/round29-depth/data/r29_02_chain_L5_m6_s2902_t591.txt`.
- Second chain: `python3 scripts/r29_02_chain.py 6 2000 2903 48 4 7 same 0.95`, trial 1954 (box log `logs/r29_02_chain_L6_m7_same95.log`); `r29_02_verify.py 6 2903 1954 48 4 7 same 0.95 0`: $130$ rays, referee lattice $[6,6]$, $a_{\max}=12$ (box log `logs/r29_02_verify_L6_s2903_t1954.log`); the round-28 restricted support enumeration agrees ($130$ rays, $207$ atom-union flats, $a_{\max}=12$; `logs/r29_02_verify_L6_s2903_t1954_B.log`).

## History

- 2026-10-10 created in round 29 by route 02.
- 2026-10-10 refereed Correct by round 29 route 15 (`attacks/round29-depth/15-referee-02.md` Sections 2.2, 3): both chains rebuilt with the round-28 constructor `r28_02_chain.build_chain` (chain 1 equal to the dump), Definition 2.3 of [[S0562]] verified from the pieces (multiplicity $3$, coefficients $c_k$, target $\pm\epsilon_L\mathbf 1_{Z_L}$), and re-evaluated with independent code `scripts/r29_15_ref.py`: $70$ rays, $L_V/L_S\cong R/\varpi^{10}$, $e^{\min}(V,t)=10$ ($n=9$, $M=30$); $130$ rays, $R/\varpi^{12}$, $e^{\min}(V,t)=12$ ($n=10$, $M=40$).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
