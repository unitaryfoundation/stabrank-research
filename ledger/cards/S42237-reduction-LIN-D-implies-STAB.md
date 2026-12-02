---
id: S42237
aliases: [S42237]
kind: theorem
title: reduction - the linearity test LIN_D (S42235) with constant K gives uniform Pauli-distribution stability STAB (S42236) with constant 2 + 6K
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-pauli-distribution-stability
uses: [S42234]
assumes: [S42235]
concludes: [S42236]
related: [S41800]
proofs: [attacks/auto-S41800-pauli-distribution-stability/README.md#02-linearity-test]
referees: [attacks/auto-S41800-pauli-distribution-stability/referees.md#02-referee-s42237]
superseded_by:
tags: [reduction, pauli-spectrum, T-state, property-testing]
lean:
statement_sha: 6059f3290eba24a2
---

## Statement

Suppose [[S42235]] holds with constant $K$. Then for every $n$ and every unit vector $f$ on $n$ qubits there is a Pauli string $Q$ with
$$|\langle f|QT^{\otimes n}\rangle|^2\ \ge\ 1-(2+3K)\,t-2\sqrt2\,K\,t^{3/2}\ \ge\ 1-(2+6K)\,t,$$
where $t$ is the total variation distance between $\Xi_f$ and $\Xi_{T^{\otimes n}}$ as in [[S42234]]. In particular [[S42236]] holds with constant $2+6K$.

## Description

The proof has four steps.
1. Total variation at most $t$ gives Bhattacharyya overlap $2^{-n}\sum_P|\langle P\rangle_f|\langle P\rangle_{T^{\otimes n}}\ge1-t$.
2. With $s$ the sign pattern of $\langle P\rangle_f$, the overlap is $\langle f|O_s|f\rangle$, where $O_s=2^{-n}\sum s_P\langle P\rangle_{T^{\otimes n}}P$ has Frobenius norm 1. So $\lambda_{\max}(O_s)\ge1-t$ and $\mathrm{tr}\,O_s^3\ge1-3t-2\sqrt2t^{3/2}$.
3. A trace computation gives $\mathrm{tr}\,O_s^3=1-2\epsilon(s)$ for the test of [[S42235]].
4. Replacing $s$ by the character supplied by LIN$_D$ costs at most $2p(B)+t$, where $B$ is the set of strings on which they differ.

The step-4 character is a Pauli image, because $\langle P\rangle_{QT^{\otimes n}}=\chi_Q(P)\langle P\rangle_{T^{\otimes n}}$. The construction does not use [[S42234]]'s union bound; it uses only its definitions.

## History

- 2026-12-02 created by agent E (run 22, PR 105).
- 2026-12-02 refereed: Correct (fresh-context referee). The three cosmetic remarks ($t\le1$, $K\ge0$, notation in the exact case) are folded into the proof file. The referee checked $n=2$ by hand: flipping the sign at $XX$ gives $\epsilon=3/32$ and $\mathrm{tr}\,O_s^3=13/16$.
