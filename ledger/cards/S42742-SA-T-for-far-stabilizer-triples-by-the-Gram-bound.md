---
id: S42742
aliases: [S42742]
kind: theorem
title: SA_T for 3-dimensional spans of nearly orthogonal stabilizer triples (Gram bound)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-dim-two-spans
uses: [S0001, S41819]
related: [S41673, S42741, S41670]
proofs: [attacks/auto-S41673-dim-two-spans/README.md#02-dim-three]
referees: [attacks/auto-S41673-dim-two-spans/referees.md#03-referee-s42740-s42742]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: 79a141793a668234
---

## Statement

Let $F=\cos^2(\pi/8)$ and $\theta=12-8\sqrt2$. Let $W=\mathrm{span}(s_1,s_2,s_3)$ for $n$-qubit stabilizer states of which $\tau\le2$ lie in $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$, and suppose $\sum_{i<j}|\langle s_i|s_j\rangle|^2\le\frac{(3-\tau)^2}{12}(1-\theta)^2$. Then $\mathrm{cap}_W(T^{\otimes n})\le3F^n$.

## Description

$\mathrm{cap}_W=u^*G^{-1}u\le\|u\|^2/\lambda_{\min}(G)$ with $u_i=\langle s_i|T^{\otimes n}\rangle$ and $G$ the Gram matrix. $G=I+E$ with $E$ traceless Hermitian, $\|E\|_F^2=2p$, so $\lambda_{\min}(G)\ge1-2\sqrt{p/3}$; and $\|u\|^2\le(\tau+(3-\tau)\theta)F^n$ by [[S41819]] (Theorem 1.1 of its proof file: every non-top stabilizer state has fidelity at most $\frac12F^{n-2}=\theta F^n$). The hypothesis forces $p<\frac34$, so the $s_i$ are automatically independent. Examples: no top member and every pair orthogonal or at $m\ge6$; one top member and $m\ge7$; two top members and $m\ge9$. Covers far triples, the opposite regime to [[S42741]]. Does not move [[S41800]] or [[S41810]] by itself.

Proof: `attacks/auto-S41673-dim-two-spans/README.md#02-dim-three`, Section 2, Lemma 3, and Theorem 3, case 6.

## Evidence

Proof file, Lemma 3.

## History

- 2026-12-02 created by agent D (claim PR #77, ids S42740-S42779).
- 2026-12-02 refereed Correct with minor fixes (`attacks/auto-S41673-dim-two-spans/referees.md#03-referee-s42740-s42742`): citation of Theorem 1.1 of the [[S41819]] proof file for the non-top fidelity bound, and the decimal of $(1-\theta)^2$ in the proof file; both applied.
