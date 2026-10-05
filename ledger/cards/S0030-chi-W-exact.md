---
id: S0030
aliases: [S0030]
kind: theorem
title: chi(W_n) = ceil(n/2)
status: refereed
date: 2026-09-08
round: attacks/round3-W
uses: [S0001, S0004, S0031]
proofs: [attacks/round3-W/01-restriction-linear.md, writeup/wstate/main.tex]
referees: [attacks/round3-W/REPORT.md, lean/Dicke/W/Pairing.lean]
tags: [W-state, exact-values, lower-bound]
lean: proved: Dicke.W.Pairing.w_theorem
statement_sha: 2f79b8a6474af6eb
---

## Statement

$\chi(W_n)=\lceil n/2\rceil$ for every $n\ge1$.

## Description

Lower bound from the projection–separation lemma [[S0031]] and Lemma B ($\Pi_{\pm Q}$ applied to $g_n=\mathbf 1_{E_n\cup\{0\}}$ followed by one coordinate restriction leaves $g_{n-2}$), giving $\chi(g_n)\ge\min(n+1,\chi(g_{n-2})+1)$; upper bound by blocking into blocks of four with a first block of three. Linearity-blind arguments cap at $2\lceil\log_2n\rceil$ here, so the lemma's single use of linearity is essential. Verified by coordinator, W2, W3 and exhaustively for $n\le7$.

## Evidence

`attacks/round3-W/REPORT.md`; paper `writeup/wstate/main.tex` (Thm 1).

Lean (2026-10-05): `Dicke.W.Pairing.w_theorem` proves `stabRankP 2 (wVec n) = (n + 1) / 2` for every `n`, as `le_antisymm` of the pairing upper bound `w_upper` (`lean/Dicke/W/Pairing.lean`) and the lower bound `w_lower` (`lean/Dicke/W/Lower.lean`, from `w_weighted_lower`); axioms audited in `lean/Dicke/W/Audit.lean` (propext, Classical.choice, Quot.sound only). The cell witnesses `dicke_n_1_stabRankP_le_*` for `n <= 8` (`lean/Dicke/DickeW*Rank*.lean`) are instances of the upper bound.

## History

- 2026-10-02 card created (seed).
- 2026-10-05 `lean:` field added (proved) and `lean/Dicke/W/Pairing.lean` added to `referees` (the kernel as a second referee).
