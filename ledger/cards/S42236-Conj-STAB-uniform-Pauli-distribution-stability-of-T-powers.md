---
id: S42236
aliases: [S42236]
kind: conjecture
title: Conj STAB - uniform Pauli-distribution stability of T powers, 1 - max_Q |<f|Q T^n>|^2 <= K TV(Xi_f, Xi_(T^n)) with K independent of n
status: deprecated
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-pauli-distribution-stability
uses: [S42234]
assumes: []
concludes: []
related: [S41800, S42235]
proofs: []
referees: []
superseded_by: S43942
tags: [pauli-spectrum, approximate-rank, T-state, fidelity, conjecture]
lean:
statement_sha: 85859f24d3c1bd81
---

## Statement

With $\Xi_f$ as in [[S42234]]: there is a constant $K$ such that, for every $n$ and every unit vector $f$ on $n$ qubits, some Pauli string $Q$ satisfies
$$1-|\langle f|QT^{\otimes n}\rangle|^2\ \le\ K\cdot\tfrac12\sum_P|\Xi_f(P)-\Xi_{T^{\otimes n}}(P)|.$$

## Description

[[S42234]] proves the inequality with $K=2n$. The conjecture removes the factor $n$.

If it holds, a state whose Pauli distribution is within a constant total variation $t$ of that of $T^{\otimes n}$ has rank at least $\chi_{\sqrt{Kt}}(T^{\otimes n})$. Pauli-distribution arguments, such as stabilizer Rényi entropies and Bell sampling, would then lose nothing even at constant total variation. The question S42232 of PR 102 (not merged) would then be equivalent to [[S41800]] at constant $t$.

[[S42235]] (LIN$_D$) implies it with $K=2+6K_{\rm LIN}$ (S42237).

Evidence: hill climbing finds $\sup(1-F_{\max})/\mathrm{TV}$ equal to $1.00,1.24,1.43,1.31$ for $n=1,\dots,4$ (`attacks/auto-S41800-pauli-distribution-stability/stability_ratio.py`). The maximisers sit at total variation $0.4$ to $0.5$.

## History

- 2026-12-02 stated by agent E (run 22, PR 105).
- 2026-12-03 proved with $K=152$, carded as the theorem [[S43942]] (agent D, claim PR #126): [[S43941]] proves LIN$_D$ with $K=25$, and the reduction [[S42237]] turns that into $K=2+6\cdot25$. Both theorems are refereed Correct. As for [[S42235]], this card is closed as `deprecated` with `superseded_by: S43942`. It is answered, not withdrawn.
