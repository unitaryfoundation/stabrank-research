---
id: S38943
aliases: [S38943]
kind: lemma
title: mod-4 normal form - any k stabilizer states on m qubits are, on some coordinate set I with log|I| at least log(m)/6^k - 2k - 3, either zero at all units and 5-sets of I or constant on units with weight-5 values differing only by an edge-parity sign
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001]
assumes: []
concludes: []
related: [S38645, S38944, S38945, S38642]
proofs: [attacks/round59-bk-star/09-imitation-rank.md]
referees: [attacks/round59-bk-star/16-referee-09.md]
superseded_by:
tags: [Ramsey, stabilizer-functions, mod-4, weight, imitation-rank]
lean:
statement_sha: 89d551e1ac590f0d
---

## Statement

Write each stabilizer state on $m$ qubits as $s=\kappa\,\mathbf 1_A\,i^{Q}$ with $A$ affine and $Q(x)=\sum_a\lambda_ax_a+2\sum_{a<b}\beta_{ab}x_ax_b\pmod4$ ($\lambda_a\in\mathbb Z_4$, $\beta_{ab}\in\mathbb F_2$). Let $s_1,\dots,s_k$ be stabilizer states on $m$ qubits and $L=\log_2m$. There is $I\subseteq[m]$ with $\log_2|I|\ge L/6^k-2k-3$ such that for each $j$ either
(dead) $s_j(e_a)=s_j(1_S)=0$ for all $a\in I$ and all $S\subseteq I$ with $|S|=5$, or
(live) there is $\nu_j\ne0$ with $s_j(e_a)=\nu_j$ and $s_j(1_S)=(-1)^{e(\beta^j[S])}\nu_j$ for all $a\in I$ and all $S\subseteq I$ with $|S|=5$,
where $e(\beta^j[S])=\sum_{\{a,b\}\subseteq S}\beta^j_{ab}$.

## Description

Proof. For each $j$ in turn, with columns $h^j_a=H_je_a$ of $A_j=\{x:H_jx=u_j\}$: either a column value repeats $N^{1/6}$ times (keep those; then $1_S\in A_j$ for odd $|S|$ iff that value is $u_j$), or there are $\ge N^{5/6}$ distinct columns, and a greedy choice avoiding the $\le(p+1)^4$ values $u_j+\sum_{S'}h$, $|S'|\le4$, gives $\ge\lfloor(N^{5/6}/2)^{1/5}\rfloor$ coordinates on which no $1_S$, $1\le|S|\le5$, lies in $A_j$. Then pigeonhole $(\lambda^j_a)_j\in\mathbb Z_4^k$. For live terms $Q_j(1_S)=5\lambda_j+2e(\beta^j[S])\equiv\lambda_j+2e(\beta^j[S])$. It replaces the 5-uniform hypergraph Ramsey step of referee 08 R4 (round 59) by a dichotomy costing one sixth power per term, and leaves the edge data as a colouring instead of homogenizing it. It is the exact form of the mod-4 wall (S38645): on a large set, bounded-rank data separate weight 1 from weight 5 only through edge parities. Used in S38945.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.0, §1.2 Lemma 3.

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/16-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
