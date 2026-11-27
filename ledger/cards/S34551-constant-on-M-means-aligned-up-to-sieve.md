---
id: S34551
aliases: [S34551]
kind: lemma
title: a phase function constant on the mod-4 class M of a flat of dot rank at least 6 is constant or a multiple of i^|x| there
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34250]
assumes: []
concludes: []
related: [S34131, S34132, S34251, S34252, S34550, S34552]
proofs: [attacks/round52-first-rungs/62-collective-rigidity.md]
referees: [attacks/round52-first-rungs/66-referee-62.md]
superseded_by:
tags: [Dicke, third-layer, rigidity, mod-4, quadratic-forms]
lean:
statement_sha: cf06f81c1677bef9
---

## Statement

Let $F\subseteq\mathbb F_2^n$ be an affine subspace of odd-weight vectors with direction space $V_F$, and suppose the bilinear form $(u,w)\mapsto u\cdot w$ on $V_F$ has rank at least $6$. Let $M=\{x:|x|\equiv3\pmod4\}$ and let $\psi=\kappa\,i^{L}(-1)^{q}$ on $F$ ($\kappa\ne0$, $L$ affine and $q$ of degree $\le2$, both $\{0,1\}$-valued). If $\psi$ is constant on $F\cap M$, then either $\psi$ is constant on $F$ or $\psi(x)=\lambda\,i^{|x|}$ on $F$ for a constant $\lambda$. Consequently, for stabilizer states $s,s'$ with $F\subseteq A_s\cap A_{s'}$: $s'$ is proportional to $s$ on $F\cap M$ if and only if $s'$ is proportional on $F$ to $s$ or to $S^{\otimes n}s$, where $S^{\otimes n}|x\rangle=i^{|x|}|x\rangle$.

## Description

On odd vectors $[x\in M]=\binom{|x|}2\bmod2=:e_2(x)$ and $i^{|x|}=i(-1)^{e_2(x)}$; on $F$, $e_2$ has degree $\le2$ with polar form the dot product on $V_F$. Proof: $F\cap M$ affinely spans $F$ (a quadric vanishing on a hyperplane has polar rank $\le2$), so $L$ is constant; then $q+b$ vanishes on $\operatorname{supp}e_2$ and $\operatorname{supp}(1+e_2)$ splits as $\operatorname{supp}(q+b)\sqcup\operatorname{supp}(1+e_2+q+b)$. By Dickson's weights for degree-$\le2$ functions ($2^D$, $2^{D-1}$, $2^{D-1}\pm2^{D-1-h}$, $2h$ the polar rank) the split is impossible unless one part is empty: the sum $2^{D-1}$ forces two rank-$2$ parts (total rank $\le4$), and the sum $2^{D-1}+2^{D-1-h}$ forces $2^{D-1-j}+2^{D-1-j'}=2^{D-1-h}(2^h-1)$, which has $h\ge3$ binary digits on the right and at most two on the left. So $q+b\in\{0,1+e_2\}$.

Meaning: on $M$ the states $s$ and $S^{\otimes n}s$ are proportional (the sieve pair of [[S34132]] is one function there), so "aligned on $M$" has exactly two global forms on a flat of large dot rank. The alternative is needed: $\frac12\mathbf 1_{\rm odd}-\frac i2S^{\otimes n}\mathbf 1_{\rm odd}=\mathbf 1_{\{|x|\equiv1\,(4)\}}$. With [[S34250]] the second form gives common stabilizers of $s'$ and $S^{\otimes n}s$ for every $X$-part in $V_F$ when $F=A_s\cap A_{s'}$. The least rank for which the lemma holds was not determined.

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Section 1.2 (Lemma 1.3).

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/66-referee-62.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
