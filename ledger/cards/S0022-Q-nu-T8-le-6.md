---
id: S0022
aliases: [S0022]
kind: question
title: is nu(T^8) <= 6 (would give exponent 0.369)
status: stated
priority: parked
date: 2026-09-18
round: attacks/round13-pairs
uses: [S0003, S0014]
related: [S0019, S0020, S0006]
tags: [T-state, pairs, open]
statement_sha: bdec087500f1b75b
---

## Statement

Is $\nu(T^{\otimes8})\le6$? Equivalently, is $T^{\otimes8}$ a sum of six units? A positive answer gives $\chi(T^{\otimes(n+7)})\le6\chi(T^{\otimes n})$ and exponent $\log_2 6/7\approx0.369<0.3963$.

## Description

Smallest open Pauli-pair target after [[S0019]], [[S0020]] closed $b\le6$. Also open: $\nu(T^{\otimes9})\le8$ (exponent $0.375$). Needs a $k=5$ class solver on 7 qubits per 8-qubit class (C++, see `nu_exact2`, `run_t7_safe.sh`); round 14 shows the $w=2$ fold buys nothing for $m\le6$.

## Evidence

`attacks/round13-pairs/README.md` ("Next"), `attacks/round14-w2/`.

## History

- 2026-10-02 card created (seed).
- 2026-10-02 parked: user is no longer interested in finite instances; the exponent is the target.
