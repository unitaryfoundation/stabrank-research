---
id: S0404
aliases: [S0404]
kind: proposition
title: the sieve target has a whole-web Pauli split iff n = 0 mod 4 (n >= 7)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0403, S4221]
related: [S0209, S0405, S0182]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: [attacks/round37-referee/referee-R09.md]
superseded_by:
tags: [exact, projection, rank-2, sieve]
statement_sha: 31ba9f5d62731d5a
---

## Statement

Let $n\ge7$ and $t_2=\mathbf 1_{\{|x|\equiv1\ (4)\}}$. There is a Hermitian Pauli $P$ with $\Pi_{+P}t_2\ne0\ne\Pi_{-P}t_2$ and $\chi(t_2)=\chi(\Pi_{+P}t_2)+\chi(\Pi_{-P}t_2)$ (equivalently, by [[S0203]], a rank-attaining decomposition with $P$-invariant span and $Pt_2\ne\pm t_2$) if and only if $n\equiv0\pmod4$. In that case every such $P$ has $X$-part $\mathbf 1=(1,\dots,1)$, and $X^{\otimes n}$ fixes $\mathbf 1_O$ and negates $(-1)^{e_2}\mathbf 1_O$.

## Description

Route 03 of round 26, Prop 3.3. Both projections must be multiples of stabilizer states, which have constant modulus on their support. This forces $S+a=S$ or $S\cap(S+a)=\emptyset$ ($a$ the $X$-part). The first case reduces to a hyperplane cut of $S$ into two flats, which is impossible. The second forces $S\sqcup(S+a)=O$, hence $a=\mathbf 1$ and $4\mid n$. When $4\mid n$ the sieve pair is orthogonal and splits along $X^{\otimes n}$, and the recursion of [[S0405]] is tight ($e^{\min}=2=2\cdot1$). For $4\nmid n$ the target has no split tree at all. Computed for all Hermitian Paulis at $n\le8$, and for the relevant ones at $n\le12$: the splitting Paulis at $n=8,12$ are exactly $\pm X^{\mathbf 1},\pm X^{\mathbf 1}Z^{\mathbf 1}$.

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §3, Prop 3.3; `scripts/r26_03_invariant_subwebs.py` Parts C, D, log `attacks/round26-towers/data/r26_03_invariant_subwebs.log`.

## History

- 2026-10-05 created and proved in round 26 by route 03.
- 2026-10-31 Edge S0203 re-pointed to S4221: the parenthetical equivalence uses the rank equalities and concatenation; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R09.md`): Minor. Case analysis on $a$ is sound in both directions. $O,e_2$ are undefined in the sealed text (read from S0403), and the sealed parenthetical cites refuted S0203; S4221 supplies it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
