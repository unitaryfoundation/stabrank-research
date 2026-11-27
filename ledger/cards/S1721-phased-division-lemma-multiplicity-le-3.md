---
id: S1721
aliases: [S1721]
kind: proposition
title: phased division lemma at multiplicity at most 3 - the unit part is an exact 2-cover, cost (3n/2+5)K plus the bipartization number of its cover graph
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0820, S0986, S0988, S1720]
related: [S0985, S0987, S0989, S0442, S0144, S1725, S1722]
proofs: [attacks/round30-structure/06-log-enlargement.md]
referees: [attacks/round30-structure/14-referee-06.md, attacks/round36-referee/referee-N50.md]
superseded_by:
tags: [integral-rank, division, phases, multiplicity, round30]
statement_sha: eb255400df2c084d
---

## Statement

Let $f=\sum_{l\le K}r_ls_l$ with $r_l\in R$, $s_l=\tau_l\mathbf 1_{A_l}$ stabilizer states on $n$ qubits, every point in at most $3$ of the $A_l$, and $\varpi\mid f$. Let $I=\{l:r_l\in R^\times\}$. Then $\sum_{l\in I}\mathbf 1_{A_l}\in\{0,2\}$ pointwise: $\{A_l\}_{l\in I}$ is an exact $2$-cover of $U=\bigcup_{l\in I}A_l$, partitioned by the nonempty cells $A_l\cap A_{l'}$ ($l\ne l'\in I$). Let $G$ be the graph on $I$ whose edges are the nonempty cells and $\beta(G)=|E(G)|-\mathrm{maxcut}(G)$. Then
$$\chi_R(\mathbf 1_U)\le|I|+\beta(G),\qquad\chi_R(f/\varpi)\le(3\lfloor n/2\rfloor+5)K+\beta(G)\le(3\lfloor n/2\rfloor+5)K+\tfrac14K(K-1).$$
Conversely, if $f=\sum_{l\in I}\mathbf 1_{A_l}$ (real, unit) then $\chi_R(f/\varpi)\ge\frac12\rho_2(\mathbf 1_U)$.

## Description

The multiplicity-$2$ and $3$ cases asked for by route 19 (its Next item 3). Parity: the unit part $h$ is divisible by $\varpi$ (S0986(i)), so its flat count $c_I$ is even ([[S1720]](i)) and at most $3$. For any $X\subseteq I$, $\mathbf 1_U=\sum_{l\in X}\mathbf 1_{A_l}-\sum_{\text{cells inside }X}\mathbf 1_C+\sum_{\text{cells outside }X}\mathbf 1_C$; take a maximum cut. Then [[S1720]](i) adds $3(\lfloor n/2\rfloor+1)$ per unit piece and S0986(i) adds $K$. The lower bound is [[S0988]], whose $e_2$ is $\mathbf 1_U$ here.

Reading: the phased division lemma holds at multiplicity $\le3$ in the weak (quadratic) form always, and in the linear form $\mathrm{DL}(3\lfloor n/2\rfloor+5)$ whenever the unit cover graph is bipartite (e.g. two flat partitions of $U$). In general the linear form is sandwiched by the combinatorial Question [[S1725]] on unions of exact $2$-covers. A yes to its integral-rank form ($\chi_R(\mathbf 1_U)\le P(n)K$) implies the linear form. The linear form $\mathrm{DL}(P)$ at multiplicity $\le3$ implies its shadow form with $2P$, by the lower bound above; recovering $\chi_R(\mathbf 1_U)$ itself would need a second division of a representation of uncontrolled multiplicity. This relates to [[S0989]] with $e_2=\mathbf 1_U$: a yes to S0989 realised by an exact $2$-cover gives a no to S1725. The quadratic term is an artefact of using only pieces and cells: the dual-hyperoval cover of $\mathbb F_2^{2d}$ has $G=K_{K}$ ($K=2^d+1$), yet $\mathbf 1_U$ is a disjoint sum of $K-1$ flats. This is the parity analogue of [[S0442]](1)-(2) and [[S0144]] (two minimal pieces per point) for a single valuation class; no web structure is needed.

## Evidence

`attacks/round30-structure/06-log-enlargement.md` Proposition B3 and the tests after it. The colouring identity on random grid covers and on the hyperoval covers $d=2,3$ ($K=5,9$, complete cover graphs, $U$ a union of $4$, $8$ flats) is checked by `uv run --with numpy python scripts/r30_06_check.py 5 10 3 1`.

## History

- 2026-10-10 created in round 30 by route 06.
- 2026-10-10 refereed Correct by round 30 route 14 (`attacks/round30-structure/14-referee-06.md`, S1721 section). Re-derived:
  - the parity step and that every unit piece lies in $U$;
  - the cells partition $U$, and the colouring identity holds in all three cases;
  - the max-cut count and the total $(3\lfloor n/2\rfloor+5)K+\beta$;
  - the lower bound via S0988 ($e_2=\mathbf 1_U$);
  - the dual-hyperoval cover ($G=K_{q+1}$, columns meet $U$ in trace hyperplanes, $K-1$ flats).

  `scripts/r30_06_check.py 5 10 3 1` and `6 6 2 7` were re-run. Description fix (Statement unchanged): "In general the linear form is equivalent, up to the factor $2$ and linear terms, to the combinatorial Question [[S1725]] ... (the multiplicity-$2$ case of [[S0989]])" was replaced by the sandwich. The integral-rank form of S1725 implies the linear form, which implies only the shadow form with $2P$. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Correct. Parity gives $c_I\in\{0,2\}$; cut identity gives $|I|+\beta$; the counts add to $(3\lfloor n/2\rfloor+5)K+\beta$; converse is S0988 with $e_2=\mathbf 1_U$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
