---
id: S37972
aliases: [S37972]
kind: proposition
title: averaging pair moves over pairs with one decomposition is at most linear - on weight-one disjoint-support decompositions of W_m (x) W_m (x) W_c the drops of all pair contractions sum to at most |T_2| + (c-1)|T_1|, so products and spread decompositions have pair-average m^2/(4(c-1)) resp. m/4; the universal pair-averaged law implies products are not optimal
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37940, S37970]
assumes: []
concludes: []
related: [S37942, S37946, S37884, S37852, S0337]
proofs: [attacks/round57-layer-three/10-exchange-sharing.md]
referees: [attacks/round57-layer-three/14-referee-10.md]
superseded_by:
tags: [third-layer, W-state, move, averaging, barrier, product]
lean:
statement_sha: 213b46261f526b8f
---

## Statement

Let $\phi_c=W_m\otimes W_m\otimes W_c$ with third block $C$, and for a stabilizer state $t$ let $J_t=\{k\in C:\langle e_k|_Ct\ne0\}$. Call a two-qubit bra $\sigma$ admissible if $\sigma(00)\ne0$ and $\sigma(01)+\sigma(10)=0$. Let $T$ be a decomposition of $\phi_c$ whose terms have pairwise disjoint supports contained in $\{x:|x_C|=1\}$, and $T_k=\{t\in T:|J_t|=k\}$. Then $T=T_1\sqcup T_2$, and for every pair $\{i,j\}\subseteq C$ and admissible $\sigma$,
$$|T|-\dim\operatorname{span}\{\langle\sigma|_{ij}t:t\in T\}\le|\{t\in T:J_t\subseteq\{i,j\}\}|,$$
with equality for $\sigma=\langle00|$; hence $\sum_{\{i,j\}\subseteq C}\max_\sigma(\text{drop})\le|T_2|+(c-1)|T_1|$. Consequently, for even $m,c$ the product decomposition (pair decompositions of all three $W$'s) has pair-averaged maximal drop $\frac{m^2}{4(c-1)}$, and the spread decomposition of [[S37940]](b) ($c=m=2^r$) has $\frac{m^2}{4(m-1)}$. If every optimal decomposition of $\phi_c$ had pair-averaged maximal drop $\ge c_0m^{1+\epsilon}$ for all $c\in[\frac m2+2,m]$ and large $m$, then $\chi(\phi_c)<\frac c2(\frac m2)^2$ for all large even $m$ and even $c$ in that window.

## Description

Proof (`10-exchange-sharing.md` Section 1.3): an affine flat inside the weight-one vectors has at most two points, so $|J_t|\le2$. Terms with $J_t\not\subseteq\{i,j\}$ have images whose weight-one parts on $C\setminus\{i,j\}$ are nonzero with disjoint supports, so they enter no linear relation; the drop is the drop on $\{t:J_t\subseteq\{i,j\}\}$, all killed when $\sigma=\langle00|$. A term of $T_2$ is counted for one pair, a term of $T_1$ for $c-1$ pairs. The last sentence: the product decomposition would violate the law, so it is not optimal.

Meaning: the brief's idea "sum the drops over all pairs for a suitable $T$" cannot be run with one $T$ for all pairs: on products and spread decompositions it gives at most linear averages (below $\frac m2$ in the ESM window), and its universal form contains an unproved upper bound, as the universal sharing laws do ([[S37946]], [[S37884]]). By the symmetry of $\phi_c$ under permutations of $C$, choosing $T$ per pair is the same as choosing it for one pair, which is ESM ([[S37942]]) itself. For any optimal $T$ (not only weight-one ones): a term killed by $\langle00|_{ij}$ has $J_t\subseteq\{i,j\}$, so the kill counts summed over pairs are at most $|T_2|+(c-1)|T_1|+\binom c2|T_0|$.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Section 1.3.

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
