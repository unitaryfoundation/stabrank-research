---
id: S34106
aliases: [S34106]
kind: lemma
title: junk-to-sharing - two stabilizer states proportional on the intersection of their supports share a stabilizer with X-part v for every common direction v
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33800]
assumes: []
concludes: []
related: [S0312, S33564, S34101, S34104]
proofs: [attacks/round52-first-rungs/46-skip-states-and-TD.md]
referees: [attacks/round52-first-rungs/51-referee-46.md]
superseded_by:
tags: [structure, junk, stabilizer-group]
lean:
statement_sha: 8fd0d155e4a53e90
---

## Statement

Let $s,s'$ be stabilizer states on $n$ qubits with affine supports $A_s,A_{s'}$ and direction spaces $V_s,V_{s'}$, suppose $F=A_s\cap A_{s'}\ne\emptyset$ and $s(x)=\kappa\,s'(x)$ for all $x\in F$ and a scalar $\kappa$. Then for every $v\in V_s\cap V_{s'}$ there is a Hermitian Pauli operator $h=\theta X^vZ^w$ with $hs=s$ and $hs'=s'$.

## Description

Proof: take $g=\omega X^vZ^w\in\mathrm{Stab}(s)$, $g'=\omega'X^vZ^{w'}\in\mathrm{Stab}(s')$ ([[S33800]](b)). $F+v=F$, and proportionality on $F$ gives $\omega(-1)^{w\cdot y}=\omega'(-1)^{w'\cdot y}$ on $F$. So $w+w'\in V_F^\perp=V_s^\perp+V_{s'}^\perp$, say $w+w'=u+u'$, and the sign-corrected $gZ^u$, $g'Z^{u'}$ coincide. Combined with the phase rigidity of line 31 (Section 2, item 4: a combination $cs+c's'$ that vanishes on more than $\frac34$ of an affine subspace of $A_s\cap A_{s'}$ vanishes on all of it), the hypothesis holds whenever $cs+c's'$ vanishes on more than $\frac34$ of $F$.

Use at the third layer (route file, Corollary 7). In a strongly $K$-diverse decomposition of $D^n_3$ ([[S34104]]), for a term $s$, a direction $v\in V_s\setminus0$ and $g\in\mathrm{Stab}(s)$ with $X$-part $v$, at most $K-1$ partners $s'$ cancel or copy $s$ on more than $\frac34$ of their common support through $g$. So there are at most $(K-1)2^{n-d_s}$ in all. Aligned junk cancellation is thus limited by diversity, but only weakly: the bound is polynomial only for codimension $O(\log n)$. The cancellations of the known tiles ([[S0312]]) are not aligned. The two block terms agree on $28$ of their $64$ common support points ($\frac7{16}<\frac34$), their phases differ by the quadratic form $\binom{|x|}2$, and they share no stabilizer of nonzero $X$-part. A junk argument for [[S34104]] therefore needs control of quadratic-phase cancellation among three or more terms, which this lemma does not give. Not found in the ledger INDEX (no card on agreement-forced common stabilizers).

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Section 1.5 (Lemma 6, Corollary 7).

## History

- 2026-11-22 created in round 52 by line 46.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/51-referee-46.md (fixes listed there).
