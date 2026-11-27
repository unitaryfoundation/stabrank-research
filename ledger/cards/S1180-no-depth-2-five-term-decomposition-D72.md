---
id: S1180
aliases: [S1180]
kind: computation
title: no decomposition of delta_{7,2} with at most five terms has depth 2; so every one has depth at least 3
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0316, S0328, S0767, S1182, S4200]
related: [S0144, S0342, S0344, S0347, S0371, S0766, S1181]
proofs: [attacks/round29-depth/29-chi-D72.md, scripts/r29_29_f2d2.py, scripts/r29_29_dep5.py]
referees: [attacks/round29-depth/42-referee-29.md]
superseded_by:
tags: [Dicke, 2-adic, F2, computation, exact-values]
lean:
statement_sha: 76736ccf627aab4a
---

## Statement

On $\mathbb F_2^7$, no decomposition $\mathbf 1_{\Lambda_2}=\sum_{j\le r}c_js_j$ into $r\le5$ stabilizer states has depth $2$. Together with [[S0767]], every such decomposition has depth at least $3$.

## Description

A decomposition with $r\le5$ terms is optimal ($\chi(D^7_2)\ge5$, [[S0328]]), so its terms live on the even-weight hyperplane $E\cong\mathbb F_2^6$ ([[S0316]]). At depth 2, relation (0) of [[S0346]] makes the top-class supports a zero-sum family of flats, which is (small-dependency lemma of the private note) a pair $(A,A)$, a triple of type (I) or (II), $(A,A,B,B)$ (possibly $B=A$), a pair plus a triple, or four or five distinct flats with zero sum; [[S1182]] turns relations (1) and (2) into a linear condition in $\mathbb F_2^{64}/\sum\mathrm{Quad}(A_i)$ with at most $5-|I_0|$ extra flats. Every shape fails it, by exhaustive exact $\mathbb F_2$ computation over the 26,387 flats of $\mathbb F_2^6$, one flat of each family taken up to the action of $S_7$ on $E$ (117 orbits of flats; 111 orbits of flats through a point of $\Lambda_2$ under its stabilizer). Survivors, all zero: pairs (117 orbits); types (I)/(II) (11,187 configurations); $(A,A,B,B)$ ($117\times26387$ pairs); $(A,A)+$triple (1,810,096 candidates after the support prune); four distinct flats with zero sum (every 4-set through each orbit representative); five distinct flats with zero sum, split into (a) two members summing to a flat $F$, so that $F$ and the other three form a zero-sum 4-set (498,198 families covering $\Lambda_2$, plus $F=E$), and (b) no two members summing to a flat (two members through $e_1+e_2$, the third arbitrary, the last two read off a sorted table of all $3.48\times10^8$ pair sums). Five distinct flats with zero sum, or four, form a minimal dependency automatically, and the small-dependency lemma of the private note (types (I), (II), cited in [[S0347]]) gives the triples. Controls: the method recovers the unique decompositions of $D^5_2$ (sieve pair, no extra flat) and $D^6_2$ (sieve pair plus the point $1^6$) and finds the level-zero pair of the five-term free-weights identity [[S0344]] after reduction mod $\varpi$. The pair case extends [[S0347]] from the parity-class pair to all pairs.

## Evidence

`attacks/round29-depth/29-chi-D72.md` Sections 2.1, 2.3 and 4 (table of modes, counts and commands; the hand-stopped jobs and why nothing is lost). Box logs (`~/stabrank-research/logs/`): `r29_29_pair6.log`, `r29_29_pair6_ctrl.log`, `r29_29_triple6.log`, `r29_29_aabbb_P.log`, `r29_29_aabbE.log`, `r29_29_aa3b_P.log`, `r29_29_dep4_P.log`, `r29_29_dep4E_P.log`, `r29_29_dep5a2_P.log` (and the slower first version `r29_29_dep5a_P.log`, whose 4-dependency counts agree), `r29_29_dep5aE_P.log`, `r29_29_dep5b_P.log`, `r29_29_dep5_build.log`, `r29_29_dep5_bitmap.log`, `r29_29_dep5_pairs.log`. Box time about 3 hours on 8 to 16 processes. A referee can rerun every mode (`python3 -u scripts/r29_29_f2d2.py MODE 6 ...`, `python3 -u scripts/r29_29_dep5.py ...`) or re-implement the quotient test independently; the weakest links are the private note's level relations and small-dependency lemma (behind [[S0346]], [[S0347]], both proved but unrefereed).

Referee (round 29 route 42, `attacks/round29-depth/42-referee-29.md`): level relations (0) to (2) re-checked; shape list re-derived (a zero-sum multiset of flats splits into minimal ones; pointwise this is [[S0144]]); code of both scripts reviewed; independent re-implementation `scripts/r29_42_ref.py` (box logs `r29_42_*.log`) re-ran the pair ($k=3$, 117 orbits), every zero-sum triple ($k=2$), $(A,A,B,B)$ ($k=1$, no prune) and $(A,A)+$triple ($k=0$, symmetry on the pair instead of the triple): 0 survivors, with all controls; the 4- and 5-dependency modes were code-reviewed (route 29's `partners` checked against brute force on all 117 representatives, hand-stopped jobs covered) but not re-implemented. The small-dependency lemma is not needed: all 953,841 zero-sum triples of flats of $\mathbb F_2^6$ are of type (I) or (II) by brute force. The depth $\ge2$ half of "depth $\ge3$" is also [[S0346]]'s last sentence; [[S0767]] is refereed but not yet in the ledger, so add this card with or after it.

## History

- 2026-10-10 created in round 29 by route 29.
- 2026-10-10 refereed Correct after fixes by round 29 route 42 (`attacks/round29-depth/42-referee-29.md`): [[S0347]] moved from `uses` to `related` (the triple classification it cites is replaced by a brute-force enumeration); [[S0144]] added to `related`; Evidence paragraph added. Statement unchanged. Status set to refereed.
- 2026-10-30 Round 36: uses level relations and the five-term $(7,2)$ clause, both standing in S4200; the refuted 'minimal' clause is not used. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
