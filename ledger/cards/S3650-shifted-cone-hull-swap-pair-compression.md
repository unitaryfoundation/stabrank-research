---
id: S3650
aliases: [S3650]
kind: proposition
title: Shifted-cone hull compression, even vectors of the free cone and of the 1-shift set lie in the hull direction
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2560]
assumes: []
concludes: []
related: [S3301, S3044, S3140, S2721, S2820]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round36-referee/referee-N104.md]
superseded_by:
tags: [free-cone, shifted-cone, layer-hull, dicke-layer]
lean:
statement_sha: 23af6c7f8e1f4286
---

## Statement

Let $k\ge3$ be odd and let $W\subseteq\mathbb F_2^n$ be an affine flat with $0\notin W$, $s_0(W)\ge k$ and $S_1(W)=\{i:e_i\in W\}\ne\emptyset$. Let $W^{(k)}=\mathrm{aff}(W\cap\Lambda_k)$. Then $\mathrm{Even}(C_0(W))+\mathrm{Even}(S_1(W))\subseteq\mathrm{dir}(W^{(k)})$, and $e_u\in W^{(k)}$ for every $u\in S_1(W)$.

## Description

The sound clause S3301(1), the origin-avoiding counterpart of S3044(1). It is stated without the swap-class gloss of the sealed S3301, which leans on S3140, whose clause (3) referee R17 found Wrong in part; and without S3044, whose clause (3) referee R13 found Wrong. The vanishing $s_0(W^{(k)})=0$ is S2820(2) and is not repeated.

The last clause corrects the route. Theorem 3.1(1) of route 03 says no weight-1 vector lies in $W^{(k)}$; its own proof finds the opposite, since $k-1$ is even and $e_u=(e_u+e_{J'})+e_{J'}$ with $e_{J'}\in\mathrm{Even}(C_0(W))$.

S3301(2) has no successor: it needs $d_{\min}\ge4$ (review), its symbols $r_1,m_2$ are not defined by S3142, and nothing proved uses it.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 5, Proposition 5.4. Sanity check at $k=3$ in `scripts/r31_48_wave4_synthesis_check.py`, Test 2, labelled with the stale id S3261; not re-run here.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Split from S3301(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N104.md`): Correct. $S_1\cap C_0=\emptyset$ makes the four test vectors weight exactly $k$; $s_0\ge k$ supplies $J,J'$; $k$ odd puts $e_{J'}$ in $\mathrm{Even}(C_0)$. Every clause checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
