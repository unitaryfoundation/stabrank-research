---
id: S1627
aliases: [S1627]
kind: proposition
title: the glued deep spans of the second layer have dimension exactly chi(D^(n-1)_2) + ceil((n-1)/2) + 4L, so they miss rank-attainment by at least 4L; parity-respecting versions exist (sketch)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0030, S0314, S0663, S1141, S1142]
assumes: []
concludes: []
related: [S1143, S1626, S0921, S0165, S0727, S0316]
proofs: [attacks/round30-structure/01-bounded-depth.md]
referees: [attacks/round30-structure/10-referee-01.md]
superseded_by:
tags: [Dicke, second-layer, 2-adic, exchange, obstruction]
statement_sha: e7bc7b0c0aa0b977
---

## Statement

For $n\ge7$ and $1\le L\le L_{\max}(n)$ the $k=2$ span $V_L$ of [[S1142]] (optimal decomposition of $D^{n-1}_2$ on $\{x_{n-1}=0\}$, $\lceil(n-5)/2\rceil$ disjoint pair or point states on $\{x_{n-1}=1\}\setminus R$, a non-degenerate two-strand chain with $L+1$ levels inside $R$) has
$$\dim V_L=\chi(D^{n-1}_2)+\lceil(n-1)/2\rceil+4L\ \in\ \big[\chi(D^n_2)+4L,\ \chi(D^n_2)+\lceil(n-1)/2\rceil+4L\big],$$
and $e^{\min}(V_L,\mathbf 1_{\Lambda_2})\ge2L+2$. In particular $V_L$ is never rank-attaining.

## Description

Proof: the three groups have supports in the disjoint regions $\{x_{n-1}=0\}$, $\{x_{n-1}=1\}\setminus R$, $R$, so the sum is direct; $\lceil(n-5)/2\rceil+4L+2=\lceil(n-1)/2\rceil+4L$. Lower end: $\mathbf 1_{\Lambda_2}$ is its $x_{n-1}=0$ slice plus a copy of $W_{n-1}$, so $\chi(D^n_2)\le\chi(D^{n-1}_2)+\lceil(n-1)/2\rceil$ ([[S0030]]); upper end: $\chi(D^{n-1}_2)\le\chi(D^n_2)$ ([[S0314]]). Depth: [[S1142]] via [[S1141]].

Consequence for the depth-3 programme: every property shared by all decompositions of depth $\ge3$ (the level relations [[S1622]], [[S0346]], the slice lemma, the closure [[S1120]], even cancellation [[S0144]]) holds on $V_L$, so no argument from such properties proves more than $\chi(D^n_2)+n/2+O(1)$ for deep spans; rank-attainment (the carry condition $\chi(c_j)=|W_j|$ of [[S0165]]) must be used, and by [[S1626]] the resulting bound is a bound on $\chi$.

Sketch (not part of the Statement): the parity condition of optimal decompositions ([[S0316]]: pieces in the even-weight hyperplane $E$) does not separate either. Replace $R=\{x_{n-1}=1,\ x_0+\dots+x_3=1\}$ by $R'=R\cap E$ (three independent forms for $n\ge6$, dimension $n-3$). $R'\cap\Lambda_2=\{e_{n-1}+e_i:i\le3\}$ is the same affinely independent 4-set, the other pieces already lie in $E$ and off $R'$, so the gadget fits when $a(L)\le n-3$ and S1141 keeps the depth. Which carry of $V_L$ fails rank-attainment was not checked class by class (expected: the chain classes, whose carries on $R$ are vectors of rank $\le2$ presented by up to $4L+2$ pieces, [[S0921]]).

## Evidence

`attacks/round30-structure/01-bounded-depth.md` Proposition 4.2, Remark 4.3.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct after fix by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): construction checked against [[S1142]] at $k=2$, direct sum, exact dimension, both ends of the range, depth. Frontmatter fix: [[S0663]] added to `uses` (the $4L+2$ chain pieces are independent because $M=4L+2$ is the chain span's dimension, which the exact count needs); [[S0316]] moved to `related` (used only by the Sketch). Statement unchanged. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
