---
id: S0302
aliases: [S0302]
kind: theorem
title: exact transfer, sharp constant: chi(D^n_k) <= chi(T^(4(n - h(n)))) <= chi(T^(4n-4)) for all 0 <= k <= n
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0300]
related: [S0043, S0220, S0221, S0042, S0023]
proofs: [writeup/series/01_transfer.tex, attacks/dicke-program/proofs/exact_dicke_transfer.tex, attacks/dicke-program/proofs/reduction_review.md]
referees: [lean/Dicke/TransferCount.lean, lean/status.json]
superseded_by:
tags: [Dicke, transfer, T-state, exact, machine-checked]
lean: proved: Dicke.TransferCount.dicke_transfer, Dicke.TransferGeneral.dicke_transfer_linear
statement_sha: 6a43aac238e50931
---

## Statement

For every $n\ge1$ and every $0\le k\le n$: $\chi(D^n_k)\le\chi\big(T^{\otimes4(n-h(n))}\big)\le\chi\big(T^{\otimes(4n-4)}\big)$, where $h(n)$ is the number of ones in the binary expansion of $n$.

## Description

The same statement as [[S0220]] with the constant $28n$ replaced by $4(n-h(n))$, hence it sharpens [[S0043]] and [[S0220]] (which it does not use). Proof: a carry-save adder tree computes the Hamming weight of the data register with $n-h(n)$ Toffolis; each Toffoli is realized by a four-$T$ postselected gadget (a CNOT onto a fresh $|T\rangle$ followed by a Pauli projector gives one exact $T$ gate per copy), and the weight register is projected onto the binary expansion of $k$ and the garbage erased by $(\mathbb 1+X)$ projections. The whole map is a postselected map applied to $|+\rangle^{\otimes n}\otimes|T\rangle^{\otimes4(n-h(n))}$, so the rank bound follows from projection monotonicity (Note 0, Lemma 1). Machine-checked for every $n$ in Lean: `Dicke.TransferCount.dicke_transfer` proves `stabRankP 2 (dickeVec n k) <= stabRankP 2 (magicT (4 * (n - hBits n)))` for all $n$ and $k\le n$, built on the verified carry-save circuit `Dicke.CarrySave.weightCircuitN_spec` and the gadget lemmas `Dicke.Toffoli`, `Dicke.Injection`, `Dicke.Erasure`, `Dicke.PostSel`; `Dicke.Bridge` identifies the library's $H$-type state with $|T\rangle$ in every tensor power. Consequences: [[S0303]] (polynomial exponents transfer with no log loss) and [[S0304]] ($c_T\le c_{\mathrm{sym}}\le4c_T$). Not claimed optimal: a three-$T$ postselected Toffoli would lower $4$ to $3$ (Note 1d).


Machine-checked: the `referees` pointer is a Lean 4 module of the private library (Lean 4.29.1, Mathlib v4.29.1); every final theorem passes `#print axioms` in `Dicke/Audit.lean` with only propext, Classical.choice, and Quot.sound (`lean/status.json`). The referee is the kernel, not a person.

## Evidence

Prose: `writeup/series/01_transfer.tex` (Theorem 1, Lemmas 3 to 7). Source notes: `attacks/dicke-program/proofs/exact_dicke_transfer.tex`, `attacks/dicke-program/proofs/reduction_review.md` (the tightened constant), check script `attacks/dicke-program/proofs/check_exact_dicke_transfer.py`. Lean: `lean/Dicke/TransferCount.lean` (`dicke_transfer`), `lean/Dicke/TransferGeneral.lean`, `lean/Dicke/CarrySave.lean`, `lean/Dicke/Circuit.lean`, `lean/Dicke/Toffoli.lean`, `lean/Dicke/Bridge.lean`; module table in `lean/status.json`. The manuscript `writeup/dicke-proxy/` still states the weaker constant $56n$ in Section 5.3.

Lean modules now at `lean/Dicke/` (`TransferCount.lean`: `dicke_transfer`, the bound `4(n - h(n))`; `TransferGeneral.lean`: `dicke_transfer_linear`, the bound `4(n - 1)` for `n >= 1`, through `stabRankP_powVecP_mono`); table `lean/status.json`.

## History

- 2026-10-02 card created from Note 1 of the Dicke series; status `refereed` on the strength of the Lean kernel check (see Description).
- 2026-10-03 [[S0043]] and [[S0220]] deprecated in favour of this card; their dependents [[S0111]], [[S0155]], [[S0221]] now use it.
- 2026-10-05 `lean:` field added (proved); Lean pointers moved from `attacks/dicke-program/pipelines/lean/` to `lean/`, the modules' tracked home since 2026-10-05.
