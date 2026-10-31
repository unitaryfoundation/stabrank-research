---
id: S0307
aliases: [S0307]
kind: theorem
title: all-states transfer: c_T/3 <= c_psi <= 4(2^d - 1) c_T for every non-stabilizer psi on d qubits
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300, S0302, S0305, S0306]
related: [S0308]
proofs: [writeup/series/01c_all_states_transfer.tex, attacks/dicke-program/proofs/all_states_transfer.tex, attacks/dicke-program/proofs/all_states_transfer_checks.py]
referees: [attacks/round36-referee/referee-N121.md]
superseded_by:
tags: [T-state, transfer, converse, exponent]
lean: partial: Dicke.UpperD.Transfer.upper_d, Dicke.UpperD.Transfer.stabRankP_deltaMu_le, Dicke.UpperD.Letters.eq_of_par_sums (the first inequality, the upper bound chi(psi^m) <= binom(m+q-1, q-1) chi(T^(4(q-1)(m-h(m)))) for every vector psi on d qubits and every m >= 1, with the counting circuit and lem:parity; the second inequality, the lower bound, and the exponent statement are not formalized)
statement_sha: d9bb68c5127052a8
---

## Statement

Let $\psi$ be a non-stabilizer vector on $d$ qubits and $q=2^d$. For every $m\ge1$: $\chi(\psi^{\otimes m})\le\binom{m+q-1}{q-1}\chi\big(T^{\otimes4(q-1)(m-h(m))}\big)\le(m+1)^{q-1}\chi\big(T^{\otimes4(q-1)m}\big)$ and $\chi(\psi^{\otimes m})\ge\frac12\chi(T^{\otimes\lfloor m/3\rfloor})$; hence $c_T/3\le c_\psi\le4(2^d-1)c_T$.

## Description

Note 1c, Theorems 2 and 4. Upper half: the generalized Dicke indicators $\delta_\mu$ (letter counts $\mu$ over the alphabet $\mathbb F_2^d$) form an orthogonal basis of $\mathrm{Sym}_m(\mathbb C^q)$ of size $\binom{m+q-1}{q-1}$, $\psi^{\otimes m}$ expands over them, and each $\delta_\mu$ is obtained by counting the $q-1$ nonzero letters with parity columns, $4(q-1)(m-h(m))$ magic states in all (the $d=1$ case is [[S0302]]). Lower half: every non-stabilizer $d$-qubit vector has a non-stabilizer single-qubit postselected image (Lemma 3, through the Pauli test and the stabilizer 3-design third moments), and [[S0305]] applies to that image. The upper constant $4(2^d-1)$ is the cost of counting letters and is not claimed optimal; the lower constant $1/3$ does not depend on $d$. Every identity checked numerically; $d=1$ recovers Notes 1 and 1b exactly.

## Evidence

`writeup/series/01c_all_states_transfer.tex` (Theorems 2 and 4, Lemmas 3 and 6 to 9); source `attacks/dicke-program/proofs/all_states_transfer.tex`; checks `attacks/dicke-program/proofs/all_states_transfer_checks.py`.

## History

- 2026-10-02 card created from Note 1c of the Dicke series.
- 2026-10-05 `lean:` field added (partial): the upper bound `thm:upper-d` is machine-checked for every `d` in `lean/Dicke/UpperD/` (`upper_d`), axioms audited in `lean/Dicke/UpperD/Audit.lean`.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N121.md`): Correct. Upper half: letter counts, parity columns, $(q-1)(m-h(m))$ Toffolis all check. Lower half: Pauli test and third-moment identity recomputed; the reduction to one qubit then feeds [[S0306]]. |
