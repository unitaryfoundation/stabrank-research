---
id: S43620
aliases: [S43620]
kind: conjecture
title: Conj ESR - superquadratic approximate rank of T powers at error 2^(-cm/2-1), chi_(delta_m)(T^m) > m^(2+eps) for some c < log2(1/cos^2(pi/8))
status: deprecated
priority: normal
date: 2026-12-02
round: attacks/auto-S42132-fidelity-descent
uses: [S0040]
assumes: []
concludes: []
related: [S41800, S42132, S41583, S41579, S41581, S2305, S47911, S47913]
proofs: []
referees: []
superseded_by: S47913
tags: [conjecture, approximate-rank, capture, fidelity, T-state]
lean:
statement_sha: 452de474c2e5e407
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$ and $\delta_m=2^{-cm/2-1}$. There are constants $\epsilon>0$ and $0<c<\theta$ such that $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$.

## Description

Superquadratic approximate rank at an exponentially small error that is still above the fidelity scale $\delta^2\approx F(T^{\otimes m})=2^{-\theta m}$. It sits between the goal and the fidelity conjecture FLR: the goal [[S41800]] implies it ([[S43622]]), and so does FLR [[S42132]] ([[S43621]]). FLR is used there only on vectors within $\sqrt2\delta_m$ of $T^{\otimes m}$; up to that factor $\sqrt2$ in the radius, ESR says that no unit vector of rank at most $m^{2+\epsilon}$ lies within $\delta_m$ of $T^{\otimes m}$, i.e. FLR restricted to that ball. The statement reads with $\delta_m$ defined from the $c$ it quantifies.

What is known at this error: $\Omega(m^2/\log m)$, as at every fixed error ([[S2305]]). Exactness ([[S41579]]) needs error below $2^{-m(r+1)}$, far smaller. Distillation ([[S41581]]) turns error $2^{-cm/2}$ into constant error only on $N=15^{\Theta(\sqrt m)}$ qubits, where ESR gives rank polylogarithmic in $N$, so ESR is not known to give [[S41800]]. TE [[S41583]] implies ESR for every $B$, through [[S41584]] and [[S43622]] (directly by monotonicity in $\delta$ when $B<\theta/2$).

## Evidence

`attacks/auto-S42132-fidelity-descent/README.md#01-flr-to-esr`.

## History

- 2026-12-02 stated by agent D (claim PR #118, ids S43620-S43659).
- 2026-12-02 fresh-context referee: Statement well posed; two Description claims corrected (TE implies ESR; distillation needs $15^{\Theta(\sqrt m)}$ qubits) and the $\sqrt2$ qualifier added; `attacks/auto-S42132-fidelity-descent/referees.md#03-referee`. Status stays stated.
- 2026-12-14 settled: true for every $c\in(0,\theta)$, by [[S47913]], which is [[S47911]] (refereed twice, both referees confirming that this card follows) combined with the import [[S47912]] from the preprint *Arithmetic tensor geometry*, whose proof is unchecked here. Closed with [[S41800]] at the owner's request. A reduction assumes this card ([[S44744]]), so it stays a conjecture card for the builder and, as for [[S41810]], is closed as `deprecated` with `superseded_by: S47913`: it is settled, not withdrawn.
