---
id: S1043
aliases: [S1043]
kind: computation
title: all 2-term decompositions of w_k for k <= 8; for n = 7, 8, 9 the sieve pair is the unique optimal decomposition of t_2^(n)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0182, S0373]
assumes: []
concludes: []
related: [S0125, S0181, S0403, S1040]
proofs: [attacks/round29-depth/22-A01-four.md, scripts/r29_22_single.py]
referees: [attacks/round29-depth/49-referee-22.md]
superseded_by:
tags: [exact, computation, sieve, rank-2, slice-and-lift, round29]
lean:
statement_sha: 3db30e955d274846
---

## Statement

Let $w_k=\mathbf 1_{\{e_2(x)=0\}}=\mathbf 1_{\{|x|\bmod4\in\{0,1\}\}}$ on $k$ qubits, which is $t_2^{(k+1)}=\mathbf 1_{\{|x|\equiv1\ (4)\}}$ restricted to the odd hyperplane. The numbers of 2-term stabilizer decompositions (and of rank-attaining spans) of $w_k$ are $6\,(4)$, $15\,(15)$, $36\,(36)$, $36\,(36)$ for $k=2,3,4,5$, and for $k=6,7,8$ the only decomposition is $w_k=\frac12(\mathbf 1+(-1)^{e_2})$, with rigid span and depth $2$. Hence $t_2^{(n)}$ has the unique optimal decomposition $\frac12(\mathbf 1_{\mathrm{odd}}+(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$ for $n=7,8,9$.

## Description

Computed by slice-lemma lifts ([[S0373]](4), all levels have $\chi=2$) from the brute-force list on 2 qubits; the depth distribution ($k=3$: 11 spans of depth 0, 4 of depth 2; $k=4,5$: 20 and 16; $k\ge6$: one of depth 2) reproduces round 28 route 03 §2.2 and [[S0182]] ($e^{\min}=0$ for $n\le6$, $2$ for $n\ge7$). The passage from $w_k$ to $t_2^{(k+1)}$ is the parity lift with zero slice, which adds nothing (a nonzero Pauli image of $\mathbf 1$ and one of $(-1)^{e_2}$ cannot cancel: different quadratic parts). Uniqueness at $n=7$ is the input that kills all semi-product decompositions at the top of the chain of [[S1040]]. Uniqueness for all $n\ge7$ is plausible but not computed. Consistent with and sharper than [[S0403]] for $n=7,8,9$: of the Clifford phases $\tau$ allowed there only $\tau\in\{1,(-1)^{e_2}\}$ occur, and they give the same pair of rays, so "unique" is literal (rays and coefficients). For $n\le6$ only the counts for $w_k$ were computed, not for $t_2^{(n)}$ itself.

## Evidence

- `uv run --with numpy python scripts/r29_22_single.py 8` (0.1 s); `attacks/round29-depth/22-A01-four.md` §1.4.

## History

- 2026-10-10 created in round 29 by route 22.
- 2026-10-10 refereed Correct by round 29 route 49 (`attacks/round29-depth/49-referee-22.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
