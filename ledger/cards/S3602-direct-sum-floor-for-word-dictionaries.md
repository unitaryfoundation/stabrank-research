---
id: S3602
aliases: [S3602]
kind: theorem
title: direct-sum (monomial) floor - a word dictionary whose letters split over s summands all carrying part of v has R_k >= s^k
status: refereed
priority: archived
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3600]
assumes: []
concludes: []
related: [S3603, S0006]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#3-two-floors-for-word-dictionaries-s3602-s3603]
referees: [attacks/round33-xenon/02-referee-01.md]
superseded_by:
tags: [word-dictionary, lower-bound, barrier, round33, xenon]
statement_sha: 021f517ab587aeae
---

## Statement

Let $(V,v)$ be a word dictionary with $V=V_1\oplus\cdots\oplus V_s$ such that every letter of $L(V)$ lies in one of the summands, and $v=v_1+\cdots+v_s$ with $v_i\in V_i$ and $v_i\ne0$ for every $i$. Then $R_k(V,v)\ge s^k$ for all $k\ge1$, hence $\gamma(V,v)\ge\log_2(s)/m$.

## Description

Project each summand to one coordinate with a functional that is $1$ on $v_i$: every word becomes a monomial (a multiple of one standard basis vector of $(\mathbb C^s)^{\otimes k}$) while $v^{\otimes k}$ becomes the all-ones tensor, which needs all $s^k$ monomials. The number $s$ is the number of connected components of the linear matroid of the letters that carry a component of $v$. For the $\pi/8$ state the two principal dictionaries of the sibling repository's campaign both have $s=3$: the 8-letter 4-qubit dictionary (floor $\log_2(3)/4$, exactly the QPG value, so it can at best tie QPG, and it does: $R_k=(k+3)3^{k-1}$) and the 18-letter symmetric 5-qubit dictionary (floor $\log_2(3)/5\approx0.317$, which is below QPG; that dictionary is closed not by this floor but by the growth of $W_k$ recorded in S3605, since its summands are six-ray lines). Not every dictionary is a direct sum: the wiki page's Section 8.6 exhibits a 5-qubit, 35-letter dictionary with connected letter matroid ($s=1$), whose two-block word rank is nevertheless at least $31$ (exponent at least $0.495$ at $k=2$). So the floor explains why the 4-qubit dictionary reproduces QPG; it is one of two tools, the other being S3603, and neither is a campaign-wide barrier by itself.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 3 (proof); attacks/round33-xenon/data/wiki-page-2026-10-16.md, Sections 4.2 and 8.2 (source, with the table of floors per dictionary).

## History

- 2026-10-27 created in round 33 (xenon), transcribed from the sibling repository's wiki page of 2026-10-16 (Section 8.2, "direct-sum floor").
- 2026-10-27 refereed by an independent agent, attacks/round33-xenon/02-referee-01.md (Correct); status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
