---
id: S37061
aliases: [S37061]
kind: proposition
title: no escape inside the profile class - every profile-minimal optimal decomposition of the nine-term petal vector h_3, and of its inflations, has a unique top term lying in the zero set of the vector
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S37060, S36862]
assumes: []
concludes: []
related: [S37104, S37105, S37106, S37062, S36863, S36822, S36476, S36991]
proofs: [attacks/round55-beyond-linear/18-LNP0.md]
referees: [attacks/round55-beyond-linear/22-referee-18.md]
superseded_by:
tags: [padding, local, switching, barrier, W-state, second-layer]
lean:
statement_sha: 93a7a62617b65eac
---

## Statement

Let $h_3$ be the vector of S37060 ($f=3$) and $m\ge0$. Let $D$ be any set of $\chi(h_3)=9$ pairwise non-proportional stabilizer states with nonzero coefficients summing to $H=h_3\otimes|+\rangle^{\otimes m}$ whose vector $(n_D)_D$, read from the largest $D$ down, is lexicographically minimal among all such sets. Then $D$ has exactly one term $w$ of maximal dimension ($3+m$), $H\equiv0$ on the support of $w$, and every Pauli $I\otimes X_iX_j$ on the last $m$ qubits fixes every term of $D$.

## Description

The profile-class existence form of the padding conjectures is false: there is a vector (at every block projection $m$, with shared block-directed Paulis) none of whose profile-minimal optimal decompositions has an unpadded top term. So line 19's switching S37104 (the five-term circuit type can be switched to an unpadded decomposition of the same profile) does not generalize, no tie-break inside the profile class can remove local paddings, and a switching proof of the existence form S37105 must let the profile go up or use the global structure of $W_a\otimes W_b$.

Proof. $m=0$: by S37060 every profile-minimal $D$ has one 3-flat $\Psi$ and eight 2-flats. Counting covered points, junk points (covered at least twice) and excess incidences gives $\beta\ge8-2m_\Psi+\mathrm{exc}/2$, where $m_\Psi$ is the number of support points in $\Psi$ and $\beta$ the number of junk points of triple-carrying 2-flats inside $\Psi$; a 2-flat of $\Psi$ made of support points and such junk points and containing a support point forces at least $3$, $4$ or $5$ excess incidences (by parity, since affine relations of the support have size $\ge12$); the cases $m_\Psi=1,2,3,4$ each contradict these bounds, so $m_\Psi=0$. General $m$: every optimal decomposition of $H$ is an inflation (S36862), dimensions shift by $m$. Not norm-based.

## Evidence

`attacks/round55-beyond-linear/18-LNP0.md`, Section 1.2 (Proposition 2') and Section 1.5 (Proposition 4).

## History

- 2026-11-23 created in round 55 by line 18 (LNP0).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/22-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
