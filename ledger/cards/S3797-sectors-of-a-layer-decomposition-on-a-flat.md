---
id: S3797
aliases: [S3797]
kind: definition
title: Sectors of a layer decomposition on an affine flat
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2880]
assumes: []
concludes: []
related: [S2883, S3798, S3880, S3881]
proofs: []
referees: []
superseded_by:
tags: [round35, definition, full-support-sector]
lean:
statement_sha: 77ec7854cc3bf94e
---

## Statement

In the setting of S2880, with $a_N=\lceil\log_2\binom nk\rceil$ and $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$, for an affine flat $F$ with $\dim F>T_*$ define:
$F_{\mathrm{full}}^{\mathrm{deep}}(F)=\{l\in H_{\mathrm{deep}}:F\subseteq A_l\}$; $F_{\mathrm{prop}}^{\mathrm{deep}}(F)=\{l\in H_{\mathrm{deep}}\setminus F_{\mathrm{full}}^{\mathrm{deep}}(F):\dim(A_l\cap F)>T_*\}$; $L(F)=\{l\in[M]:A_l\cap F\ne\emptyset,\ \dim(A_l\cap F)\le T_*\}$; $U_{\le T_*}(F)=\bigcup_{l\in L(F)}(A_l\cap F)$; $g_{\mathrm{full},F}^{\mathrm{deep}}(x)=\sum_{l\in F_{\mathrm{full}}^{\mathrm{deep}}(F)}c_l\tau_l(x)$ for $x\in F$; $B_{\mathrm{full}}^{\mathrm{bad}}(F)=\{x\in F:g_{\mathrm{full},F}^{\mathrm{deep}}(x)\notin\varpi^{-e_{\mathrm{sh}}}R\}$. $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ is the discrepancy locus of S2880(3) for the web $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ on $F$, with exceptional set $U_{\le T_*}(F)$.

## Description

The notation of S2883, on its own card, so that cards citing S2883 only for notation (S3880-S3887 of W2-F, and others) do not depend on S2883(2). Taken word for word from S2883 and from W2-F's note, section 0. Nothing is claimed.

## Evidence

- `ledger/cards/S2883-subflat-2adic-full-support-absorption-and-proper-slicing.md`, Statement.
- `attacks/round35-repair/W2-F-note.md`, section 0.

## History

- 2026-10-30 created in round 35 by agent W2-A.
