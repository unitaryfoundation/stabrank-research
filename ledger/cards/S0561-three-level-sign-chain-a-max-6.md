---
id: S0561
aliases: [S0561]
kind: computation
title: a three-level sign chain of multiplicity 3 with dim V = 12 on 7 qubits has a_max(V) = 6; the K <= 3 lattice lemma needs C >= 6
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0101, S0392, S0562]
related: [S0388, S0560, S0426, S0125]
proofs: [attacks/round28-amax/02-bounds.md]
referees: [attacks/round28-amax/06-referee-r28.md]
superseded_by:
tags: [exact, 2-adic, lattice, multiplicity, chain, computer-assisted]
statement_sha: 1c3d669d0702dc54
---

## Statement

There is a stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^7}$ of dimension $12$ with a stabilizer basis of multiplicity $3$ such that $|\Sigma(V)|=14$ and $L_V/L_S(V)\cong R/\varpi^6$, so $a_{\max}(V)=6$. Hence the constant of [[S0388]], if it exists, is at least $6$; and $a_{\max}=6$ is attained at dimension $12$ with multiplicity $3$ (below $2\log_212\approx7.17$, so consistent with [[S0426]]).

## Description

A three-level sign chain ([[S0562]]) on $\mathbb F_2^5\times\mathbb F_2^2$ with structure $T^0=[32]$, $F^0=[8,8]$, $T^1=[8,8]$ ($|Z_1|=10$), $F^1=[2,4,4]$, $T^2=[2,4,4]$ ($|Z_2|=4$): $2+2+2+3+3=12$ pieces, presented depth $6$, and the lattice $L_S(V)$ (fourteen rays, twelve of them the basis) does not catch up at all. In the same runs most three-level chains lose $2$ or more ($a_{\max}\in\{0,2,4\}$), always when some virtual protrusion $w_k$ or some $\epsilon_k\mathbf 1_{Z_k}$ is a stabilizer state or when the last level is too small. Four- and five-level chains (presented depth $8$, $10$) never exceeded $a_{\max}=6$ in $347+158$ exact trials, so the chains do not threaten [[S0426]] as found; whether $L_S$ always catches up after three levels is open (route file Section 2.2).

## Evidence

`attacks/round28-amax/02-bounds.md` Computation 2.6; box run `python3 scripts/r28_02_chain.py 2 150 104 14 3 5 same 0.7`, trial 52, log `attacks/round28-amax/data/r28_02_chain_L2_m5_same.log`; reproducible by `python3 scripts/r28_02_chain_rays.py 2 104 12 5 same 0.7` with trial index 52 (rebuilds the chain from the seed and lists its rays). Exact routine `scripts/r28_02_exact_support.py` (support enumeration; agrees with `r26_04_amax.sigma_and_amax` on every chain with $M\le9$ and on all self-tests).

## History

- 2026-10-06 created and computed in round 28 by route 02.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`): chain rebuilt from seed $104$, trial $52$, and evaluated with independent code (`scripts/r28_06_route02.py one 2 104 52 5 same 0.7`, log `attacks/round28-amax/data/r28_06_chain52.log`): $|\Sigma(V)|=14$, $L_V/L_S\cong R/\varpi^6$, $e^{\min}(V,t)=6$, multiplicity $3$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
