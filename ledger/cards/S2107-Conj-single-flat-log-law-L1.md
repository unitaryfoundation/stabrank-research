---
id: S2107
aliases: [S2107]
kind: conjecture
title: "Conj - single-flat log law (L1) - every stabilizer-spanned V on a single affine flat has a_max(V) <= 2 ceil(log2 dim V)"
status: stated
priority: parked
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100]
assumes: []
concludes: []
related: [S1908, S0131, S0420, S0424, S0425, S0544, S1100, S2101, S2108, S2109, S2160, S2161, S2162, S2164, S2221, S2261, S2262, S2322, S2323, S2460, S2462, S2465, S2466]
proofs: []
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md]
superseded_by: 
tags: [conjecture, single-flat, a-max, exchange, cells, round30]
lean:
statement_sha: f668665d1dcb489c
---

## Statement

For every affine flat $A\subseteq\mathbb F_2^n$ and every subspace $V=\mathrm{span}\{\tau_l\mathbf 1_A:l\le M\}\subseteq\mathbb Q(i)^{2^n}$ of dimension $M\ge1$ spanned by Clifford phases on $A$,
$$a_{\max}(V)\ \le\ 2\lceil\log_2M\rceil .$$

## Description

The local flat-cell half (L1) of the cell-closure conjecture [[S1908]] ([[S2101]], [[S2109]]), and the single-flat restriction of the refuted universal law [[S0426]] (which was refuted only by multi-flat two-strand sign chains [[S0663]]). Necessary for [[S1908]] because on a single flat $A$, $B^{\rm cell}=B$, $V^{\rm cell}=V$, $\mu=M$, and $r(V,V^{\rm cell})=a_{\max}(V)$. Unlike [[S0131]], it is stated for all single-flat spans, rigid or not, since flat cells $V_T$ inside $V^{\rm cell}$ need not be rigid.

Known cases (all proved): $M\le4$ for arbitrary $\mu_4$ phases and $M\le5$ for real phase ratios ([[S0425]]); $M=6$ for real phase ratios on flats of dimension $\le4$ ([[S1100]], [[S0544]]); full-image character families at any $M$ ([[S0424]], tight on the sieve tower $V_2^{\otimes m}$ where $M=2^m$ and $a_{\max}=2m$). First open cases: $M=5$ with $\mu_4$ phases, and $M=6$ (on $\dim A\ge5$) or $M=7$ with real phases.

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 1.4 and Section 3.1.

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 checked by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): well-posed single-flat log law (L1); proved for M=5 general mu_4 in S2161, M=6,7 real in S2162, and M=8 real in S2221. Stays stated for general M.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
