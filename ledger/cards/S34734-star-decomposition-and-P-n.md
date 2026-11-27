---
id: S34734
aliases: [S34734]
kind: proposition
title: the star decomposition - 1_Odd minus the binom(n-3,4) first-four-ones cells has E-multiplicity 2, one E-component and exponential junk; P(n), the least number of weight-3-free flats partitioning E on M, satisfies n-6 <= P(n) <= binom(n-3,4)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34554]
assumes: []
concludes: []
related: [S34557, S34671, S34733, S34731, S34732, S34735, S34738, S0351, S0064]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, junk, restricted-class, construction, example]
lean:
statement_sha: e79119ed0436dd56
---

## Statement

Let $M_n=\{x:|x|\equiv3\ (4)\}$, $E_n=M_n\setminus\{|x|=3\}$, and $\mathrm{Odd}=\{x:|x|\text{ odd}\}$. For $P=\{p_1<p_2<p_3<p_4\}\subseteq[n-3]$ let $C_P=\{x\in\mathrm{Odd}:x_{p_k}=1\ (k\le4),\ x_q=0\ (q<p_4,\ q\notin P)\}$. Then the sets $C_P\cap M_n$ partition $E_n$, each $C_P$ is an affine flat with no point of weight $\le3$, and $\mathbf 1_{\mathrm{Odd}}-\sum_P\mathbf 1_{C_P}=\delta_{n,3}$ on $M_n$. Let $P(n)$ be the least number of affine flats $F_j\subseteq\mathrm{Odd}$ with $F_j\cap\{|x|=3\}=\emptyset$ such that the sets $F_j\cap M_n$ partition $E_n$. Then $n-6\le P(n)\le\binom{n-3}4$ for $n\ge7$, and $\chi(D^n_3)\le2P(n)+2$.

## Description

Class (a) of line 68 (bounded $E$-multiplicity) is not inside the classes of [[S34731]] or [[S34733]]. The star $T^\star$ is an $M$-decomposition with $\binom{n-3}4+1$ terms in which:
- every point of $E_n$ lies in exactly two supports;
- $\Gamma$ of [[S34732]] is connected, and its one component has $\binom{n-1-D_1}4$ terms of dimension $\ge D_1$;
- $B=2|E_n|$.

After the sieve of [[S34554]] it is a decomposition of $D^n_3$ with $2\binom{n-3}4+2$ terms and $E$-multiplicity $4$. This is line 62's construction "$\mathbf 1_{\rm odd}$ plus partners".

Proofs. A point of $C_P$ has weight $4+|U|\ge5$ with $|U|$ odd, so $C_P$ misses weight 3 and $C_P\cap M_n\subseteq E_n$. A point of $E_n$ lies only in $C_P$ for $P$ its first four ones. Any admissible family $\{F_j\}$ gives the $M$-decomposition $\mathbf 1_{\rm Odd}-\sum_j\mathbf 1_{F_j}$, hence $\chi_M\le P(n)+1$ and $\chi\le2\chi_M$.

Lower bound, per face: with $x=\mathbf 1_\tau+v$, the $k$ flats meeting $F_\tau\cap E_n$ avoid $v=0$ and so lie in affine hyperplanes $\langle a_j,v\rangle=1$. Then $\prod_j(1+\langle a_j,v\rangle)(1+\sum v_i)(1+e_2(v))=\delta_0$ on $\mathbb F_2^{n-3}$, so $k\ge n-6$.

$P(n)=o(n^3)$ would refute [[S0351]] and beat [[S0064]]; [[S0351]] gives $P(n)=\Omega(n^3)$. [[S34671]] shows a single flat can hold a constant fraction of the weight-7 layer, so counting that layer does not decide $P(n)$. Open: [[S34738]].

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.5 (ii), (iii).

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
