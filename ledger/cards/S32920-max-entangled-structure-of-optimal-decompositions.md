---
id: S32920
aliases: [S32920]
kind: theorem
title: optimal decompositions of psi_{a,b} have |T minus T_max| <= (a+K_a)(gamma(a,b) - ceil(b/2)); one optimal decomposition with |T_max| <= (1/2 - eps) b at infinitely many b gives lambda(a) >= 1/2 + eps/(a-1+K_a)
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0326, S0350, S32830]
assumes: []
concludes: []
related: [S32831, S32832, S32833, S0368, S32800, S32890]
proofs: [attacks/round52-first-rungs/05-referee-02.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, structure]
lean:
statement_sha: d02ff80aa1ae1f77
---

## Statement

Let $a\ge3$, $b\ge1$, $B=\lceil b/2\rceil$, and let $K_a$ and $T_{\max}$ be as in [[S32830]]. Every optimal decomposition $T$ of $\psi_{a,b}$ satisfies $|T\setminus T_{\max}|\le(a+K_a)(\gamma(a,b)-B)$ and $|T_{\max}|\ge B-(a-1+K_a)(\gamma(a,b)-B)$. If there are $\varepsilon>0$ and infinitely many $b$ for each of which some optimal decomposition of $\psi_{a,b}$ has $|T_{\max}|\le(\frac12-\varepsilon)b$, then $\gamma(a,b)\ge(\frac12+\frac{\varepsilon}{a-1+K_a})b$ for every $b\ge1$. If $\lambda(a)=\frac12$ ([[S0350]]), then every optimal decomposition of $\psi_{a,b}$ has $|T\setminus T_{\max}|=o(b)$ as $b\to\infty$.

## Description

Referee strengthening of [[S32833]] (round 52, line 05). The proof of S32833 applies [[S32830]] to one decomposition, and $\lambda(a)$ is both a limit and an infimum, so "every optimal decomposition, all $b\ge b_0$" can be weakened to "some optimal decomposition, infinitely many $b$". Proof: optimal decompositions lie in $\mathcal D(a,b)$ ([[S0326]]); $T\setminus T_{\max}$ is contained in the non-full terms (at most $a(|T|-B)$ by the row count) and the terms with an $L$-local $X$-symmetry (at most $K_a(|T|-\gamma(a-2,b))\le K_a(|T|-B)$ by the pigeonhole and the drop cap); the second inequality is S32830 with $\gamma(a-2,b)\ge B$; along the infinite set $\gamma(a,b)/b\ge\frac12+\frac{\varepsilon}{a-1+K_a}$, and the limit and infimum of [[S0350]] give the bound at every $b$. Dichotomy: either $\lambda(a)>\frac12$, or all optimal decompositions are maximally entangled across $L\mid R$ up to $o(b)$ terms. At $a=3$ line 01's S32800 gives the same with better constants ($t_4=|T_{\max}|$).

Twist caveat: the inputs of S32830 are the same for every signing $\psi^{\mathsf B}_{a,b}$, while $T_{\max}$ is not; S32890 exhibits an optimal decomposition of $\psi^{\mathsf B^\star}_{3,6}$ with $|T_{\max}|=4$. That refutes nothing here, since the hypothesis asks for one good optimal decomposition.

## Evidence

`attacks/round52-first-rungs/05-referee-02.md` (Sections 1.3, 1.5, 4); inputs `attacks/round52-first-rungs/02-fixed-a-slope.md` (Lemma 1, Theorem 3), `attacks/dicke-program/proofs/separability_3b/REPORT.md` (Propositions 1, 4).

## History

- 2026-11-21 created in round 52 by referee line 05 (strengthening of S32833); unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
