---
id: S4021
aliases: [S4021]
kind: theorem
title: Deep 4-cell support exponents 6, 5 and 0 on hull subflats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010, S4019, S4020]
assumes: []
concludes: []
related: [S3203, S2782, S4012]
proofs: [attacks/round35-repair/W2-L-note.md#s4021]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, deep-4-cell, support-bound, layer-cell-hull]
lean:
statement_sha: 4db3a3ef671d34df
---

## Statement

In the setting of [[S4019]], let $x_0\in\Omega_T^\circ$, and put $b:=0$ in type III with $e=1$; $b:=5$ in types I, II with $e_1-e_3\ge2$; $b:=6$ otherwise. Every affine flat $F$ with $x_0\in F\subseteq F_*(T)$ satisfies $|\mathrm{supp}_F(g_T^H)|\ge2^{\dim F-b}$, and $b$ is a cell exponent of $T$ on $F$.

## Description

Route 46 Theorem 4.2(3), the surviving part of S3203 clause 3, cutting the generic exponent $9$. With S4012: a singleton-pinned $E\subseteq F_*(T)$ holds no unpunctured flat through $x_0$ of dimension above $b$. With S4015 the threshold on $F_*(T)$ is $d^+(b,k-r_1(T))$.

What was wrong with S3203 clause 3: "$W\cap\mathrm{Ov}_5(H)\ne\emptyset$" and the Kraft sum over $c_l\le7$ fail on E2 of R19 ($\mathrm{Ov}_5(H)=\emptyset$, all punctures of codimension $8$), and $d_{\mathrm{tr}}^*=k+4$ fails (E2's $W$). The route has $(16,17)$ at $k=3$.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4021.
- `attacks/round35-repair/referee-R19.md`, E2 and S3203.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3203 clause 3.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. S4019 at type III, $e=1$; S4020 otherwise. I recomputed Phi, the degree-6 atoms and the second linear lock at $\delta\ge2$ that gives degree 5. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
