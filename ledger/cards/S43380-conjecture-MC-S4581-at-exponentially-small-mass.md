---
id: S43380
aliases: [S43380]
kind: conjecture
title: Conjecture MC - every list of n^(2+eps) stabilizer states capturing 2^(-eta n) of T^n has a signed Pauli fixing n^(1+eps) terms at constant mass cost
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S4581-multi-cluster-iteration
uses: [S0040, S4552]
assumes: []
concludes: []
related: [S4581, S4554, S4555]
proofs: []
referees: []
superseded_by:
tags: [conjecture, chain, capture, lower-bound, T-state]
lean:
statement_sha: 5f730352f794c378
---

## Statement

Let $v=|T\rangle^{\otimes n}$ and, for a signed Pauli $g$, $Q_g=\frac{I-g}2$. There are constants $\epsilon>0$, $\eta>0$ and $C>0$ such that for all sufficiently large $n$, every list $\mathcal L$ of at most $n^{2+\epsilon}$ normalised stabilizer states on $n$ qubits with span $V$ and $\|P_Vv\|^2\ge2^{-\eta n}$ has a signed Pauli $g$ such that (i) $gs=s$ for at least $n^{1+\epsilon}$ terms $s$ of $\mathcal L$, and (ii) $\|P_{Q_gV}v\|^2\ge2^{-C}\|P_Vv\|^2$.

## Description

This is [[S4581]] with the mass threshold $\frac12$ lowered to $2^{-\eta n}$, which suffices for iterating it: [[S43381]] proves that MC implies the goal [[S41800]] by running the chain of [[S4552]] with steps that each kill $n^{1+\epsilon}$ terms at mass cost $2^{-C}$. The Description of [[S4581]] asks for the statement inside a stabilizer code; no code is needed, because for $V$ inside the range of a projector $\Pi$, $P_V\Pi=P_V$, so the code mass of [[S4552]] equals $\|P_Vv\|^2$. MC answers [[S4581]] yes with the same $\epsilon$. A weaker threshold would also do: mass $2^{-n^\theta}$ with $\theta>1-\epsilon$ already gives a superquadratic bound by the same proof (proof file, Remark 2a). Lists may repeat states, and signed Paulis are Hermitian, as in [[S4552]]; the set version of MC is equivalent (deduplicating keeps span and mass).

MC can hold only with $\eta<\beta=\log_2\frac1F$ (the one-term list $\sigma^{\otimes n}$ with $|\langle\sigma|T\rangle|^2=F$ has mass $2^{-\beta n}$). For $\eta<\beta$, [[S4552]] forces every list in the hypothesis to have $\Omega(n^2/\log n)$ terms, so for $\epsilon<1$ counting does not rule out (i). A family of lists of $O(n^2)$ terms with mass $2^{-o(n)}$ in which every signed Pauli $g\ne I$ fixes at most $n^{1+o(1)}$ terms would refute MC; [[S4555]] gives lists with no popular Pauli, of unknown mass.

## Evidence

`attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form`, Conjecture MC and Remarks 3-5.

## History

- 2026-12-02 created by agent D (claim PR #111, ids S43380-S43419).
- 2026-12-02 fresh-context referee: Statement well posed, neither trivially true nor trivially false; Description Correct with minor fixes, now applied (sufficiency, $g\ne I$, $\epsilon<1$); `attacks/auto-S4581-multi-cluster-iteration/referees.md#02-referee`. Status stays stated (a conjecture).
