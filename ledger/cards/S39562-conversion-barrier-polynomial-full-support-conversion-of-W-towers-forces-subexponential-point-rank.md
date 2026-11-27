---
id: S39562
aliases: [S39562]
kind: proposition
title: conversion barrier - a full-support representation of W_m^(x)J on the odd cosets at polynomial loss over chi forces subexponential fs(|0^n>); under an exponential E-form every optimal W-tower decomposition has a term of dimension O(J log m)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S0030, S0316, S39401, S39561]
assumes: []
concludes: []
related: [S4483, S38330, S38251, S0039]
proofs: [attacks/round60-skeleton-uncertainty/05-and-exponent.md]
referees: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
superseded_by:
tags: [barrier, W-tower, full-support, conversion, AND, round60]
lean:
statement_sha: 915b423b287044fc
---

## Statement

Let $\mathrm{fs}(n)=\mathrm{fs}(|0^n\rangle)$, $c_Q=\lim_n\log_2\mathrm{fs}(n)/n$ (which exists, by $\mathrm{fs}(a+b)\le\mathrm{fs}(a)\mathrm{fs}(b)$), $O\subseteq\mathbb F_2^m$ the odd-weight vectors, and $E_\infty(d)=\lim_wE'(w,w-d)$ with $E'$ as in [[S39561]]. (1) For $m\ge2$, $J\ge1$, every representation of $W_m^{\otimes J}|_{O^J}$ as a combination of $K'$ phases on the affine space $O^J$ has $K'\ge\mathrm{fs}(\lfloor(m-1-\log_2m)J\rfloor)$. (2) If $\theta\ge0$ is fixed and for infinitely many $m$ there are $J\ge1$ and such a representation with $K'\le m^\theta\chi(W_m^{\otimes J})$, then $c_Q=0$. (3) If $E_\infty(d)\ge2^{cd}$ for all $d\ge1$ and some $c>0$, then for all $m\ge2$, $J\ge1$ every optimal stabilizer decomposition of $W_m^{\otimes J}$ has a term whose support has dimension at most $\lceil J\log_2m\rceil+\frac Jc\log_2\lceil m/2\rceil$.

## Description

(1) is [[S39560]] with $A=O^J$, $|S|=m^J$. (2): $\chi(W_m^{\otimes J})\le\lceil m/2\rceil^J$ ([[S0030]]), so $\mathrm{fs}(w)\le m^{\theta}\lceil m/2\rceil^J$ with $w\ge mJ/4$ for $m\ge8$, and $c_Q\le\log_2\mathrm{fs}(w)/w\le4(\theta+1)\log_2m/m\to0$. (3): terms are odd on each block ([[S0316]] and optimality); if all had support dimension $\ge d_0>\lceil J\log_2m\rceil$, [[S39561]] with $\tau=(m-1)J-d_0$ gives $\lceil m/2\rceil^J\ge E_\infty(d_0-\lceil J\log_2m\rceil)$.

Meaning for round 60: line 02's ratio $K_{\rm eff}/K$ cannot be polynomial at any heights (for infinitely many $m$) unless the $\mathbb Z_4$ form of the quadratic uncertainty conjecture (Filmus et al., Williams; `writeup/qup2.tex` section 3) fails; under it the ratio is at least $2^{c_Q(m-1-\log_2m)J}\lceil m/2\rceil^{-J}$. So "AND case plus polynomial conversion" is not a split of the goal: the conversion alone asserts that the point indicator is cheap. Under the $E$-form, no support-uncertainty argument can treat all terms of an optimal W-tower decomposition as near-full; thin or highly twisted terms must be handled directly (see also the tower-step form [[S39567]]).

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, section 1.7.

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/10-referee-05.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
