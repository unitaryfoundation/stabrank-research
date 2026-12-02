---
id: S43190
aliases: [S43190]
kind: theorem
title: rank-two fidelity floor - every vector of stabilizer rank at most 2, on any number of qubits, has stabilizer fidelity at least 3/8, with equality only on the Clifford orbit of (|0000> - |++++>) tensor |0...0>
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43021-rank-two-fidelity
uses: [S0001, S0040]
related: [S43021, S42214, S42120, S42221, S2305]
proofs: [attacks/auto-S43021-rank-two-fidelity/README.md#01-rank-two-floor, attacks/auto-S43021-rank-two-fidelity/rank2_certificate.py, attacks/auto-S43021-rank-two-fidelity/rank2_fidelity.py]
referees: [attacks/auto-S43021-rank-two-fidelity/referees.md#03-referee-s43190-s43191]
superseded_by:
tags: [fidelity, lower-bound, rank-extent, magic-state]
lean:
statement_sha: d9538dab068f22b4
---

## Statement

For every $n\ge1$ and every nonzero $f\in(\mathbb C^2)^{\otimes n}$ with stabilizer rank $\chi(f)\le2$ ([[S0001]]), the stabilizer fidelity ([[S0040]]) satisfies
$$F(f)=\max_\phi\frac{|\langle\phi|f\rangle|^2}{\|f\|^2}\ \ge\ \frac38,$$
the maximum over $n$-qubit stabilizer states $\phi$. Equality holds if and only if $n\ge4$ and $f=\lambda\,U\big((|0^4\rangle-|{+}^4\rangle)\otimes|0^{n-4}\rangle\big)$ for a Clifford unitary $U$ and a scalar $\lambda\ne0$.

## Description

What it says. The fidelity floor of rank-2 vectors is $3/8$, uniformly in the number of qubits, and it is attained on four qubits. It is the case $k=2$ of the question [[S43021]]. The general bound [[S2305]] gives only $2^{-12\sqrt{2\log_24}}$ here.

Proof outline (NORM-BASED, plus a finite exact check).
- Any two non-orthogonal stabilizer states are Clifford-equivalent to $|0^n\rangle$ and $|{+}^d\rangle|0^{n-d}\rangle$, with $|\langle\phi_1|\phi_2\rangle|=2^{-d/2}$. Fidelity is unchanged by Cliffords and by appending $|0\rangle$. So every rank-2 vector has the fidelity of $|0^d\rangle+z|{+}^d\rangle$ for some $d$ and $z$; orthogonal pairs give at least $1/2$.
- The overlaps with $|0^d\rangle$ and $|{+}^d\rangle$ alone give at least $(1-2^{-d/2})/2$, with equality only at $z=-1$. This settles $d\ge4$; the value is $3/8$ at $d=4$.
- For $d\le3$, an exact rational SDP certificate gives more than $3/8$ for every $z$. The true minima are numerically $0.789$, $0.622$ and $5/12$; the last is an exact upper bound, attained by the state of [[S42214]].
- $F(|0^4\rangle-|{+}^4\rangle)=3/8$ is an exact integer check over all 4-qubit stabilizer overlaps.

Meaning. The floor makes every rank-2 vector stabilizer-aligned in the sense of Bravyi et al. (fidelity at least $1/4$), so fidelity is multiplicative on products of rank-2 vectors ([[S43191]]).

Proof: `attacks/auto-S43021-rank-two-fidelity/README.md#01-rank-two-floor`, Theorem 1.1.

Does not move [[S41800]] or [[S43105]].

## Evidence

`attacks/auto-S43021-rank-two-fidelity/README.md#01-rank-two-floor`; scripts `rank2_certificate.py` (exact certificate for $d\le3$ and the exact value at $d=4$) and `rank2_fidelity.py` (minima for $d\le5$), run with `uv run --with numpy --with scipy --with cvxpy --with sympy python -u scripts/run_capped.py --gib 2 <script>` (argument `5` for `rank2_fidelity.py`).

## History

- 2026-12-02 created by agent A (claim PR #107, ids S43190-S43229).
- 2026-12-02 refereed by a fresh-context referee: Correct with minor fixes (`attacks/auto-S43021-rank-two-fidelity/referees.md#03-referee-s43190-s43191`). Fixes applied: the certificate script now checks strict positivity, deciding signs exactly in $\mathbb Q(\sqrt2)$ (rerun, same output), and the minima for $d\le3$ are labelled numerical.
