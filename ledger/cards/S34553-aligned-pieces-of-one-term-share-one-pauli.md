---
id: S34553
aliases: [S34553]
kind: proposition
title: carving is collective - aligned or sieve pieces of one term through a common direction share one Pauli, so strong K-diversity allows at most K of them and forbids the face-local cleaning on face flats of dimension above K
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33800]
assumes: []
concludes: []
related: [S34106, S34250, S34254, S34372, S34552, S34555, S34101, S34104]
proofs: [attacks/round52-first-rungs/62-collective-rigidity.md]
referees: [attacks/round52-first-rungs/66-referee-62.md]
superseded_by:
tags: [Dicke, third-layer, diversity, junk, collective]
lean:
statement_sha: 78a20608921cc9f4
---

## Statement

Let $T$ be a finite set of stabilizer states, $s\in T$, $S=S^{\otimes n}$ with $S^{\otimes n}|x\rangle=i^{|x|}|x\rangle$. Call $s'\in T\setminus\{s\}$ an aligned piece of $s$ if $A_{s'}\subseteq A_s$ and $s'\propto s$ on $A_{s'}$, and a sieve piece if $A_{s'}\subseteq A_s$ and $s'\propto Ss$ on $A_{s'}$.
(a) If $v\ne0$ and $g\in\mathrm{Stab}(s)$ has $X$-part $v$, then $g$ stabilizes every aligned piece $s'$ with $v\in V_{s'}$, and $SgS^\dagger$ stabilizes every sieve piece $s'$ with $v\in V_{s'}$.
(b) If $T$ is strongly $K$-diverse (every non-diagonal Hermitian Pauli $Q$ and $\lambda=\pm1$ have $|\{t\in T:Qt=\lambda t\}|\le K$), then every $v\ne0$ lies in $V_{s'}$ for at most $K-1$ aligned pieces and at most $K$ sieve pieces $s'$ of $s$; any $K$ aligned pieces $s_1,\dots,s_K$ satisfy $\sum_j(\dim A_s-\dim A_{s_j})\ge\dim A_s$; and $\sum_{s'\text{ aligned}}(2^{\dim A_{s'}}-1)\le(K-1)(2^{\dim A_s}-1)$.
(c) Let $\tau$ be a $3$-set with $\mathbf 1_\tau\in A_s$, $U=\{u:\mathbf 1_\tau+u\in A_s,\ u_\tau=0\}$ (a linear space), $D=\dim U$, let $p_1,\dots,p_D$ be coordinates on which $U\to\mathbb F_2^{\{p_1,\dots,p_D\}}$ is bijective, and $C_i=\mathbf 1_\tau+\{u\in U:u_{p_1}=\dots=u_{p_{i-1}}=0,\ u_{p_i}=1\}$ (the pieces of [[S34372]]). If the states $s\mathbf 1_{C_i}$, $1\le i\le D$, all lie in $T$ and $T$ is strongly $K$-diverse, then $D\le K$.

## Description

(a): for $g=\omega X^vZ^w$ and $s'=\lambda s\mathbf 1_{A_{s'}}$, $(gs')(x)=\lambda(gs)(x)\mathbf 1_{A_{s'}}(x+v)=s'(x)$ since $A_{s'}+v=A_{s'}$; conjugation by $S$ fixes supports and $X$-parts. (b): $s$ and the pieces lie in one class of $g$; $SgS^\dagger$ need not fix $s$, hence $K$; $K$ direction spaces of total codimension $<\dim A_s$ share a nonzero vector; the sum counts pairs $(s',v)$. (c): the piece $C_i$ has direction $\{u\in U:u_{p_1}=\dots=u_{p_i}=0\}$, and the vector of $U$ that vanishes at $p_1,\dots,p_{D-1}$ (and not at $p_D$) lies in the first $D-1$ of them, so $s$ and $D-1$ pieces share $g$.

The one proved instance of the collective step that W$_\epsilon$ ([[S34220]]) and CR ([[S34555]]) need: a piece inherits all of $\mathrm{Stab}(s)$ above its directions. A partner not contained in $A_s$ inherits only a $2^{\dim(A_s\cap A_{s'})-\dim A_{s'}}$ fraction ([[S34250]](b)), which is why pairwise alignment ([[S34106]], [[S34552]]) gives no common Pauli in general. With [[S34101]]: in a counterexample to W$_\epsilon$ at $n$, a decomposition of excess $e$ can use the face-local cleaning of [[S34372]] only on face flats of dimension $\le e+\epsilon n$. In (c) the pieces are those of [[S34372]] lifted by $\mathbf 1_\tau$.

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Section 1.4 (Proposition 1.6).

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). open card S34104 moved from uses to related; refereed by attacks/round52-first-rungs/66-referee-62.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
