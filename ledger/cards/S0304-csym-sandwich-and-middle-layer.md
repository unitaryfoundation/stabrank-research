---
id: S0304
aliases: [S0304]
kind: theorem
title: c_T <= c_sym <= 4 c_T; chi(T^m) <= S(m) <= (m+1) chi(D^(2m)_m); middle layer exponential iff T^m is
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0300, S0302, S0335]
related: [S0221, S0220, S0331]
proofs: [writeup/series/01_transfer.tex, writeup/series/02_spanning_middle_layer.tex]
referees: [attacks/round36-referee/referee-N121.md]
superseded_by:
tags: [Dicke, transfer, T-state, spanning, exponent]
statement_sha: 12d388a8dada7e4d
lean: partial: Dicke.Span.Middle.middle_layer, Dicke.Span.Middle.stabRankP_dickeVec_le_middle (chi(T^m) <= S(m) <= (m+1) chi(D^(2m)_m) and chi(D^m_k) <= chi(D^(2m)_m) for every m and k; the exponent consequences and the upper half c_sym <= 4 c_T are not formalized)
---

## Statement

For every $m\ge1$: $\chi(T^{\otimes m})\le S(m)\le(m+1)\,\chi(D^{2m}_m)$, and $\chi(D^m_k)\le\chi(D^{2m}_m)$ for $0\le k\le m$. Consequently $c_T\le c_{\mathrm{sym}}\le4c_T$, $\chi(D^{2m}_m)=2^{\Omega(m)}$ if and only if $\chi(T^{\otimes m})=2^{\Omega(m)}$, and every single-qubit product state satisfies $\chi(\phi^{\otimes m})\le(m+1)\chi(T^{\otimes4m})$. Moreover $c_{\mathrm{sym}}\le\liminf_m m^{-1}\log_2\chi(D^{2m}_m)\le\limsup_m m^{-1}\log_2\chi(D^{2m}_m)\le2c_{\mathrm{sym}}$.

## Description

Note 2, Corollaries 5 and 8 and Theorem 7, with Note 1, Corollary 2, items 2 and 3. Lower half: $T^{\otimes m}\in\mathrm{Sym}_m$ so $\chi(T^{\otimes m})\le S(m)$ ([[S0335]]); the $(m+1)$ layers of $\mathrm{Sym}_{2m}$ restrict to the middle layer by slicing, giving $S(m)\le(m+1)\chi(D^{2m}_m)$. Upper half: [[S0302]] with $n=2m$ gives $\chi(D^{2m}_m)\le\chi(T^{\otimes8m})$, and $\chi(D^m_k)\le\chi(T^{\otimes4m})$ for every $k$, so $S(m)\le(m+1)\chi(T^{\otimes4m})$ by summing the layers. Sharpens the constant $28$ of Farrokh's [[S0221]] to $4$. The record $c_T\le0.3963$ is matched by [[S0331]] ($c_{\mathrm{sym}}\le\log_2(3)/4$); any middle-layer exponent $e<0.3963$ would improve the magic-state record.

## Evidence

`writeup/series/02_spanning_middle_layer.tex` (Corollary 5, Theorem 7, Corollary 8), `writeup/series/01_transfer.tex` (Corollary 2).

## History

- 2026-10-02 card created from Notes 1 and 2 of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N121.md`): Correct. Every clause rederived: restriction gives $\chi(D^m_k)\le\chi(D^{2m}_m)$, the layer sum bounds $S(m)$, [[S0302]] gives $4c_T$ and the equivalence, and $D^{2m}_m\in\mathrm{Sym}_{2m}$ gives $2c_{\mathrm{sym}}$. |
