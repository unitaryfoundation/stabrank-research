---
id: S42741
aliases: [S42741]
kind: theorem
title: SA_T for 3-dimensional stabilizer spans with a pair at distance at most 2, and delimited cases at distance 3, 4, 5
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-dim-two-spans
uses: [S0001, S4550, S41819, S42041, S42042, S42740]
related: [S41673, S41670]
proofs: [attacks/auto-S41673-dim-two-spans/README.md#02-dim-three]
referees: [attacks/auto-S41673-dim-two-spans/referees.md#03-referee-s42740-s42742]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: 77526bacb0527c4a
---

## Statement

Let $F=\cos^2(\pi/8)$ and let $W$ be spanned by three linearly independent $n$-qubit stabilizer states $s_1,s_2,s_3$, with $D=n-\mathrm{rank}(G(s_1)\cap G(s_2)\cap G(s_3))$ (signed intersection). Let $a,b\in W$ be non-parallel stabilizer states and $m=n-\mathrm{rank}(G(a)\cap G(b))$. Call a stabilizer state in $W\setminus\mathrm{span}(a,b)$ a third state, and call a state top if it lies in $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$. Then $\mathrm{cap}_W(T^{\otimes n})<3F^n$ in each of the following cases: (1) $m\le2$; (2) $m=3$ and $D\notin\{7,8\}$; (3) $m=3$ and some third state is not top; (4) $m=4$ and $D\ge13$, or $m=4$, $D\ge9$ and some third state is not top; (5) $m=5$, $D\ge14$ and some third state is not top.

## Description

Take $C$ the code of $G(a)\cap G(b)$ (dimension $2^m$) and $s$ a third state outside $C$; by [[S42740]] its projection has $\mu^2\in\{0,2^{-(D-m)}\}$, and
$$\mathrm{cap}_W/F^n\le\xi^m+\frac{(\sqrt{f(s)/F^n}+\mu\sqrt{f(s')/F^n})^2}{1-\mu^2},\qquad \xi=1/F,$$
with $f\le F^n$ and $f\le\theta F^n$ ($\theta=12-8\sqrt2$) for non-top states ([[S41819]]; the bound for every non-top state is Theorem 1.1 of its proof file, the Statement giving the two largest values). In the Statement, $G(a)\cap G(b)$ is the set intersection of the two signed stabilizer groups, i.e. the signed intersection, as for $D$. $\mu=0$ splits $W$ orthogonally. Small $D$ is [[S42041]]; $m=1$ is [[S42042]](a). Each case is an explicit inequality in $\mathbb Q(\sqrt2)$, checked exactly in the proof file. Consequence: a 3-dimensional counterexample to [[S41673]] has every pair at $m\ge3$, and if some pair has $m=3$ then $D\in\{7,8\}$ and every third state for that pair is top. Does not move [[S41800]] or [[S41810]] by itself.

Proof: `attacks/auto-S41673-dim-two-spans/README.md#02-dim-three`, Sections 2 to 4, Theorem 3 cases 1 to 5; the remaining configurations are listed in Section 5.

## Evidence

Proof file, Theorem 3 and Section 5.

## History

- 2026-12-02 created by agent D (claim PR #77, ids S42740-S42779).
- 2026-12-02 refereed Correct with minor fixes (`attacks/auto-S41673-dim-two-spans/referees.md#03-referee-s42740-s42742`); the referee supplied exact checks for case (3) at $D=8$ and case (5). Fixes applied: the citation for the non-top fidelity bound is now Theorem 1.1 of the [[S41819]] proof file, and the proof file's decimals are corrected. The referee asked for "signed" in the definition of $m$; the Statement is sealed, and $G(a)\cap G(b)$ there is the set intersection of signed groups, which is the signed intersection, so the Description says so.
