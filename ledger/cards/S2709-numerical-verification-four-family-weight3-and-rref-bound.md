---
id: S2709
aliases: [S2709]
kind: computation
status: refereed
priority: archived
title: "Exact numerical verification of four-family weight-3 decomposition, RREF reduced-flat bound, and 3-way meet law"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S2560, S2562, S2700, S2701, S2702, S2703, S2704]
related: [S0351, S2569]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md, scripts/r31_21_verify.py]
tags: [Dicke, computation, verification, third-layer, affine-flats, rref-bound]
referees: [attacks/round35-repair/referee-R05.md]
statement_sha: 531bc8e7ce64390c
---

## Statement

Exact numerical verification across 1,548 random affine flats ($0 \in A$ and $0 \notin A$) and 568 non-empty 3-way intersections $A_{123} = A_1 \cap A_2 \cap A_3$ in $\mathbb{F}_2^n$ for $7 \le n \le 10$ (`scripts/r31_21_verify.py`, capped at 4 GiB via `scripts/run_capped.py`, peak RSS 0.00 GiB) confirms with zero failures:

1. Exact equality in the four-family Cartesian decomposition of $A \cap \Lambda_3$ (`S2700`) and the lower-shell witness formulas (`S2701`) for $|A \cap \Lambda_1|$, $|A \cap \Lambda_2|$, and $|(A \cap \Lambda_3)_{\mathrm{free}}|$ in both the origin-containing ($0 \in A$) and origin-avoiding ($0 \notin A$) regimes;
2. The universal RREF information-set bound $|A_{\mathrm{red}} \cap \Lambda_m| \le D_{m-1}(d_{\mathrm{red}}) - \mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m-1}$ (`S2702`) for $1 \le m \le 5$, and its convolved layer bound at $k \in \{3, 5\}$, which achieved tight maximum ratio $1.0000$ and was strictly sharper than [[S2562]] on $3,096 / 3,096$ ($100\%$) of tested $(\text{flat}, k)$ pairs;
3. The distance-$\ge 3$ quotient code weight-3 bound $|\bar{A} \cap \Lambda_3| \le D_2(d_{\mathrm{code}}(A)) - \mathbf{1}_{0 \in A}$ (`S2703`);
4. The exact 3-way free-cone and swap-pair graph meet laws $C_0(A_{123}) = \bigcap_{r=1}^3 C_0(A_r)$ and $E_{\mathrm{swap}}(A_{123}) = \bigcap_{r=1}^3 E_{\mathrm{swap}}(A_r)$ (`S2704`).

## Description

See §6 of `attacks/round31-argon/21-column-class-meet-3way-k3.md` and `scripts/r31_21_verify.py`.

## Evidence

- Script: `scripts/r31_21_verify.py`
- Route report: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§6).

## History

- 2026-10-22: Created and verified by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Correct. Script asserts items 1-4 as claimed; code read and sound. The S2562 comparator is only its coarse last line. Counts 1548, 568 and ratio 1.0000 come from route output, not re-run. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
