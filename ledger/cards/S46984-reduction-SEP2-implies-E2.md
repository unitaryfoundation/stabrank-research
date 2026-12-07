---
id: S46984
aliases: [S46984]
kind: theorem
title: reduction - SEP_2 (S46983) implies E_2 (S44741), superquadratic approximate rank of T powers at error 2^(-m^2)
status: refereed
priority: archived
date: 2026-12-07
round: attacks/auto-S44741-certificate-height
uses: [S0040, S41570, S46985]
assumes: [S46983]
concludes: [S44741]
related: [S44744, S44740, S46986]
proofs: [attacks/auto-S44741-certificate-height/README.md#4-reduction-of-e_2-to-a-tau-free-separation-statement-checks-stalled-lines]
referees: [attacks/auto-S44741-certificate-height/referees.md#05-referee-s46984]
superseded_by:
tags: [reduction, T-state, approximate-rank, error-ladder, lattice]
lean:
statement_sha: 68afa9d057c6ba7b
---

## Statement

If, for some $\epsilon>0$ and all sufficiently large $m$, every complex span $W$ of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits satisfies $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$ (with $\mathrm{sep}$ as in [[S46982]]), then $\chi_{2^{-m^2}}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$.

## Description

The hypothesis is false ([[S46986]] answers [[S46983]] no), so this correct implication gives nothing; it is kept as the record of a dead route. Any certificate proof of E$_2$ through [[S46985]](2) must use properties of the particular span that approximates $T^{\otimes m}$, not a uniform separation bound.

Proof. Let $W$ be any span of at most $m^{2+\epsilon}$ stabilizer states. For large $m$, $m^{2+\epsilon}<\chi(T^{\otimes m})$ by [[S41570]], so $T^{\otimes m}\notin W$, and $W\ne\mathbb C^N$ because $m^{2+\epsilon}<2^m$. [[S46985]](2) (the successor of [[S46982]]; the definition of $\mathrm{sep}$ cited in the Statement is the same in both) gives $\mathrm{dist}(T^{\otimes m},W)\ge2^{-m^2+4m}\,2^{-7m/2-2}=2^{-m^2+m/2-2}>2^{-m^2}$ for $m\ge5$. By [[S0040]], $\chi_\delta(\psi)\le M$ exactly when some span of at most $M$ stabilizer states is within distance $\delta$ of $\psi$ ($\mathrm{cap}_M$ is monotone in $M$).

The hypothesis is the question [[S46983]] answered yes; the conclusion is [[S44741]]. Like [[S44744]] (from ESR), this is a route into E$_2$, but from a statement about stabilizer spans and the integer lattice that does not mention $T$.

## Evidence

`attacks/auto-S44741-certificate-height/README.md#4-reduction-of-e_2-to-a-tau-free-separation-statement-checks-stalled-lines` (Corollary 4.1).

## History

- 2026-12-07 created by agent B (claim PR 205).
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`05-referee-S46984.md`): the hypothesis matches [[S46983]] answered yes; the quantifier over $W$ and "at most $M$" (monotonicity of $\mathrm{cap}_M$) were made explicit in the proof; the card inherits [[S41570]] and [[S46982]](2).
- 2026-12-07 `uses` repointed from [[S46982]] (deprecated) to its successor [[S46985]]; the proof now notes $W\ne\mathbb C^N$. The Statement's definition of $\mathrm{sep}$ is unaffected.
- 2026-12-07 hypothesis shown false by [[S46986]] (refereed), which refutes [[S46983]]; status unchanged (the implication is correct), priority archived.
