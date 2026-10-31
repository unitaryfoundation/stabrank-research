---
id: S0335
aliases: [S0335]
kind: theorem
title: S(U) = max_{psi in U} chi(psi); generic product states phi_z^m attain S(m)
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300]
related: []
proofs: [writeup/series/02_spanning_middle_layer.tex]
referees: [attacks/round36-referee/referee-N121.md]
superseded_by:
tags: [spanning, T-state]
statement_sha: c739b23a11746ab9
lean: partial: Dicke.Span.Generic.isGreatest_stabRankSub, Dicke.Span.Generic.thm_spanning_generic, Dicke.Span.Middle.stabRankP_magicT_le_stabRankSub_symSpace (S(U) = max_{psi in U} chi(psi), attained off a finite union of proper subspaces of U, and chi(T^m) <= S(m); the statements about phi_z^m for generic and transcendental z are not formalized)
---

## Statement

For every subspace $U\subseteq\mathbb C^{\mathbb F_2^m}$, $S(U)=\max_{\psi\in U}\chi(\psi)$, the maximum attained off a finite union of proper subspaces of $U$. In particular $S(m)=\max_{\psi\in\mathrm{Sym}_m}\chi(\psi)\ge\chi(D^m_k)$ for every $k$, and $\chi(\phi_z^{\otimes m})\le S(m)$ for $\phi_z=|0\rangle+z|1\rangle$ and every $z\in\mathbb C$, with equality for all but finitely many $z$ and for every $z$ transcendental over $\mathbb Q(i)$.

## Description

Note 2, Theorems 1 and 3 and Corollary 2. Finitely many stabilizer states, so a subspace is spanned by a set of them if and only if its generic vector is; the exceptional set of $z$ is algebraic. Used by [[S0304]] ($\chi(T^{\otimes m})\le S(m)$) and by Note 1d (transcendental $z$ gives $c_{\phi_z}=c_{\mathrm{sym}}$).

## Evidence

`writeup/series/02_spanning_middle_layer.tex` (Theorems 1 and 3, Corollary 2).

## History

- 2026-10-02 card created from Note 2 of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N121.md`): Correct. Finite-union argument, the bound $m|\mathcal W_r|$ on exceptional $z$, and the $\mathbb Q(i)$-forms argument for transcendental $z$ all check, including the degenerate $U=0$. |
