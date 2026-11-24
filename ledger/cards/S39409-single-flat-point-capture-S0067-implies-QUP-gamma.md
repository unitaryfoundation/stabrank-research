---
id: S39409
aliases: [S39409]
kind: theorem
title: reduction - a positive answer to S0067 (Conj 47.1(eps) for some eps < 1/2) implies QUP_gamma (S39404) with gamma = eps
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0040, S39400, S39401]
assumes: [S0067]
concludes: [S39404]
related: [S0039, S2303, S2305, S3444]
proofs: [attacks/round60-skeleton-uncertainty/01-formulation.md]
referees: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
superseded_by:
tags: [reduction, capture, AND, uncertainty-principle, round60]
lean:
statement_sha: faae54979227b29d
---

## Statement

If for some $\epsilon<\frac12$ and $p_0\ge1$ the bound $\Gamma_p(\lceil p^\epsilon\rceil)\le\frac18$ of [[S0067]] holds for all $p\ge p_0$, then $A(p)<\lceil p^\epsilon\rceil$ for all $p\ge p_0$, and [[S39404]] holds with $\gamma=\epsilon$ and $C=A(p_0)+3$.

## Description

Proof. Suppose $\mathrm{fs}(|0^\ell\rangle)\le p$ with $\ell\ge h:=\lceil p^\epsilon\rceil$. Restricting the $p$ phases to an $h$-dimensional linear subspace through $0$ (restriction of a full-support stabilizer state to an affine subspace is a full-support stabilizer state on it) puts $\delta_0$ in the span of $p$ stabilizer states supported on one $h$-dimensional flat. So $\delta_0$ is captured completely, $\Gamma_p(h)=1>\frac18$, a contradiction. Hence $A(p)<\lceil p^\epsilon\rceil\le2p^\epsilon$ for $p\ge p_0$ ([[S39400]]). By [[S39401]], $\mathrm{def}_D(g)<A(\mathrm{ph}_D(g))+1$; this is $\le2\,\mathrm{ph}_D(g)^\epsilon+1\le3\,\mathrm{ph}_D(g)^\epsilon$ when $\mathrm{ph}_D(g)\ge p_0$, and $\le A(p_0)+1$ otherwise ($A$ is nondecreasing).

Meaning. QUP is the support (AND) form of the exponent question; the point-capture question S0067 is a robust form and is at least as strong. The chain S0067 → S39404, then with [[S39407]] → TG$'$ ([[S39408]]) or with [[S39405]] → S0023 ([[S39406]]), makes the round-23 capture exponent a hypothesis of the W-tower route.

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.5.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/06-referee-01.md (fixes listed there).
