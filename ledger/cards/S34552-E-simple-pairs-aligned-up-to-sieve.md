---
id: S34552
aliases: [S34552]
kind: theorem
title: E-simple pairs are aligned up to the sieve - two terms alone on the essential junk of a large common flat cancel on its mod-4 part and share all stabilizers of s or of S s over it
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0316, S34131, S34250, S34550, S34551]
assumes: []
concludes: []
related: [S34256, S34490, S34132, S0312, S33563, S34553]
proofs: [attacks/round52-first-rungs/62-collective-rigidity.md]
referees: [attacks/round52-first-rungs/66-referee-62.md]
superseded_by:
tags: [Dicke, third-layer, junk, rigidity, mod-4]
lean:
statement_sha: ba1bc30fd2efcf6c
---

## Statement

Let $T$ be a finite set of stabilizer states with odd-weight supports and $\delta_{n,3}=\sum_{s\in T}c_ss$, all $c_s\ne0$. Let $M=\{x:|x|\equiv3\pmod4\}$, $\Lambda_3=\{x:|x|=3\}$, $E=M\setminus\Lambda_3$, $S^{\otimes n}|x\rangle=i^{|x|}|x\rangle$. Let $s,s'\in T$ and let $F\subseteq A_s\cap A_{s'}$ be an affine subspace such that no element of $T\setminus\{s,s'\}$ has a support meeting $F\cap E$, and $|F\cap\Lambda_3|<2^{\dim F-5}$ (this holds if $\dim F\ge14$, or if $F\subseteq\{x:x_\tau=1\}$ for a $3$-set $\tau$ and $\dim F\ge6$). Then:
(a) $c_ss+c_{s'}s'$ vanishes on $F\cap M$.
(b) If the dot product on the direction space $V_F$ has rank $\ge6$, then either $s'\propto s$ on $F$ and $c_ss+c_{s'}s'\equiv0$ on $F$, or $s'\propto S^{\otimes n}s$ on $F$ and $c_ss+c_{s'}s'=2c_ss\mathbf 1_{F\setminus M}$ on $F$.
(c) If in (b) $F=A_s\cap A_{s'}$, then every $v\in V_F$ is the $X$-part of a common stabilizer of $s$ and $s'$ (first case), resp. of $S^{\otimes n}s$ and $s'$ (second case).
(d) If every point of $E$ lies in at most two supports of $T$ (E-simple), then for each $y=\mathbf 1_\tau$ with $|\tau|=3$: any $s,s'$ with $y\in A_s\cap A_{s'}$ and $\dim(A_s\cap A_{s'}\cap\{x_\tau=1\})\ge6$ have $c_ss(y)+c_{s'}s'(y)=0$; the graph of such pairs on the terms through $y$ is triangle-free; at most two terms through $y$ have dimension $\ge\frac{n+9}2$; and $\sum_{s:\,A_s\cap\Lambda_3\ne\emptyset}(2^{\dim A_s-2}-|A_s\cap\Lambda_3|)\le2|E|$.

## Description

(a) is [[S34550]] for a pair; (b) is [[S34551]] for $\psi=s'/s$, with the sign computation $c_{s'}\lambda=-ic_s$ in the second case; (c) is [[S34250]](a) with $\rho=0$ for $(s,s')$, resp. $(S^{\otimes n}s,s')$, which have the same supports ($S$ conjugates $X\mapsto Y$, $Z\mapsto Z$). (d): face flats $A_s\cap\{x_\tau=1\}=\mathbf 1_\tau+\{v\in V_s:v_\tau=0\}$ have dimension $\ge\dim A_s-3$ ([[S34131]]), so two terms of dimension $\ge\frac{n+9}2$ meet in a face flat of dimension $\ge6$; a triangle of pairwise cancellations at $y$ forces a zero coefficient; the mass bound counts each point of $E$ at most twice and uses $|A_s\cap M|\ge2^{\dim A_s-2}$ for covering terms.

Compared with [[S34256]] (all junk of $F$ simple, $\dim F\ge10$, conclusion: aligned), only the essential junk $F\cap E$ need be simple, which is the hypothesis that survives the mod-4 barrier [[S34132]]; the price is the sieve alternative. Both known mechanisms leave the E-simple class: the [[S0312]] tile's sieve pair adds on $M$ and needs a third term at its point $1^70\in E$, and a large set of odd Hamming halves ([[S33563]]) has $\mathbf 1\in E$ in all $n-2$ supports. Whether E-simple decompositions need $\Omega(n^2)$ terms is the question [[S34557]].

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Section 1.3 (Theorem 1.4, Corollary 1.5).

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/66-referee-62.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
