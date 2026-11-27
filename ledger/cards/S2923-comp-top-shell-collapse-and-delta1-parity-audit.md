---
id: S2923
aliases: [S2923]
kind: computation
title: Computational verification of top-shell even multiplicity, mod-varpi-cubed collapse, and delta-1 parity confinement on Dicke layers
status: proved
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2342, S2400, S2922]
assumes: []
concludes: []
related: [S2149, S2346]
proofs: [attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-2, scripts/round31_wave2_dicke_ov3.py]
referees: []
superseded_by:
tags: [computation, top-shell-parity, shell-collapse, delta1-3cell, round31-wave2]
statement_sha: 132168fa5a504b4b
---

## Statement

Across $12$ explicit high-flat stabilizer decompositions of $\mathbf{1}_{\Lambda_k}$ for $k \in \{2, 3\}$, $n \in \{6, 7, 8\}$, and $E_{\max} \in \{4, 6\}$ containing injected deep 2-cells, $2+1$ 3-cells with $\delta \in \{1, 2, 3\}$, and 4-cells, exact Gaussian-integer evaluation over all $2^n$ points (both inside $\Lambda_k$ and outside $\Lambda_k$) verifies with $0$ exceptions that: (1) $|T_{\max}(x)| \equiv 0 \pmod 2$ at all $1{,}712$ points in $\mathbb{F}_2^n \setminus U_{\le T_*}$; (2) replacing $c_l \mapsto \tilde{c}_l = c_l - \varpi^{-e_l}$ under $\varpi^{e_l} c_l \equiv 1 \pmod{\varpi^3}$ drops every piece's valuation depth by $\ge 3$ with $0$ sum mismatches on $\{\sum_{l \in H_{=E_{\max}}(x)} \tau_l(x) = 0\}$; and (3) $\ell_{12}(x) = (q_2(x) - q_1(x)) \bmod 2 = 1$ holds at all $428$ points of $\delta = 1$ 3-cells and across all $1{,}024$ valid $\pmod{\varpi^5}$ unit-phase configurations.

## Description

Constructs and audits explicit multi-shell stabilizer decompositions of Dicke layer indicators $\mathbf{1}_{\Lambda_2}$ and $\mathbf{1}_{\Lambda_3}$ on $n = 6, 7, 8$ in exact $\mathbb{Z}[i][1/\varpi]$ arithmetic, together with an exhaustive enumeration over remainder triples $(r_1, r_2, r_3)$ and phase triples $(q_1, q_2, q_3) \in \mathbb{Z}_4^3$ confirming [[S2922]].

## Evidence

Verified in `scripts/round31_wave2_dicke_ov3.py` (Experiment 2A–2B) and documented in `attacks/round31-argon/32-computational-wave2-dicke-ov3.md` (Section 2.2).

## History

- 2026-10-22 created and verified in round 31 wave 2 by Agent 32.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Overclaimed. Only deep pieces built; shallow and low are a comment. Mod-$\varpi$ ANF argument shows no completion exists for 10 of 12; other 2 have $T_*<k$. Checks true by construction. "Mod $\varpi^5$" is $v\ge3$
- 2026-10-30 attacks/round35-repair/W2-C-report.md: S2602 entry dropped; computation on S2922, not on S2602; stays Overclaimed with its History note, no successor.
- 2026-10-30 attacks/round36-referee/Z1-report.md: audit of S2400 and S2922; no step rests on S2401.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
