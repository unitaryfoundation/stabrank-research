---
id: S0629
aliases: [S0629]
kind: lemma
title: if the goal fails, for every eps > 0 infinitely many n have chi(D^n_k) < (4n)^(2+eps) for all k <= n simultaneously
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0302]
assumes: []
concludes: []
related: [S0023, S0303, S0623, S0630]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [Dicke, transfer, T-state, general-k]
lean:
statement_sha: c564c94778b47ab2
---

## Statement

Suppose [[S0023]] fails, i.e. for every $\epsilon>0$ there are infinitely many $m$ with $\chi(T^{\otimes m})<m^{2+\epsilon}$. Then for every $\epsilon>0$ there are infinitely many $n$ such that $\chi(D^n_k)<(4n)^{2+\epsilon}$ for every $0\le k\le n$.

## Description

For such $m$ put $n=\lfloor m/4\rfloor+1$, so $4n-4\le m<4n$; then $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})\le\chi(T^{\otimes m})<m^{2+\epsilon}<(4n)^{2+\epsilon}$ by the exact transfer [[S0302]] (valid at every $k$) and monotonicity of $\chi(T^{\otimes j})$ in $j$ (apply $\langle0|$ to one tensor factor: $\langle0|T\rangle\ne0$, and a one-qubit projection of a stabilizer state is a stabilizer state or $0$). The point is the uniformity: the same $n$ serve all layers, so the dichotomy [[S0630]] may choose the layer after the fact. [[S0023]] is in `related`, not `uses`: the lemma assumes its negation, so listing it as a dependency would wrongly make the lemma conditional on it.

## Evidence

`attacks/round29-depth/01-general-k.md` §5, Lemma 5.0.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §6: negation of [[S0023]], the transfer at every $k$, monotonicity of $\chi(T^{\otimes j})$ re-derived; frontmatter checked). Status set to refereed.
