---
id: S46464
aliases: [S46464]
kind: theorem
title: reduction - cap(V_1+V_2) <= 2(cap U_r + S(k) F^n)/mu(U_r,V_2) for near-symmetric V_1 and a k-term span V_2, hence Conj FF (S46463) gives mixed LOWCAP (S46465)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: [S46460, S46461, S2305, S4550]
assumes: [S46463]
concludes: [S46465]
related: [S44260, S2301, S46462]
proofs: [attacks/auto-S44260-mixed-lists/README.md#01-agent-mixed]
referees: [attacks/auto-S44260-mixed-lists/referees.md#04-referee-s46464]
superseded_by:
tags: [T-state, capture, conditioning, reduction]
lean:
statement_sha: 05ad3f96db23b089
---

## Statement

With $F$, $\beta=\log_2(1/F)$, $t_n$, $\mathrm{cap}$, $U_r$, $\epsilon_0$ and the defect as in [[S46460]], and $\mu$ as in [[S46461]], let $\mathcal S(k)=2^{12\sqrt{k\log_2(2k)}}$. Let $n\ge6$, $J\le n/64$ an integer, $r=8J$, $\rho=r/n<1-F$ and $\epsilon_0\le\frac18$. Let $V_1$ be spanned by any number of stabilizer states of defect at most $J$, and $V_2$ by $k$ arbitrary stabilizer states. Then
$$\mathrm{cap}_{V_1+V_2}\le\frac{2\big(\mathrm{cap}_{U_r}+\mathcal S(k)F^n\big)}{\mu(U_r,V_2)}\le\frac{2^4\cdot2^{-D(\rho\|1-F)n}+2\mathcal S(k)F^n}{\mu(U_r,V_2)}.$$
In particular, [[S46463]] implies a positive answer to [[S46465]].

## Description

Two refereed lower bounds on capture combine through one geometric quantity:
- $V_1\subseteq U_r$, whose capture is bounded by [[S46460]];
- $\mathrm{cap}_{V_2}\le\mathcal S(k)F^n$, by S2305(1) with [[S4550]].

[[S46461]] then pays $2/\mu(U_r,V_2)$.

The conclusion is only for $k=o(n^2/\log n)$, or $k\le cn^2/\log n$ with $12\sqrt{2c}<\beta-0.1023$. FF for longer lists would not give more.

**Proof** (`README.md#01-agent-mixed`, Theorem 2.2): monotonicity of capture, [[S46461]](1) with $A=U_r$, $B=V_2$, and $6/(1-2\epsilon_0)\le8$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S44260, run 91, PR 192).
- 2026-12-07 refereed by a fresh-context referee (`04-referee-S46464.md`): Correct. The referee required three things, all now in the Statement and the proof file:
  - the hypothesis $\epsilon_0\le\frac18$;
  - the citation S2305(1) with [[S4550]], not S2301 alone;
  - the cap on $k$.

  Status refereed.
- 2026-12-12 its hypothesis FF [[S46463]] was refuted by [[S47860]] (refereed). The implication stays true but is vacuous in general. It still applies to the lists for which FF is proved ([[S47780]], [[S47821]]). Agent E, claim PR 229, run 224.
