---
id: S3793
aliases: [S3793]
kind: proposition
title: Single-flat log law at M=6 when one phase ratio cuts the atoms of the other five phases
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S0540, S0541, S4241]
assumes: []
concludes: []
related: [S2465, S2107, S3792]
proofs: [attacks/round35-repair/W2-A-note.md#sec-9]
referees: [attacks/round37-referee/referee-R05.md]
superseded_by:
tags: [round35, single-flat, m6, log-law, atoms]
lean:
statement_sha: 52cde5edb0a4e180
---

## Statement

Let $V$ be the span of $6$ independent Clifford phases $\tau_1,\dots,\tau_6$ on a single flat $A$. Suppose there are $j\ne l$ such that $\tau_l/\tau_j$ is not constant on some level set of $x\mapsto(\tau_m(x)/\tau_j(x))_{m\ne j,l}$. Then $a_{\max}(V)\le6$.

## Description

Together with S3792 this confines the open part of S2465 to the families with $\rho_{\max}\le4$ in which every ratio $\tau_l/\tau_j$ is a function of the other four ratios. Noted by R02 under S2465.

Proof: multiply by $\bar\tau_j$, which preserves $R^A$ and stabilizer states on $A$. The five phases other than $\tau_l$ span $V_5$ with $a_{\max}(V_5)\le4$ (S2161). The sixth is not constant on an atom of $V_5$, so its congruence depth is at most 2 (S0541), and S0540 adds it.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 9.
- `attacks/round35-repair/referee-R02.md`, S2465, last note.

## History

- 2026-10-30 created in round 35 by agent W2-A, partial successor of S2465.
- 2026-10-31 Uses $a_{\max}(V_5)\le4$, the first display, kept in S4241; attacks/round36-referee/Y8-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R05.md`): Correct. $\bar\tau_j$ normalisation makes the level set an atom of $V_5$; S4241 gives $a_{\max}(V_5)\le4$, S0541 gives $k_0\le2$, S0540 adds it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
