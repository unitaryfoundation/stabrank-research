---
id: S0333
aliases: [S0333]
kind: theorem
title: S(m) = m + 1 for 3 <= m <= 5 and S(6) = 8
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300]
related: []
proofs: [writeup/series/02_spanning_middle_layer.tex]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [spanning, exact-values]
statement_sha: 8bf55c3c182443b5
lean: partial: Dicke.Span.Bound.stabRankSub_symSpace_le_five, Dicke.Span.Bound.stabRankSub_symSpace_five (S(m) = m + 1 for m <= 5; S(6) = 8 is not formalized, the Lean bound at m = 6 is S(6) <= 9)
---

## Statement

$S(m)=m+1$ for $3\le m\le5$, and $S(6)=8$. Explicitly, with $\{1,\dots,6\}=A\sqcup B$, $|A|=|B|=3$, and $u_A(x)=(-1)^{\binom{|x_A|}2}$, $u_B(x)=(-1)^{\binom{|x_B|}2}$ on the odd-weight strings, $u_A+u_B=2(\delta_{6,1}-\delta_{6,5})$, and $u_A$, $u_B$ together with six permutation-symmetric stabilizer states span $\mathrm{Sym}_6$.

## Description

Note 2, Proposition 6. The lower bound $S(m)\ge\dim\mathrm{Sym}_m=m+1$ is trivial; the permutation-symmetric stabilizer states span a space of dimension $\min(m+1,6)$ (Note 4, Corollary 2), which gives $S(m)=m+1$ up to $m=5$; at $m=6$ the note proves $S(6)\ge8$ and exhibits eight spanning states. The identity (5) is also checked in exact arithmetic. Input to [[S0331]] and to the best-bound table of Note 6g.

## Evidence

`writeup/series/02_spanning_middle_layer.tex` (Proposition 6), `writeup/series/04_symmetric_stabilizer_states.tex` (Corollary 2).

## History

- 2026-10-02 card created from Note 2 of the Dicke series.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. Note 2 Prop 6 with Note 4 Cor 2. Span $V_m$, lower bound $S(6)\ge8$ and identity (5) rederived by hand. |
