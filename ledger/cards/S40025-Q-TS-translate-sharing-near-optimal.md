---
id: S40025
aliases: [S40025]
kind: question
title: Q TS_o(1) - does delta_0 on m bits have a near-optimal phase decomposition on which sum_i X_i acts cheaply (would refute GAIN_eta for every eta)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S40024]
assumes: []
concludes: []
related: [S39600, S39601, S40023, S40022, S4532]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, gain, translates, open, round61]
lean:
statement_sha: 6a219a94f09fe4d7
---

## Statement

With $Q(m)=\mathrm{fs}(|0^m\rangle)$ and $\mathrm{TS}$ as in S40024(1): is it true that for every $\epsilon>0$ and all large $m$ there is a decomposition $D:\ \delta_0=\sum_jc_j\varphi_j$ of the point indicator on $\mathbb F_2^m$ into $\mathbb Z_4$-quadratic phases with $|D|\le m^\epsilon Q(m)$ and $\sum_j\mathrm{fs}\big((\sum_{i=1}^mX_i)\varphi_j\big)\le m^\epsilon Q(m)$?

## Description

A yes gives $\mathrm{fs}(W_m)\le m^{o(1)}Q(m-1)$ ([[S40024]](1)). That refutes GAIN$_\eta$ for every $\eta>0$, but not the weak form $G\to\infty$.

Necessary conditions, proved in [[S40024]]:
- all but $2m^{\epsilon-1}Q(m)$ terms have a singular polar matrix, i.e. are eigenvectors of some $X_r$, $r\ne0$;
- the column states $C_j$ have small stabilizer rank on coordinate subspaces;
- the tower fails, with loss $\ge m/4$.
Product decompositions $D^{\otimes t}$ are expected to fail too (SKETCH in the report): a product term's translate sum is a sum over blocks, a W-state over the blocks.

Restatement check.
- Not a restatement of ¬GAIN. It is one construction (one point decomposition, all $m$ translates). ¬GAIN could hold through decompositions of $W_m$ unrelated to any decomposition of $\delta_0$, and no converse is known.
- Not implied or refuted by any card read. $\mathrm{TS}(D)\ge\mathrm{fs}(W_m)\ge Q(m-1)$ is consistent with it.
- The best known decomposition, [[S4532]] and its tensor powers, is unchecked. Two of its seven phases are degenerate: $\omega_1=1$ has $S=6$, and $q_6$ has a polar matrix of rank 2. Computing the seven translate sums is a finite hand calculation.
- Not a growth or stall statement (S38721, S39063 do not apply).
- The complementary barrier TSB$_c$ ("$\mathrm{TS}(D)\ge m^c|D|$ for all $D$") would close the class. It is proved only for the tower, and it would not imply GAIN.

## Evidence

`attacks/round61-gain/04-constructions.md` §1.5(e) and §2.

## History

- 2026-11-23 created in round 61 by line 04.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
