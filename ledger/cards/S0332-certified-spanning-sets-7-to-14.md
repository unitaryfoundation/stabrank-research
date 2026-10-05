---
id: S0332
aliases: [S0332]
kind: computation
title: S(7..14) <= 12, 15, 18, 24, 36, 45, 54, 81 by verified real stabilizer spanning sets
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300]
related: [S0331]
proofs: [writeup/series/02d_spanning_verified.tex, attacks/dicke-program/proofs/spanning_vetting/RESULTS.md, attacks/dicke-program/proofs/spanning_vetting/verify_independent.py]
referees: []
superseded_by:
tags: [spanning, computation, upper-bound]
statement_sha: 2d2d11d0d25cbc3e
lean: partial: Dicke.Span.Bound.stabRankSub_symSpace_seven_le, Dicke.Span.Bound.stabRankSub_symSpace_eight_le, Dicke.Span.Bound.stabRankSub_symSpace_nine_le, Dicke.Span.Bound.stabRankSub_symSpace_eleven_le, Dicke.Span.Bound.stabRankSub_symSpace_twelve_le, Dicke.Span.Bound.stabRankSub_symSpace_thirteen_le, Dicke.Span.Bound.stabRankSub_symSpace_fourteen_le (the inequalities S(7), S(8), S(9), S(11), S(12), S(13), S(14) <= 12, 15, 18, 36, 45, 54, 81, obtained from the lift and the small values rather than from the certified sets; S(10) <= 24 is not formalized, the lift gives 27)
---

## Statement

$S(7)\le12$, $S(8)\le15$, $S(9)\le18$, $S(10)\le24$, $S(11)\le36$, $S(12)\le45$, $S(13)\le54$, $S(14)\le81$, each witnessed by a list of linearly independent real stabilizer vectors of the stated size whose rational span contains $\mathrm{Sym}_m$ (block profiles $(5,2)$, $(5,3)$, $(5,4)$, $(5,3,2)$, $(5,5,1)$, $(5,5,2)$, $(5,5,3)$, $(5,5,4)$). Consequently $c_{\mathrm{sym}}\le\log_2(54)/13=0.44268\ldots$.

## Description

Note 2d, Theorem 1 and Corollary 2. The lists were found by a block-structured search (`proofs/spanning_certificates/`) and re-verified by an independent exact verifier written from the term conventions alone (`proofs/spanning_vetting/verify_independent.py`: exact stabilizer test in canonical $\mathbb Z_4$ form, Fraction elimination over $\mathbb Q$, integer re-check of every spanning identity on all $2^m$ coordinates, with negative controls); in every case the rank equals the list size, so no vector is redundant. No value $S(m)=r$ is asserted for $m\ge7$; the known lower bounds are $S(m)\ge m+1$ and $S(7)\ge8$. The exponent bound $0.4427$ is superseded by [[S0331]]; the certificates remain the base cases of the lift [[S0330]] for $m\le14$.

## Evidence

`writeup/series/02d_spanning_verified.tex`; certificates `attacks/dicke-program/proofs/spanning_certificates/certificate_m{m}_r{r}_real.json`; verifier results and SHA-256 hashes in `attacks/dicke-program/proofs/spanning_vetting/RESULTS.md`; vector lists in Notes 2b and 2c (`writeup/series/02b_spanning_certificates.tex`, `writeup/series/02c_spanning_extension.tex`, unvetted exports of the same JSON).

## History

- 2026-10-02 card created from Note 2d of the Dicke series.
