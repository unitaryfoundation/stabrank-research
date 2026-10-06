---
id: S0305
aliases: [S0305]
kind: theorem
title: converse transfer: chi(T^(2k+1)) <= 2 chi(psi^(6k)) for every non-stabilizer single-qubit psi
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300]
related: [S0302, S0306]
proofs: [writeup/series/01b_converse_transfer.tex, attacks/dicke-program/proofs/converse_transfer.tex, attacks/dicke-program/proofs/converse_transfer_checks.py]
referees: [lean/Dicke/Converse.lean, lean/status.json]
superseded_by:
tags: [T-state, transfer, converse, machine-checked]
lean: partial: Dicke.Converse.converse_transfer, Dicke.Catalysis.stabRankP_magicT_three_le_tensor, Dicke.Catalysis.stabRankP_magicT_three_le, Dicke.Concentration.stabRankP_cczVec_le (converse_transfer is the outer inequality chi(T^(2k+1)) <= 2 chi(psi^(6k)) for every k; the two intermediate inequalities through CCZ^k are formalized only at k = 1, by the other three theorems)
statement_sha: 70212b03ae9d151a
---

## Statement

Let $\psi=a|0\rangle+b|1\rangle$ with $f(a,b)=ab(a^4-b^4)\ne0$ (equivalently $\psi$ is not a stabilizer state). For every $k\ge0$: $\chi(T^{\otimes(2k+1)})\le\chi(\mathrm{CCZ}^{\otimes k}\otimes T)\le2\chi(\mathrm{CCZ}^{\otimes k})\le2\chi(\psi^{\otimes6k})$, where $\mathrm{CCZ}=\sum_{x\in\mathbb F_2^3}(-1)^{x_1x_2x_3}|x\rangle$.

## Description

Note 1b, Theorem 2, the chain of inequalities. Postselected maps throughout (Lemmas 4 to 7): six copies of $\psi$ are concentrated into one CCZ state by a Clifford-plus-projection block whose scalar is $f(a,b)$; each CCZ state yields two magic states by one catalytic round that consumes the CCZ and returns the catalyst $T$; the factor $2$ is $\chi(T)$, the rank of the one catalyst never consumed. Machine-checked in Lean: `Dicke.Converse.converse_transfer` proves `stabRankP 2 (magicT (2*k+1)) <= 2 * stabRankP 2 (psiVec α β (6*k))` for every $k$ and every $\alpha,\beta$ with `fpoly α β ≠ 0`, through `Dicke.Concentration.xi_core` (a 64-case check with symbolic $\alpha,\beta$) and `Dicke.Catalysis.round_core` (16 cases). The consequences $\chi(T^{\otimes m})\le2\chi(\psi^{\otimes3m})$ and $c_T\le3c_\psi$ are [[S0306]]. Every identity was also checked in exact arithmetic over $\mathbb Q(\omega)$.


Machine-checked: the `referees` pointer is a Lean 4 module of the private library (Lean 4.29.1, Mathlib v4.29.1); every final theorem passes `#print axioms` in `Dicke/Audit.lean` with only propext, Classical.choice, and Quot.sound (`lean/status.json`). The referee is the kernel, not a person.

## Evidence

Prose: `writeup/series/01b_converse_transfer.tex` (Theorem 2, Lemmas 4 to 7); source `attacks/dicke-program/proofs/converse_transfer.tex`; exact checks `attacks/dicke-program/proofs/converse_transfer_checks.py`. Lean: `lean/Dicke/Converse.lean` (`converse_transfer`), `lean/Dicke/Concentration.lean`, `lean/Dicke/Catalysis.lean`, `lean/Dicke/Spectator.lean`; module table in `lean/status.json`.

Lean modules now at `lean/Dicke/` (`Converse.lean`, `Catalysis.lean`, `Concentration.lean`); table `lean/status.json`.

## History

- 2026-10-02 card created from Note 1b of the Dicke series; status `refereed` on the strength of the Lean kernel check (see Description).
- 2026-10-05 `lean:` field added (partial); Lean pointers moved from `attacks/dicke-program/pipelines/lean/` to `lean/`, the modules' tracked home since 2026-10-05.
