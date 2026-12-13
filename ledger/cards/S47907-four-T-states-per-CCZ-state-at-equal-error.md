---
id: S47907
aliases: [S47907]
kind: lemma
title: "Four T states per CCZ state at equal error - chi_delta(CCZ^M) <= chi_delta(T^m) for m >= 4M"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41577, S47908, S47910]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex]
referees: [attacks/auto-S41800-projector-chain/referees.md#05-referee-s47907, attacks/auto-S41800-projector-chain/referees.md#06-referee-s47907]
superseded_by:
tags: [transfer, T-state, CCZ, approximate-rank, stabilizer-map]
statement_sha: f6e65849c2b145ba
---

## Statement

Let $c_M=(CCZ|{+}{+}{+}\rangle)^{\otimes M}$. For every $M\ge1$, every $m\ge4M$ and every $0\le\delta<1$,
$$\chi_\delta(c_M)\ \le\ \chi_\delta(T^{\otimes m}).$$

## Description

[[S41577]] gives this with $7M$ in place of $4M$, because it counts $T$ gates in a unitary Clifford+$T$ circuit and CCZ has $T$-count seven. With one measured ancilla per CCZ gate four suffice (Jones, Phys. Rev. A 87, 022328 (2013)): for an ancilla bit $a$ and data bits $x,y$,
$$a-(a\oplus x)-(a\oplus y)+(a\oplus x\oplus y)=(-2+4a)\,xy ,$$
so four phases $e^{\pm i\pi/4}$ on these parities, applied to the ancilla in $|+\rangle$, followed by a Hadamard and a phase gate, write $xy$ into the ancilla with no residual phase. A controlled $Z$ to the third qubit gives the CCZ phase; measuring the ancilla in the $X$ basis and correcting the outcome $-$ by a controlled $Z$ on $x,y$ removes it. Each $T$ is injected from one $T$ state by a CNOT, a computational measurement and a phase correction, and unused $T$ states are measured.

The whole circuit is an instrument with stabilizer branch maps $K_\beta$, $\sum_\beta K_\beta^\dagger K_\beta=1$, and $K_\beta T^{\otimes m}=\gamma_\beta c_M$ (times a stabilizer state of the measured qubits) with $\sum_\beta|\gamma_\beta|^2=1$. If $g$ has rank $R$ and $\|g-T^{\otimes m}\|\le\delta$, then $\sum_\beta\|K_\beta(g-T^{\otimes m})\|^2\le\delta^2$, so some branch with $\gamma_\beta\ne0$ has error at most $|\gamma_\beta|\delta$; dividing by $\gamma_\beta$ gives a vector of rank at most $R$ within $\delta$ of $c_M$. No factor is lost in $\delta$, as in [[S41577]].

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, Section 4, paragraph "Four $T$ states per CCZ". The phase identity is checked on all inputs in `attacks/auto-S41800-projector-chain/verify_projector.py`.

## History

- 2026-12-13 carded from the projector version. Searched the object index of [[S0040]] for transfer cards: [[S41577]] is the only general one and does not cover measured ancillas.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#05-referee-s47907`, `attacks/auto-S41800-projector-chain/referees.md#06-referee-s47907`). Each simulated the gadget exactly at $M=1$: all $32$ branches return $\gamma_\beta c_1$ with $|\gamma_\beta|^2=1/32$. Remarks: completeness $\sum_\beta K_\beta^\dagger K_\beta=1$ is summed from the last outcome backwards because the corrections are adaptive, and the bound holds for every $\delta\ge0$.
