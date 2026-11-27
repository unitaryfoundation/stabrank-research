---
id: S34251
aliases: [S34251]
kind: proposition
title: two-term cancellation spectrum - cs + c's' vanishes on all, at most half, or exactly 1/2 + 2^(-h-1) of the common support, and the last costs a common stabilizer group of codimension 2h
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34250]
assumes: []
concludes: []
related: [S0312, S33890, S34106, S34252, S34253]
proofs: [attacks/round52-first-rungs/52-cancellation-rigidity.md]
referees: [attacks/round52-first-rungs/60-referee-52.md]
superseded_by:
tags: [structure, junk, quadric, rigidity]
lean:
statement_sha: 7f5a399e8a6f4925
---

## Statement

Let $s,s'$ be stabilizer states with $F=A_s\cap A_{s'}\ne\emptyset$, $D_F=\dim F$, $c,c'\ne0$, and let $z$ be the fraction of $x\in F$ with $cs(x)+c's'(x)=0$. Then exactly one of: (i) $z=1$ and $s\propto s'$ on $F$; (ii) $z\le\frac12$; (iii) $z=\frac12+2^{-h-1}$ for an integer $1\le h\le D_F/2$, and then the $X$-parts of the common stabilizers of $s,s'$ form a subspace of $V_F$ of codimension exactly $2h$. In particular $s,s'$ share a stabilizer with nonzero $X$-part whenever $z>\frac12+2^{-D_F/2-1}$, and this threshold is attained without sharing for every even $D_F$.

## Description

The zero set is a level set of the ratio $\psi=\kappa i^{L}(-1)^q$. A nonconstant $L$ confines it to a half; otherwise it is $\{q=b\}$, of density $\frac12(1+\mathbb E(-1)^{q+b})$, and the Gauss-sum formula of [[S34250]] with even rank (alternating polar form) gives (iii); [[S34250]](a) converts the radical into common stabilizers. Sharpness: $s=\mathbf 1_F$, $s'=(-1)^{q}\mathbf 1_F$ with $q$ hyperbolic of rank $D_F$.

Line 31's phase rigidity ($z>\frac34\Rightarrow z=1$) and [[S34106]] are the cases $h\ge1$ and $\rho=0$. The tile of [[S0312]] is in (ii) at $z=\frac7{16}$, the minority level set of a rank-$6$ quadric: full-rank quadric cancellation is exactly the kind that shares nothing. Unit terms ([[S33890]]) pair antipodally at junk points covered only by unit terms, so their junk is covered by pair-cancellation sets with this spectrum (route file, Lemma 1.4).
## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Section 1.2 (Proposition 1.3, Lemma 1.4).

## History

- 2026-11-22 created in round 52 by line 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/60-referee-52.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
