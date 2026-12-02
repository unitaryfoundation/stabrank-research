---
id: S42161
aliases: [S42161]
kind: question
title: Can a Hamming-ball cover state on K qubits be prepared from fewer than 1.6415K T states
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-triorthogonal-completion
uses: [S0001]
related: [S41810, S41822, S42160, S42162, S42163, S42164]
proofs: []
referees: []
tags: [Dicke, T-state, exponent, T-count]
statement_sha: 5be45ca958ee13c0
---

## Statement

With $\theta=42895/10^5$, $\alpha=46010/10^5$, $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$ and $\beta=h_2(\alpha\theta)$ as in [[S42160]]: is there $\tau<1.6415$ such that, for every sufficiently large even $K$, some vector $\psi_K\in(\mathbb C^2)^{\otimes K}$ with $\langle x|\psi_K\rangle\ne0$ for all $|x|\le t_K$ and with at most $2^{\beta K}$ nonzero computational-basis amplitudes is a sum of $2^{o(K)}$ vectors, each the output (up to a nonzero scalar) of a circuit of Clifford gates, stabilizer ancillas and Pauli postselections applied to $|T\rangle^{\otimes n_K}$ with $n_K\le\tau K+o(K)$?

## Description

The parameters are those of [[S42163]] (identical to the deprecated [[S42160]] named in the sealed Statement). A positive answer gives $c_T\ge0.02298134/\tau>0.014$ through [[S42164]] (the first version [[S42162]] had the rounded-up constant $0.02298135$). It relaxes the exact binary Dicke synthesis target $\tau_{\mathrm{Dicke}_2}$ of [[S41822]]: a single Dicke layer is not a ball cover, but any state supported on the ball, with any nonzero amplitudes, is one, and no unknown surviving weight $d^*$ has to be hit. The known preparation computes the Hamming weight with AND gadgets and costs about $4K$ copies of $|T\rangle$.

What makes it hard: the support must contain the ball, which spans $\mathbb F_2^K$, so it is not affine, and it must have density at most $2^{-(1-\beta)K}=2^{-0.2834K}$. A lower bound of order $\tau\ge1.6415$ for all such states would close the Ramond route of [[S41821]] at the benchmark.

## Evidence

Stated with the reduction in `attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md`.

## Attempts

- 2026-12-02 `attacks/auto-S41810-triorthogonal-completion/README.md` **stalled**: Hamming-weight comparators built from AND gadgets cost 4 $T$ states per AND and need multiplicative complexity at least the degree minus one, so they need at least about $2K$ and the known comparator uses about $4K$ (Boyar–Peralta give $K-H(K)$ ANDs for the Hamming weight itself); a rank lower bound cannot close the route, since that would need $\chi\ge2^{0.6505K}$ against $c_T\le0.3963$.

## History

- 2026-12-02 Stated by agent D.
