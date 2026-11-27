---
id: S34340
aliases: [S34340]
kind: theorem
title: singleton-class layer 2 at n = 6 - h_2(6) = 6, by five perfect-matching hulls and one point cleaner
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33892, S34190]
assumes: []
concludes: []
related: [S33890, S33894, S34341]
proofs: [attacks/round52-first-rungs/55-hw2-matchings.md]
referees: [attacks/round52-first-rungs/61-referee-55.md]
superseded_by:
tags: [Dicke, restricted-class, exact-value, construction]
lean:
statement_sha: 449e41e149f1fea3
---

## Statement

With $h_2(n)$ as in [[S33892]]: $h_2(6)=6$. Explicitly, for a $1$-factorisation $M_1,\dots,M_5$ of $K_6$, $M_j=\{p_{j1},p_{j2},p_{j3}\}$,
$$\delta_{6,2}=\sum_{j=1}^5\big(|p_{j1}\rangle+|p_{j2}\rangle+|p_{j3}\rangle+|1^6\rangle\big)-5\,|1^6\rangle,$$
and each of the six states is a stabilizer state whose direction space has no nonzero vector of weight $\le2$.

## Description

The lower bound is [[S34190]] (even $n\ge6$). For the upper bound, $p_{j1}+p_{j2}+p_{j3}=1^6$, so the support $\{p_{j1},p_{j2},p_{j3},1^6\}$ is the hull of the perfect matching $M_j$, a 2-flat with all nonzero directions of weight $4$; the state is $|{+}{+}\rangle$ in affine coordinates. The point $1^6$ is the only junk of the five hulls and lies in all of them; one basis state cleans it. Replacing some hull states by their $CZ$ versions changes the last coefficient to minus an odd sum of signs, never zero, consistent with the top-coefficient remark of [[S33890]] ($\binom62$ odd). It is the block used in [[S34341]]. The construction does not extend to $n\equiv2\pmod4$, $n\ge10$, where perfect-matching hulls also carry junk on $L_6,\dots,L_{n-4}$.

## Evidence

`attacks/round52-first-rungs/55-hw2-matchings.md`, Section 1.1.

## History

- 2026-11-22 created in round 52 by line 55.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/61-referee-55.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
