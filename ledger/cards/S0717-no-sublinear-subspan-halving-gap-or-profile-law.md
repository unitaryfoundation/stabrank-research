---
id: S0717
aliases: [S0717]
kind: proposition
title: no sub-span halving with o(M) loss, no profile law, no cyclic gap lemma - all refuted by the two-strand chains
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0101, S0662, S0663, S0664, S0705, S0706, S0708, S0715, S4180]
assumes: []
concludes: []
related: [S0426, S0132, S0712, S0709]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [refutation, halving, gap-lemma, profile, a-max]
lean:
statement_sha: 05095658482d99de
---

## Statement

(1) For no $c>0$ and no nondecreasing $g(M)=o(M)$ does the halving property $\mathrm H(c,g)$ ([[S0705]]) hold; in particular $\mathrm{Split}_{1/2}(C)$ fails for every $C$. (2) No inequality $a_{\max}(V)\le C+f(\dim V-\rho_2(V))$ with $f$ finite-valued holds; in particular spans with cyclic $L_V/L_S(V)$ have unbounded $a_{\max}$, and the profile law $a_{\max}\le C+2\log_2(\dim V-\rho_2(V))$ is false for every $C$. (3) There are no $c>0$ and $g=o(M)$ such that every span with cyclic quotient has a lattice-maximal basis and generator with $|\{s:u_s\ge a_{\max}-g(M)\}|\ge c\dim V$ (notation of [[S0708]]).

## Description

All three follow from route 03's two-strand chains ($A(M)\ge M/2-1$, [[S0664]]), which have cyclic quotient ([[S0715]]). (1) Iterating $A(M)\le g(M)+A(\lfloor(1-c)M\rfloor)$ ([[S0706]]) gives $A(M)\le\sum_ig((1-c)^iM)=o(M)$. (2) $\dim V-\rho_2(V)=1$ and $a_{\max}=2L+2$. (3) By [[S0708]](3),(4) such a statement self-iterates on sub-basis spans and again gives $a_{\max}=o(M)$ for cyclic spans. These were the sub-span forms of the halving, gap and profile candidates of round 29 route 05 (pre-route-03 they survived every test; Section 4 of the route file had named "constant class sizes" as the way they fail). The trivial sum bound is sharp ([[S0709]]); in sub-span form only a linear law $A(M)=O(M)$ remains possible, and the live form is the relaxed one ([[S0712]]). Rests on S0663, pending referee.

Referee notes (route 13). (1) Iterate with $\bar A(M)=\max_{m\le M}A(m)$, so the monotonicity of $A$ is not needed; $\mathrm{Split}_{1/2}(C)$ implies $\mathrm H(\frac13,C)$ since $\lceil M/2\rceil\le\frac23M$ for $M\ge2$. (2) uses $\dim V-\rho_2(V)=1$ (unconditional, [[S0715]] note (a)) and $a_{\max}=2L+2$ ([[S0663]]). (3) In (3) $g$ is not assumed nondecreasing; replace it by $g^*(M)=\sup_{m\le M}g(m)$, again $o(M)$, which weakens the hypothesis. The top set $\{u_s\ge a-g\}$ has its complement $B'$ of size $\le(1-c)M$ with $a_{\max}(\mathrm{span}B')\ge a-g$ by [[S0708]](1), and $\mathrm{span}B'$ is again cyclic. So all three parts are conditional on S0663 (now in `uses`).

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Proposition 10.1.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 8): (1) to (3) re-derived; fixes: `uses` completed (S0101, S0103, S0662, S0663; S0663 moved from `related`), Description notes. Conditional on S0663. Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only the $\rho_2$ count is used; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
