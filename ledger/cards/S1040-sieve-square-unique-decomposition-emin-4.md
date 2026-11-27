---
id: S1040
aliases: [S1040]
kind: computation
title: t_2 tensor t_2 at n0 = 7 has a unique 4-term decomposition; e_min(t_2 tensor t_2) = 4 for every n0 >= 7
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0101, S0124, S0125, S0182, S0373, S0378, S0580, S0581, S0583, S0586, S1042, S1043, S1044]
assumes: []
concludes: []
related: [S0588, S0585, S0386, S0134, S0925, S0627, S1041]
proofs: [attacks/round29-depth/22-A01-four.md, scripts/r29_22_chainc.py, scripts/r29_22_liftc.c]
referees: [attacks/round29-depth/49-referee-22.md]
superseded_by:
tags: [exact, computation, 0/1-target, exchange, sieve, tensor, slice-and-lift, round29]
lean:
statement_sha: 53b253c660929be5
---

## Statement

Let $t_2^{(n_0)}=\mathbf 1_{\{|x|\equiv1\ (4)\}}$ on $n_0$ qubits and $T^{(n_0)}=t_2^{(n_0)}\otimes t_2^{(n_0)}$. For $n_0=7$ the only 4-term stabilizer decomposition of $T^{(7)}$ is the sieve tower square $T^{(7)}=\frac14\sum_{a,b\in\{0,1\}}(-1)^{ae_2(x)+be_2(y)}\mathbf 1_{\mathrm{odd}}(x)\mathbf 1_{\mathrm{odd}}(y)$, so $V_2^{\otimes2}$ is its unique rank-attaining span, with $L_V/L_S(V)\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$. Consequently $e^{\min}(T^{(n_0)})=4$ for every $n_0\ge7$.

## Description

Answers [[S0588]] (yes). On the odd hyperplane $t_2^{(n_0)}$ is $w_N=\mathbf 1_{\{e_2=0\}}$ on $N=n_0-1$ qubits ($w_2=u'$, $w_3=u$), and $e^{\min}$ is unchanged by this restriction ([[S0586]] and extension by zero). By the slice lemma [[S0373]](4) every 4-term decomposition of $w_6\otimes w_6$ is an iterated Pauli lift of one of the 11208 decompositions of $u'\otimes u=w_2\otimes w_3$ ([[S1042]]) along $(2,3)\to(2,4)\to(2,5)\to(2,6)\to(3,6)\to(4,6)\to(5,6)\to(6,6)$ (all levels have $\chi=4$, [[S0580]], [[S0378]]). Exhaustive meet-in-the-middle lifts with exact re-verification, one per orbit of the bit permutations inside each factor, give $8856, 8856, 36, 225, 1296, 1296, 1$ decompositions, the last equal to the product. The counts at $(k,6)$ equal $(\#\mathrm{dec}\,w_k)^2$; Sketch (not part of the proof): they are the "semi-products" $\frac12 d\otimes\mathbf 1+\frac12 d'\otimes(-1)^{e_2}$, and since $w_6$ has a unique decomposition ([[S1043]]) only the product survives at $(6,6)$. The exponents of $L_V/L_S$ are those of $V_2$, $(0,2)$, added pairwise ([[S0124]]). Two parity lifts back to 14 qubits add nothing (character-sum bound: distinct quadratic parts of rank $6$, $6$, $12$ cannot cancel, route file Lemma 4.1). For $n_0\ge8$: lossless restriction to $n_0=7$ ([[S0586]]) gives $\ge4$, [[S0125]] gives $\le4$. The base enumeration is exact by the rank lemma [[S1044]]. Note: this is the first $0/1$ target of rank $M>3$ whose exchange-minimal depth is known to equal $2\log_2M$; it shows the $0/1$ constraint does not cap depth at $2$ at $M=4$, so a logarithmic $0/1$ law $A_{01}(M)\le C\log_2M$ (and hence [[S0925]]) needs $C\ge2$; it says nothing about the exponent in [[S0627]].

## Evidence

- `attacks/round29-depth/22-A01-four.md` §1 to §4 (Theorem 4.0, Lemma 4.1, Corollary 4.2).
- Box `stabrank-r28`: `python3 -u scripts/r29_22_chainc.py logs/r29_22_base_full.pkl logs/r29_22_o1 8 1 1 1 0 0 0 0` (966 s, log `logs/r29_22_o1.log`); `scripts/r29_22_mkprod.py 6 6` + `scripts/r29_22_compare.py` (`equal: True`); independent second lift order $(2,3)\to(3,3)\to(3,4)\to(4,4)\to\dots$ in `logs/r29_22_o2b.log` (see route file §5).
- Lift code validated: numpy and C implementations agree (720/720 on the product preview), single-factor chain reproduces round 28 route 03 §2.2 and [[S0182]].

## History

- 2026-10-10 created in round 29 by route 22.
- 2026-10-10 refereed Correct by round 29 route 49 (`attacks/round29-depth/49-referee-22.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
