---
id: S44743
aliases: [S44743]
kind: theorem
title: quasi-polynomial error is goal strength - rank m^K of T^m at error 2^(-(log2 m)^a), a < 2, gives chi_delta(T^n) >= n^gamma for every gamma < K at constant delta; at error 2^(-A (log2 m)^2) the degree drops by the factor 1 + A log2 15; so S41800 is equivalent to superquadratic rank at any such error with a < 2
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S41800-error-ladder
uses: [S0001, S0040, S41577, S41581]
assumes: []
concludes: []
related: [S41800, S41584, S42081, S42082, S43620, S44741, S44740, S41583, S42080]
proofs: [attacks/auto-S41800-error-ladder/README.md#01-ladder]
referees: [attacks/auto-S41800-error-ladder/referees.md#04-referee-s44743]
superseded_by:
tags: [T-state, lower-bound, approximate-rank, error-reduction, error-ladder]
lean:
statement_sha: a490a39b3016006f
---

## Statement

Let $K>0$ and $0<\delta\le\frac14$, with $\chi_\delta$ the approximate stabilizer rank of [[S0040]].
1. Let $0<a<2$. If $\chi_{2^{-(\log_2m)^a}}(T^{\otimes m})\ge m^K$ for all sufficiently large $m$, then for every $\gamma<K$, $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for all sufficiently large $n$.
2. Let $A>0$. If $\chi_{2^{-A(\log_2m)^2}}(T^{\otimes m})\ge m^K$ for all sufficiently large $m$, then for every $\gamma<K/(1+A\log_215)$, $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for all sufficiently large $n$.
3. If there are $0<\delta_0<1$ and $\epsilon>0$ with $\chi_{\delta_0}(T^{\otimes n})\ge n^{2+\epsilon}$ for all sufficiently large $n$, then for every function $\eta$ with values in $(0,1)$ and $\eta(m)\to0$, $\chi_{\eta(m)}(T^{\otimes m})\ge m^{2+\epsilon}$ for all sufficiently large $m$.

Consequently, for each fixed $a\in(0,2)$, [[S41800]] holds if and only if there is $\epsilon>0$ with $\chi_{2^{-(\log_2m)^a}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all sufficiently large $m$.

## Description

What it says. The goal [[S41800]] does not need a constant error. It is enough to prove superquadratic rank at any error that tends to zero no faster than $2^{-(\log_2m)^a}$ with $a<2$, for instance at error $m^{-100}$ or $2^{-(\log_2m)^{1.9}}$. At error $2^{-A(\log_2m)^2}$ a rank $m^K$ still gives the goal when $K>2(1+A\log_215)$. Below that scale no route back to the goal is known: these are the rungs ESR ([[S43620]]) and E$_2$ ([[S44741]]), down to the errors $2^{-m^B}$, $B>2$, where the statement is a theorem ([[S44740]]).

Proof (`01-ladder.md`, Lemma 4 and Theorem 5). The error reduction [[S41581]] with $\ell$ levels gives $\chi_\delta(T^{\otimes15^\ell m})\ge\frac12\chi_\eta(T^{\otimes m})$ for every $\eta\ge m^{-\ell}$. Take $\ell=\lceil(\log_2m)^{a-1}\rceil$ in part 1 and $\ell=\lceil A\log_2m\rceil$ in part 2. Then $15^\ell m$ is $m^{1+o(1)}$, respectively at most $15\,m^{1+A\log_215}$, and consecutive values of $15^{\ell(m)}m$ differ by a bounded factor, so monotonicity in the number of qubits ([[S41577]]) covers every $n$. Part 3 is monotonicity in the error.

Relation to carded dictionaries. [[S41584]] uses a fixed number of levels and reaches errors $n^{-C}$. [[S42081]] and [[S42082]] are the dictionary for rank $2^{\kappa\sqrt k}$ at error $2^{-Ak}$. This card is the same error reduction for polynomial rank, where the number of levels may grow like $(\log_2m)^{a-1}$ at no cost in the degree.

No lower bound is proved here. The card says where the goal may be attacked.

## Evidence

`attacks/auto-S41800-error-ladder/README.md#01-ladder`.

## History

- 2026-12-03 created in the owner's session (claim S41800, pull request 142; ids S44540 to S44579 at the time), status proved.
- 2026-12-03 refereed by a fresh-context referee (`attacks/auto-S41800-error-ladder/referees.md#04-referee-s44743`): Correct, no required fixes. Because the proof lets the number of levels grow, the referee read the proof behind [[S41581]] and confirmed that its formula and constant $7$ do not depend on $\ell$ or $m$; it did not re-referee the 15-qubit instrument lemmas there. Its wording suggestions for the proof were applied. Status refereed.
- 2026-12-03 renumbered from S44543 to S44743 by the coordinator. Pull requests 141 and 142 were merged with the same four ids S44540 to S44543, and the build rejected the duplicates; pull request 141 has the lower number and keeps them. The Statement is unchanged. The referee report was written against the old id.
