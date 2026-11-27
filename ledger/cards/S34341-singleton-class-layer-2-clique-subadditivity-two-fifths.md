---
id: S34341
aliases: [S34341]
kind: theorem
title: singleton-class layer 2 is subadditive over clique decompositions - h_2(n) <= (2/5) binom(n,2) + O(n), below every junk-free decomposition
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33892, S34340]
assumes: []
concludes: []
related: [S33894, S34190]
proofs: [attacks/round52-first-rungs/55-hw2-matchings.md]
referees: [attacks/round52-first-rungs/61-referee-55.md]
superseded_by:
tags: [Dicke, restricted-class, upper-bound, construction, designs]
lean:
statement_sha: 0a81e0e3f88d3aec
---

## Statement

With $h_2(n)$ as in [[S33892]]: (1) if the edge set of $K_n$ is the disjoint union of the edge sets of cliques on $B_1,\dots,B_k$, then $h_2(n)\le\sum_jh_2(|B_j|)$; and $h_2(n)\le h_2(n+1)$. (2) $h_2(31)\le186$, and $h_2(n)\le\frac25\binom n2$ whenever a Steiner system $S(2,6,n)$ exists. (3) Assuming Wilson's existence theorem for $S(2,6,n)$ (all large $n\equiv1,6\pmod{15}$), $h_2(n)\le\frac25\binom n2+O(n)$ for all $n$. By contrast, every decomposition of $\delta_{n,2}$ by class states without junk (support inside $\Lambda_2$) has at least $\frac12\binom n2$ terms.

## Description

(1) A class decomposition of $\delta_{B,2}$ padded with $|0\rangle$ off $B$ is a family of class states whose combination is $\delta_{B,2}$; summing exact identities over blocks gives $\delta_{n,2}$, with no interaction to check. Monotonicity is restriction to $x_{n+1}=0$. (2) Lines of $PG(2,5)$ give $31$ blocks of size $6$; use $h_2(6)=6$ ([[S34340]]) and $\binom62=15$. (3) Wilson's theorem is classical and cited, not reproved; the next admissible length is within $10$. A junk-free class state holds at most $2$ pairs (three disjoint pairs in a flat force a weight-6 point), hence the $\frac12\binom n2$ bound; the earlier best upper bound $(n-1)\lceil n/4\rceil$ (referee 50) is of that type. More generally $\limsup_nh_2(n)/\binom n2\le h_2(r)/\binom r2$ for every $r$ (Wilson for $S(2,r,n)$), so $h_2(n)=o(n^2)$ iff $\inf_rh_2(r)/\binom r2=0$. No $r$ with ratio below $\frac25$ is known. No bearing on the lower-bound side of [[S33894]].

## Evidence

`attacks/round52-first-rungs/55-hw2-matchings.md`, Section 1.2.

## History

- 2026-11-22 created in round 52 by line 55.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/61-referee-55.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
