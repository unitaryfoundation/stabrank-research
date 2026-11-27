---
id: S34490
aliases: [S34490]
kind: proposition
title: cell rigidity (corrected form of line 52 Proposition 1.9) - dense junk in a k-term cell cancels identically, a junk flat only forces shared stabilizers
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34250, S34251, S34252, S34253]
assumes: []
concludes: []
related: [S34255, S34256, S33890]
proofs: [attacks/round52-first-rungs/52-cancellation-rigidity.md, attacks/round52-first-rungs/60-referee-52.md]
referees: []
superseded_by:
tags: [structure, junk, rigidity, NORM-BASED]
lean:
statement_sha: c273516dbed6b392
---

## Statement

Let $\psi:\mathbb F_2^n\to\{0,1\}$ and let $T$ be a finite set of stabilizer states with $\psi=\sum_{s\in T}c_ss$, all $c_s\ne0$. For $S\subseteq T$ with $|S|=k\ge2$ put $B_S=\bigcap_{s\in S}A_s$ and $\mathcal C_S=\{x:\{s\in T:x\in A_s\}=S\}$. For a flat $B'\subseteq B_S$ put $\Delta(B')=\max_{s\ne s'\in S}\dim(A_s\cap A_{s'})-\dim B'$. Let $\theta^*_k$ be the supremum, over flats $B$ and functions $f\not\equiv0$ on $B$ that are combinations of $k$ functions $i^{L}(-1)^q$ ($L$ affine, $\deg q\le2$), of the fraction of $B$ on which $f$ vanishes. Then $\theta^*_2=\theta^*_3=\frac34$, and $\theta^*_k\le1-2^{-3(k-1)}$ for all $k$.

(a) Suppose more than $\theta^*_k|B_S|$ points $x\in\mathcal C_S$ have $\psi(x)=0$. Then $\sum_{s\in S}c_ss\equiv0$ on $B_S$, $\psi\equiv0$ on $\mathcal C_S$, and some two elements of $S$ have common stabilizers whose $X$-parts form a space of dimension at least $\dim B_S-\Delta(B_S)-2\log_2(k-1)$.

(b) Suppose $\{x\in\mathcal C_S:\psi(x)=0\}$ contains a flat $B'$. Then some two elements of $S$ have common stabilizers whose $X$-parts form a space of dimension at least $\dim B'-\Delta(B')-2\log_2(k-1)$. Here $\sum_{s\in S}c_ss$ need not vanish on $B_S$.

## Description

This is line 52's Proposition 1.9 with its flat clause corrected. The route file says "the same conclusion holds" when the junk contains a flat, and the Description of [[S34256]] says such a cell "cancels identically". Both are false. Take $\mathbf 1_{\{x_1=1\}}=\frac12\mathbf 1-\frac12(-1)^{x_1}$. Its single cell $S=T$ has $B_S=\mathbb F_2^n$, its junk is the flat $\{x_1=0\}$, and the cell holds every target point. Only the stabilizer clause survives. Here it gives dimension $\ge n-2$, and the true value is $n-1$.

Proof.
- On $\mathcal C_S$ only the terms of $S$ are nonzero, so $\sum_{s\in S}c_ss=\psi$ there.
- For (a): the restriction of this sum to $B_S$ vanishes on more than a $\theta^*_k$ fraction, so it is identically $0$.
- The values $\theta^*_2=\theta^*_3=\frac34$ are [[S34251]] and [[S34252]]; the general upper bound is the Warning clause of [[S34253]].
- The stabilizer clauses come from [[S34253]], flat form with $B'=B_S$ for (a) and with $B'$ itself for (b).

"Aligned" ($\rho=0$ for the pair) is not claimed. An identically cancelling three-term cell has $\rho=1$ for every pair ([[S34252]]). For $k=2$, (a) needs only zero density $>\frac12$, in the weaker form of [[S34251]](iii). A $0/1$ target is used only through "$\psi=0$ at junk points".

## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Section 1.6 (Proposition 1.9), Theorems 1.5, 1.6, Corollary 1.7; correction and counterexample in `attacks/round52-first-rungs/60-referee-52.md`, Section 5.

## History

- 2026-11-22 created in round 52 by referee line 60, as the corrected statement of line 52's Proposition 1.9.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
