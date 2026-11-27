---
id: S0988
aliases: [S0988]
kind: proposition
title: halving obstruction - for a real F2-dependency of flats, chi_R of half the count is at least rho_2 of its second elementary symmetric function
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0820, S0821]
related: [S0985, S0986, S0987, S0989, S0163, S0060]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [integral-rank, division, shadow, round29]
statement_sha: fff6c9872a4848e1
---

## Statement

Let $A_1,\dots,A_K$ be flats of $\mathbb F_2^n$ with $c=\sum_l\mathbf 1_{A_l}$ even everywhere and $h=c$ (all phases $1$). Then $h/\varpi=-i\varpi\cdot(c/2)$, $\chi_R(c/2)\ge\rho_2(e_2)$ and $\chi_R(h/\varpi)\ge\frac12\rho_2(e_2)$, where $e_2=\sum_{l<l'}\mathbf 1_{A_l\cap A_{l'}}\bmod2$. Always $\rho_2(e_2)\le\binom K2$.

## Description

By Lucas, $(c/2)\bmod2$ is bit $1$ of $c$, i.e. $\binom c2\bmod2=e_2$; then [[S0821]](ii),(iii). This is the digit-1 analogue of [[S0163]] for a halved dependency, and it is the only lower bound on the division lemma [[S0985]] known: it can refute the linear form $\mathrm{DL}(P)$ (if some family has $K=n^{\omega(1)}$ and $\rho_2(e_2)\ge K^{1+\delta}$, Question [[S0989]]) but, being at most quadratic, never the weak form nor [[S0832]]. For two ladders of the same quadric (two symplectic bases) the degree-$4$ parts of $e_2$ cancel (both are the divided square of the polar form, well defined mod $2$), so $e_2$ is a cubic there.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Proposition 1.7.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0988 section). Checks: the reduction mod $\varpi$ of the integer-valued $c/2$ is its reduction mod $2$; Lucas gives that this is $e_2$; S0821(ii) and (iii) apply to the integral vector $c/2$. The two-ladder remark was checked by `uv run --with numpy python scripts/r29_32_e2.py 10 1`: for $n=4..7$, $e_2$ of one ladder has degree $4$, and $e_2$ of two ladders of the same quadric has degree $\le3$. S0985 moved from `uses` to `related` (frontmatter only). Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Correct. $2=-i\varpi^2$, Lucas $c/2\equiv\binom c2$ for even $c$, [[S0821]](ii),(iii); each clause one line. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
