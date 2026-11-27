---
id: S39486
aliases: [S39486]
kind: conjecture
title: Conj RC_a (rich clusters) - for some a < 1 and C, in the merging run tree of every minimal list of full-support Z4-quadratic phases spanning the W-tower amplitude 1_(E^J), every cluster I has hull dimension at most (2s)^(C |I|^a); the Sinha-Lovitz bound is the case a = 1
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2300, S4394]
assumes: []
concludes: []
related: [S2301, S2303, S39480, S39483, S39485, S39487, S38253]
proofs: []
referees: []
superseded_by:
tags: [conjecture, quadratic-uncertainty-principle, hull, block-elimination, W-tower, round60]
lean:
statement_sha: 8e56ead30c490678
---

## Statement

For $m\ge3$, $J\ge1$, $n=mJ$, let $E\subseteq\mathbb F_2^m$ be the unit vectors and $f_*=1_{E^J}$ (the amplitude of $W_m^{\otimes J}$). Let $s=\mathrm{fs}(f_*)$ be the least number of $\mathbb Z_4$-quadratic phases $i^{a(x)}$ on $\mathbb F_2^n$ whose span contains $f_*$. For $0<a<1$, the $a$-run tree of a list $\mathcal L_0$ of $s$ normalized stabilizer states is defined as follows: threshold $(2s)^{-1}$, $r=\lceil(s/\log_2(2s))^{1/(1+a)}\rceil$; at a node with list $\mathcal L$, run the merging of S2300(3) with each cluster carrying its hull (smallest stabilizer code containing it); if the run stops at a cluster $I$ in code $\mathcal C$, the children are the lists of nonzero normalized $\frac12(I-g)\psi$, $\psi\in\mathcal L\setminus I$, one list for each $g$ in the stabilizer group of $\mathcal C$.

**Conjecture.** There are $a\in(0,1)$ and $C>0$ such that for all $m\ge3$, $J\ge1$ and every list $\mathcal L_0$ of $s$ full-support $\mathbb Z_4$-quadratic phase states whose span contains $f_*$, every cluster $I$ formed anywhere in the $a$-run tree of $\mathcal L_0$ has hull dimension at most $(2s)^{C|I|^a}$.

## Description

The code-dimension lever of S39480(ii), stated as a property of the merging runs themselves. For $a=1$, $C=2$ it is the theorem S2300(2) (merged hulls are at most $(2s)^{2(|I|-1)}$). The step-cost lever is closed for sparse targets (S39481, S39483), so within Sinha-Lovitz-type elimination this is what an exponent below $\frac12$ needs. It implies $\mathrm{fs}(W_m^{\otimes J})\ge n^{(1+a)/a-o(1)}$ (S39487); the reduction needs it for one minimal list only.

Restatement check. (1) S39063: not a scalar law; it is span-dependent hull data along a run, with no fidelity, extent or Gram eigenvalue. (2) Not its conclusion in disguise: a linear peak coexists with exponential hulls (S39485(b)), so the converse fails on general families. (3) No rank ratio or height step (S38721 pattern); one height $J$. (4) S38253(ii): the conclusion stays informative up to $s\approx n^{(1+a)/a}>n^2$. (5) S4455: proofs from it end in near-orthogonality, not pure elimination. (6) S39483: it does not lower the step cost; it shortens the tree.

Calibrations. Rich clusters occur in the barrier family of S38253(i) (S39485(a)). Stars across $q\le J+1$ blocks of a product list have hull $c^q$, which is below $(2s)^{Cq^a}$ while $q^{1-a}\le C\log_2(2s)/\log_2c$, so product decompositions do not refute it at heights $J\le(\log s)^{1/(1-a)}$. Minimal lists for $J=1$ ($\mathrm{fs}(W_m)$, between order $m^2/\log m$ and $2^{\lceil m/2\rceil}$, S2303, S4481) are unknown, so even $J=1$ is untested. The base-uniform analogue RC$_a(\delta_0)$ would give $\mathrm{fs}(|0^n\rangle)\ge n^{(1+a)/a-o(1)}$, the AND question; the sparse support $E^J$ is W-specific. Risk: minimal lists may contain long merging chains (as paths do), in which case the statement is false while the uncertainty bound may still hold. Transfer to $\chi(W_m^{\otimes J})$ and to S0023 needs the full-support conversion of round 60 line 02 and the reductions of line 01; not claimed here.

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.8 and §2.

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
