---
id: S1622
aliases: [S1622]
kind: lemma
title: level-3 relation of the pi-adic filtration - at depth >= 3 levels 0 to 2 are homogeneous and digit 3 is H cap Q, epsilon, e_2(H_I0 + A_I1), level-1 quadrics, A minus H at level 2, A at level 3
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S1182, S4200]
assumes: []
concludes: []
related: [S0163, S0164, S0165, S0144, S1180, S1181, S0347]
proofs: [attacks/round30-structure/01-bounded-depth.md, scripts/r30_01_levels.py]
referees: [attacks/round30-structure/10-referee-01.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [Dicke, 2-adic, F2, structure]
statement_sha: b74906cc29986d93
---

## Statement

Let $\delta=\sum_{i\le r}c_is_i$ be a decomposition of a $0/1$ vector into primitive stabilizer states in the normal form of [[S0346]], $\varpi^D\delta=\sum_i\varpi^{\lambda_i}(1+\varpi^3z_i)s'_i$ with $s'_i=\mathbf 1_{A_i}+i\varpi\mathbf 1_{H_i}+i\varpi^2\mathbf 1_{Q_i}-\varpi^3\mathbf 1_{H_i\cap Q_i}$, levels $I_j$, and $\epsilon_i=\mathrm{red}(z_i)$. For a finite family $\mathcal F$ of sets let $e_2(\mathcal F)=\sum_{\{F,F'\}\subseteq\mathcal F}\mathbf 1_{F\cap F'}\in\mathbb F_2^N$ (pairs of positions). If $D\ge3$ then relations (0), (1), (2) of [[S0346]] hold with right side $0$, and
$$\sum_{i\in I_0}\big(\mathbf 1_{H_i\cap Q_i}+\epsilon_i\mathbf 1_{A_i}\big)+e_2\big((H_i)_{I_0},(A_j)_{I_1}\big)+\sum_{j\in I_1}\mathbf 1_{Q_j}+\sum_{k\in I_2}\mathbf 1_{A_k\setminus H_k}+\sum_{l\in I_3}\mathbf 1_{A_l}\ =\ [D=3]\,\bar\delta .$$
Consequently, with $\mathrm{Quad}$ as in [[S1182]], $\bar\delta+e_2((H_i)_{I_0},(A_j)_{I_1})$ lies in $\sum_{I_0}(\mathrm{Quad}(H_i)+\mathbb F_2\mathbf 1_{A_i})+\sum_{I_1}\mathrm{Quad}(A_j)$ plus a sum of at most $|I_2|+|I_3|$ flats if $D=3$, and the same holds with $\bar\delta$ replaced by $0$ if $D\ge4$.

## Description

The depth-3 analogue of [[S1182]], completing the outline in `attacks/round29-depth/29-chi-D72.md` Section 7. Proof, pointwise: modulo $\varpi^4$ the left side of the normal form at $x$ is $m_0+\varpi(ih_0+a_1)+\varpi^2(iq_0+ih_1+a_2)+\varpi^3(-p_0+e_0+iq_1+ih_2+a_3)$ (counts of pieces through $x$ by class and digit set), with $i\equiv1+\varpi+\varpi^2\pmod{\varpi^3}$ and $2\equiv\varpi^2+\varpi^3\pmod{\varpi^4}$. Digits 0 and 1 vanish ($m_0=2\alpha$, $h_0+a_1=2\beta$); the $\varpi^2$-coefficient $\alpha+h_0+q_0+h_1+a_2$ is even (relation (2)) and then carries nothing to digit 3, because $2\varpi^2\equiv0\pmod{\varpi^4}$; digit 3 is $\alpha+h_0+\beta+q_0+h_1+p_0+e_0+q_1+h_2+a_3$, and subtracting (2) leaves the display, with $\beta\equiv\binom{h_0+a_1}2$. The quadrics are absorbed in the linear form ($H_i\cap Q_i$ is a quadric of $H_i$, $Q_j$ of $A_j$), but the odd parts $H_i$ of the top class and the level-1 supports enter through $e_2$ and must be enumerated; relation (1) constrains them: $\sum_{I_1}\mathbf 1_{A_j}=\sum_{I_0}\mathbf 1_{H_i}$. Only a necessary condition, like S1182. Round 30 route 07 (deciding $\chi(D^7_2)$) was asked to derive the same relation; merge with its card if both exist.

## Evidence

- `attacks/round30-structure/01-bounded-depth.md` Lemma 2.1, Corollary 2.3.
- `uv run --with numpy python scripts/r30_01_levels.py 200000`: exact Gaussian-integer check of the digit-2 and digit-3 formulas at one point, exhaustive over multisets of at most 4 pieces ($\lambda\le4$, $z\in\{0,1\}$) and on 200,000 random multisets of up to 9 pieces ($\lambda\le5$, seven values of $z$): 115,142 and 63,647 applicable cases, 0 failures. The proof is pointwise, so the check covers arbitrary $H_i,Q_i\subseteq A_i$.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): digit computation through $\varpi^3$ redone from the normal form of the private note 8f (in particular no carry from digit 2 to digit 3, since $2=-i\varpi^2$ jumps two digits); `r30_01_levels.py 200000` re-run, 0 failures; the linear form and the comparison with [[S1182]] checked (the odd parts and level-1 supports must be enumerated). Status set to refereed.
- 2026-10-30 Round 36: the sealed 'relations (0), (1), (2) of S0346' are (L0) to (L2) of S4200, with the same normal form. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Correct. Digit computation mod $\pi^4$ redone independently; digits 0 to 3, carry from digit 2 is zero, consequence follows termwise. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
