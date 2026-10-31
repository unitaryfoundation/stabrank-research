---
id: S0174
aliases: [S0174]
kind: theorem
title: a cheap decomposition's tower at scale T: a single class of lattice exponent > beta/kappa or kappa nested extra dependences with rank-attaining carries
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0047, S0164, S4214, S4212, S4213, S4234]
related: [S0056, S0057, S0106, S4430]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: []
superseded_by: S4430
tags: [exact, 2-adic, Dicke, reduction]
statement_sha: 16a33cd9306fa83e
---

## Statement

Let $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_ls_l$ be rank-attaining with $M\le n^{2+\epsilon}$, $T\le n^{3/5-\epsilon'}$, $\beta=\frac25(T+1-a_N)-3$, $K$ the multiplicity off $U_T$, and let $\kappa$ be the number of nonempty valuation classes of a minimal-depth solution of the off-$U$ system. Then the deep web off $U$ has $|W_{e^*-1}|\ge\beta/\log_2K$ pieces, and either some class $W_j$ has lattice exponent $a_{\max}(E_{W_j})>\beta/\kappa$, or $\kappa>\beta/\max(\text{free run})$ nested extra $\mathbb F_2$-dependences occur, each between a non-stabilizer carry and fresh high pieces, each carry rank-attaining in its class. If moreover $a_{\max}(E_W)\le C\log_2|W|$ for the classes of rank-attaining decompositions, then $\kappa\ge\beta/(C\log_2M)=\Omega(T/\log n)$.

## Description

What Cor 10.6 ([[S0053]]) and the pointwise closure ([[S0054]]) say about the shape of the tower of a cheap decomposition, once minimality is expressed through carries ([[S0165]]). An $\mathbb F_2$-dependence alone gives no layer-point count; the layer enters only through the closure cost, and the deep classes must cover $(1-o(1))N$ layer points off $U$ (Cor 10.2 restated).

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Cor 4.2 and the reading after it.

Referee (round 28 route 05, `attacks/round28-amax/05-referee-r25-04.md` Section 12): **Gap.** The clause "each between a non-stabilizer carry and fresh high pieces, each carry rank-attaining in its class" is asserted for the classes of a minimal-depth solution of the off-$U$ system, but rank-attainment ([[S0165]](2)) and the non-stabilizer property ([[S0169]]) are proved for the sub-sums of the actual decomposition; the two coincide only when the actual restricted coefficients $\varpi^{e_H}b_H$ are themselves a minimal-depth solution, which can fail when $\ker E\ne0$ (two high pieces agreeing off $U$ with equal deepest coefficients make the actual top class non-extra). Also the dichotomy is vacuous: its first alternative holds trivially at the last nonempty level ($a_{\max}(E_{W_{e^*-1}})\ge e^*>\beta\ge\beta/\kappa$); the informative inequality is $\kappa(1+\max\text{run})\ge e^*>\beta$. The first and last clauses are correct. Repaired full-cube form with lattice-maximal basis: [[S0480]].

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 referee verdict Gap (round 28 route 05): rank-attainment of carries is claimed for the minimal-depth off-$U$ solution but proved only for the actual decomposition; status left as declared; corrected form S0480.
- 2026-10-31 Missing: $\epsilon<5\epsilon'$ with $n$ large, and rank-attainment of off-$U$ minimal-depth carries; S0480 is the full-cube form; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 Takes $e^*_T$ above the threshold, S4234 clause 4; attacks/round36-referee/Y7-report.md.
- 2026-10-31 Undefined at $n=6$, $T=0$; no $\epsilon,\epsilon'$ relation sealed; dichotomy vacuous; rank-attainment on the wrong object; successor S4430, see attacks/round38-prove/P12-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q21.md` confirmed the rejection of the sealed text.
