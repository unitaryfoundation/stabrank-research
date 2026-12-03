---
id: S43942
aliases: [S43942]
kind: theorem
title: STAB holds with K = 152 - uniform Pauli-distribution stability of T powers, 1 - max_Q |<f|Q T^n>|^2 <= 152 TV(Xi_f, Xi_(T^n)) for every n
status: refereed
date: 2026-12-03
round: attacks/auto-S42235-two-step-agreement
uses: [S42234, S42237, S43941]
assumes: []
concludes: []
related: [S42236, S41800]
proofs: [attacks/auto-S42235-two-step-agreement/README.md#02-lin-d, attacks/auto-S41800-pauli-distribution-stability/README.md#02-linearity-test]
referees: [attacks/auto-S42235-two-step-agreement/referees.md#03-referee-s43942]
superseded_by:
tags: [pauli-spectrum, approximate-rank, T-state, fidelity]
lean:
statement_sha: d4839c4cf7156e17
---

## Statement

With $\Xi_f$ as in [[S42234]]: for every $n$ and every unit vector $f$ on $n$ qubits, some Pauli string $Q$ satisfies
$$1-|\langle f|QT^{\otimes n}\rangle|^2\ \le\ 152\cdot\tfrac12\sum_P|\Xi_f(P)-\Xi_{T^{\otimes n}}(P)|.$$

## Description

This is Conjecture STAB ([[S42236]]) with $K=152$. The refereed reduction [[S42237]] says that LIN$_D$ with constant $K$ gives STAB with constant $2+6K$. [[S43941]] proves LIN$_D$ with $K=25$, which gives $2+150=152$.

[[S42234]] proves the inequality with $2n$ in place of $152$, so this improves it once $n>76$.

Consequence, as recorded on [[S42236]]: a state whose Pauli distribution is within total variation $t$ of that of $T^{\otimes n}$ has stabilizer rank at least $\chi_{\sqrt{152t}}(T^{\otimes n})$, uniformly in $n$.

## Evidence

Corollary C of `attacks/auto-S42235-two-step-agreement/README.md#02-lin-d`, together with the reduction in `attacks/auto-S41800-pauli-distribution-stability/README.md#02-linearity-test`.

## History

- 2026-12-03 proved by agent D (claim PR #126, ids S43940-S43979).
- 2026-12-03 refereed Correct by a fresh-context referee (`attacks/auto-S42235-two-step-agreement/referees.md#03-referee-s43942`).
