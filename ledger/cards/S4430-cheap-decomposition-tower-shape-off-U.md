---
id: S4430
aliases: [S4430]
kind: theorem
title: tower shape off U of a cheap rank-attaining decomposition, for epsilon < 3, epsilon' > epsilon/5, n large - Smith bounds on minimal-depth solutions, rank-attaining carries on the actual coefficients
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0001, S0041, S0140, S0141, S0160, S0164, S4213, S4214, S4234]
assumes: []
concludes: []
related: [S0174, S4314, S4212, S0480, S0106]
proofs: [attacks/round38-prove/P12-note.md]
referees: [attacks/round38-prove/referee-Q21.md]
superseded_by:
tags: [exact, 2-adic, Dicke, reduction, tower, successor, round38]
lean:
statement_sha: 9aa3e4b76a497860
---

## Statement

Let $0\le\epsilon<3$, $\epsilon'>\epsilon/5$ and $n\ge n_0(\epsilon,\epsilon')$. Let $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_ls_l$ be rank-attaining with $M\le n^{2+\epsilon}$, let $T$ be real with $0\le T\le n^{3/5-\epsilon'}$, and let $H,U,X,E$ be as in [[S0160]] at threshold $T$, $t_X=\mathbf 1_{\Lambda_5\setminus U}$, $K$ the multiplicity off $U$ ([[S0041]]), and $e^*=e^*_T$, $e_H=e_H(T)$, $\beta=\mathrm{thr}_T=\frac25(T+1-a_N)-3$ as in [[S4234]].

(1) $e_H\ge e^*\ge1$, $e^*>\beta$ and $K\ge2$.

(2) Let $g\in R^H$ with $Eg=\varpi^{e^*}t_X$, with classes $J_j,W_j$ ([[S0164]]). A level is an integer $0\le j<e^*$; let $\kappa$ be the number of levels with $J_j\ne\emptyset$ and, for such $j$, let $r_j$ be the number of consecutive levels after $j$ with empty class. Then $\kappa\ge1$; $a_{\max}(E_{W_j})\ge j+1+r_j$ for every level with $J_j\ne\emptyset$ ($a_{\max}$ as in [[S4213]]); $e^*=\sum_{J_j\ne\emptyset}(1+r_j)\le\kappa(1+\max_jr_j)$; and $|W_{e^*-1}|\log_2K\ge e^*$. If $a_{\max}(E_{W_j})\le C\log_2|W_j|$ at every level with $J_j\ne\emptyset$, then $C>0$, $M\ge2$, $\kappa\ge e^*/(C\log_2M)>\beta/(C\log_2M)$, and $\kappa\ge c\,T/\log_2n$ with $c>0$ depending only on $C,\epsilon$.

(3) Let $g^{\rm a}=\varpi^{e_H}b|_H\in R^H$, with classes $J^{\rm a}_j,W^{\rm a}_j$, and let $c^{\rm a}_j=\varpi^{-(j+1)}\sum_{h\in W^{\rm a}_j}g^{\rm a}_hs_h$ on the whole cube for $0\le j<e_H$, $c^{\rm a}_{-1}=0$. Then $J^{\rm a}_0\ne\emptyset$, and for $0\le j<e_H$: $c^{\rm a}_j|_X\in R^X$; $\bar c^{\rm a}_{j-1}|_X=\sum_{h\in J^{\rm a}_j}\mathbf 1_{A_h\setminus U}$ over $\mathbb F_2$; $\chi(c^{\rm a}_j)=|W^{\rm a}_j|$, so $c^{\rm a}_j$ is not a multiple of a stabilizer state if $|W^{\rm a}_j|\ge2$. With $\kappa^{\rm a},r^{\rm a}_j$ defined as in (2) over the levels $0\le j<e_H$: $\kappa^{\rm a}(1+\max_jr^{\rm a}_j)\ge e_H>\beta$.

(4) If $e_H=e^*$, in particular if $\ker E=0$, then $g^{\rm a}$ is a minimal-depth solution, so (2) and (3) hold for the same classes.

## Description

Successor of [[S0174]], outcome B of round 38. [[S4314]] is the full-cube form for a lattice-maximal basis; this card is the off-$U$ form, at scale $T$, for the decomposition as given.

What was wrong with S0174. The text is undefined at $n=6$, $T=0$ ($K=1$, $e^*=0$, $\kappa=0$). It seals no relation between $\epsilon,\epsilon'$ and no large $n$, while the depth bound needs [[S4234]](4). Its dichotomy is vacuous: at the last nonempty level $a_{\max}(E_{W_{j}})\ge e^*>\max(0,\beta)\ge\beta/\kappa$. Its second alternative claims rank-attainment for carries of a minimal-depth solution, which minimality does not reach.

What changed. The range is explicit. The informative inequality $\kappa(1+\max r_j)\ge e^*$ replaces the dichotomy. Rank-attainment is moved to the actual coefficients in (3), where [[S0141]] applies; extraness and the Smith bound stay in (2), where [[S4214]] and [[S4213]] apply. Clause (4) says when the two coincide. In (3) the rank is that of the whole-cube vector, not of its restriction to $X$. No counterexample to rank-attainment for a minimal-depth solution is known; it is simply not what minimality says.

Proof. (1): S4234(1) and (4); $e^*\ge1$ by monotonicity of $e^*_T$ in $T$ and S4234(4) at the top scale; $K\ge2$ from $1\le e^*\le|W_{e^*-1}|\log_2K$ (S4213(1)). (2): S4214 for $J_0\ne\emptyset$, blocks of levels, S4213(1) with $r=r_j$. (3): $Eg^{\rm a}=\varpi^{e_H}t_X$, the recursion reduced mod $\varpi$ on $X$, and S0141 for the sub-sums. Full text in the note.

## Evidence

`attacks/round38-prove/P12-note.md`, section S0174 and S4430. Sources: `attacks/round25-exchange/04-F2-dependence.md` Cor 4.2; `attacks/round28-amax/05-referee-r25-04.md` Section 12; `attacks/round36-referee/Y5-note.md` N2.

## History

- 2026-10-31 created in round 38 by agent P12 as the successor of S0174.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q21.md`): Correct. (1) S4234(1),(4), Lemma A, S4213(1). (2) Blocks and log law, constants recomputed. (3) Mod $\varpi$ recursion on $X$, S0141 for actual sub-sums. (4) Uniqueness. Sieve-pair check reproduced. |
- 2026-10-31 Created in round 38 as the successor of S0174, off-$U$ form with explicit range; see attacks/round38-prove/P12-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
