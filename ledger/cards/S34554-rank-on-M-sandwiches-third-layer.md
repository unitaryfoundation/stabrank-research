---
id: S34554
aliases: [S34554]
kind: proposition
title: the third layer up to a factor 2 is the problem on M - chi_M(n) <= chi(D^n_3) <= 2 chi_M(n), where only the values on |x| = 3 mod 4 are prescribed
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S34132]
assumes: []
concludes: []
related: [S0182, S34131, S34550, S34551, S34552]
proofs: [attacks/round52-first-rungs/62-collective-rigidity.md]
referees: [attacks/round52-first-rungs/66-referee-62.md]
superseded_by:
tags: [Dicke, third-layer, mod-4, reformulation]
lean:
statement_sha: f74c27c3b4462b69
---

## Statement

Let $M=\{x\in\mathbb F_2^n:|x|\equiv3\pmod4\}$ and let $\chi_M(n)$ be the least $|T|$ over finite sets $T$ of stabilizer states with coefficients $c_s\ne0$ such that $\sum_{s\in T}c_ss(x)=\delta_{n,3}(x)$ for every $x\in M$, where $\delta_{n,3}=\sum_{|x|=3}|x\rangle$. Then $\chi_M(n)\le\chi(D^n_3)\le2\chi_M(n)$.

## Description

Proof. Left: a decomposition is such a $T$. Right: replace each term by $\frac12(1-Z^{\otimes n})s$ (a stabilizer state or $0$, unchanged on $M\subseteq\mathrm{Odd}$), then each odd $s$ by $s\mathbf 1_M=\frac12(s+i\,S^{\otimes n}s)$, $S^{\otimes n}|x\rangle=i^{|x|}|x\rangle$; this is the sieve identity of [[S34132]] applied term by term, since $\frac12(1+i\cdot i^{|x|})$ is $1$ for $|x|\equiv3$ and $0$ for $|x|\equiv1$ (mod $4$). The result sums to $\delta_{n,3}\mathbf 1_M=\delta_{n,3}$ everywhere.

So superlinear, quadratic and cubic growth of $\chi(D^n_3)$ are equivalent to the same for $\chi_M$, a problem whose only equations are "$=1$ on $\Lambda_3$" and "$=0$ on $E=\Lambda_7\cup\Lambda_{11}\cup\cdots$". There, $s$ and $S^{\otimes n}s$ are proportional (the sieve pair is one term), and junk off $E$ does not exist. Window statements such as [[S34220]] do not transfer with the same constant. Different from [[S34132]]'s $|\chi(D^n_3)-\chi(\mathbf 1_E)|\le2$, which changes the target; here the target stays and the constraints are dropped.

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Section 1.5 (Proposition 1.7).

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/66-referee-62.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
