---
id: S0332
aliases: [S0332]
kind: computation
title: S(7..14) <= 12, 15, 18, 24, 36, 45, 54, 81 by verified real stabilizer spanning sets
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300]
related: [S0331]
proofs: [writeup/series/02d_spanning_verified.tex, attacks/dicke-program/proofs/spanning_vetting/RESULTS.md, attacks/dicke-program/proofs/spanning_vetting/verify_independent.py]
referees: [attacks/auto-S0332-referee-spanning-sets/referees.md#01-referee-s0332]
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

2026-12-02: the eight certificate files were absent from the repository after the prune of 2026-10-27 (the pointer above names them by a template) and were restored from an older checkout, with SHA-256 equal to the values recorded in `RESULTS.md`: `attacks/dicke-program/proofs/spanning_certificates/certificate_m7_r12_real.json`, `attacks/dicke-program/proofs/spanning_certificates/certificate_m8_r15_real.json`, `attacks/dicke-program/proofs/spanning_certificates/certificate_m9_r18_real.json`, `attacks/dicke-program/proofs/spanning_certificates/certificate_m10_r24_real.json`, `attacks/dicke-program/proofs/spanning_certificates/certificate_m11_r36_real.json`, `attacks/dicke-program/proofs/spanning_certificates/certificate_m12_r45_real.json`, `attacks/dicke-program/proofs/spanning_certificates/certificate_m13_r54_real.json`, `attacks/dicke-program/proofs/spanning_certificates/certificate_m14_r81_real.json`. Second independent exact verifier, written from the definitions without reading the first: `attacks/auto-S0332-referee-spanning-sets/verify_spanning_s0332.py`, log `attacks/auto-S0332-referee-spanning-sets/logs/verify_spanning_s0332.log` (3.7 s, 0.10 GiB): every vector is a real stabilizer state by the affine-support and degree-two phase test, each list has rank equal to its size, every layer indicator $\delta_{m,k}$ lies in the rational span with denominators at most 16, and each identity is re-checked in integer arithmetic on all $2^m$ coordinates; the block parameters and the explicit descriptors stored in each file expand to the same vectors.

## History

- 2026-10-02 card created from Note 2d of the Dicke series.
- 2026-12-02 referee (`attacks/auto-S0332-referee-spanning-sets/referees.md#01-referee-s0332`, fresh-context subagent): Correct. Every clause checked against the restored certificates (hashes equal to the 2026-10-01 record): both verifiers rerun, plus the referee's own modular rank, exact rational solve, Pauli-count stabilizer test for $m\le10$, and hand expansion of two $m=7$ vectors; the consequence on $c_{\mathrm{sym}}$ checked against the submultiplicativity argument behind S0300. Remarks: the Description's "no vector is redundant" does not follow from the rank alone, although the referee found no vector whose removal keeps $\mathrm{Sym}_m$ spanned; the pointer `writeup/series/02d_spanning_verified.tex` resolves only in a checkout that has `writeup/`. Status set to refereed (pull request 52).
