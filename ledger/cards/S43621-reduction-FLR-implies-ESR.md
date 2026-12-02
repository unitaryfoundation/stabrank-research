---
id: S43621
aliases: [S43621]
kind: theorem
title: reduction - FLR (S42132) implies ESR (S43620) with the same eps and any c' in (0,theta) with c' >= c, since the normalised projection of T^m onto a near-capturing span has fidelity below 2^(-cm)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42132-fidelity-descent
uses: [S0001, S0040, S4550]
assumes: [S42132]
concludes: [S43620]
related: [S41800, S43622]
proofs: [attacks/auto-S42132-fidelity-descent/README.md#01-flr-to-esr]
referees: [attacks/auto-S42132-fidelity-descent/referees.md#03-referee]
superseded_by:
tags: [reduction, fidelity, approximate-rank, T-state, NORM-BASED]
lean:
statement_sha: b366a8ae750196e7
---

## Statement

If Conjecture FLR ([[S42132]]) holds with constants $\epsilon>0$ and $c<\theta=\log_2(1/\cos^2\frac\pi8)$, then for every $c'\in(0,\theta)$ with $c'\ge c$, $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$, where $\delta_m=2^{-c'm/2-1}$; in particular Conjecture ESR ([[S43620]]) holds.

## Description

If a span $W$ of at most $m^{2+\epsilon}$ stabilizer states captured $1-\delta_m^2$ of $v=T^{\otimes m}$, the unit vector $\phi=P_Wv/\|P_Wv\|$ would have rank at most $m^{2+\epsilon}$, and for every stabilizer state $s$, $|\langle s,\phi\rangle|\le(2^{-\theta m/2}+\delta_m)/\sqrt{1-\delta_m^2}$ because $|\langle s,v\rangle|^2\le F^m$ ([[S4550]]) and $\|P_{W^\perp}v\|\le\delta_m$. For large $m$ this is below $2^{-c'm/2}$, contradicting FLR (which with $c$ gives the bound with every $c'\ge c$). Proof: the proof file, Lemma 1 and Theorem 2. NORM-BASED.

## Evidence

Proof file, Theorem 2.

## History

- 2026-12-02 created by agent D (claim PR #118, ids S43620-S43659).
- 2026-12-02 refereed: fresh-context referee, Correct (optional title fix applied: the constant $c'$ is any value in $(0,\theta)$ at least $c$); `attacks/auto-S42132-fidelity-descent/referees.md#03-referee`.
