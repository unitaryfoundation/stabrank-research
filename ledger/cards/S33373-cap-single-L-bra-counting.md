---
id: S33373
aliases: [S33373]
kind: theorem
title: cap on L-bra counting - no weighting of stabilizer bras on the odd space kills every 2^j-dimensional code with probability 1/(2^(j+1)+1); certified slope below 1/2 + 2^(-j-2) in every Schmidt-rank class, for every a
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0326, S33371]
related: [S32800, S33372, S32830, S0339, S0338]
proofs: [attacks/round52-first-rungs/18-theorem-A-general-a.md]
referees: [attacks/round52-first-rungs/26-referee-18.md]
superseded_by:
tags: [W-state, barrier, lower-bound]
lean:
statement_sha: 10f9df8511c82028
---

## Statement

Let $a\ge2$, $n=a-1$, $\mathcal O_a$ the $(-1)$-eigenspace of $Z_L$ on $a$ qubits, $0\le j\le n$, and $\mu$ any probability measure on the stabilizer states of $\mathcal O_a$. Then some stabilizer code $V\subseteq\mathcal O_a$ of dimension $2^j$ satisfies $\mu\{\beta:\beta\perp V\}\le\frac{2^{n-j}-1}{2^{n-j}(2^{j+1}+1)}$ (for $j=n-1$: $\le\frac1{2(2^{a-1}+1)}$), and for every $b\ge j+1$ there is a stabilizer state $s$ on $a+b$ qubits with $Z_Ls=Z_Rs=-s$ whose reduced state on $L$ has range $V$.

## Description

Route file Section 1.5 (Proposition C). Proof: average over a Clifford-random code; by transitivity each bra is orthogonal to a random $2^j$-dimensional code with probability equal to the fraction of [[S33371]] (a). Meaning: every inequality of the form "contract $L$ with a $\mu$-random stabilizer bra and count survivors" (line 01's [[S32800]], line 02's row count, the weighted [[S33372]], all mixtures) charges some Schmidt-rank-$2^j$ term at a rate below $\frac1{2^{j+1}+1}$; the resulting class bound is weaker than $|T|\ge\frac{2^{j+1}+1}{2^{j+1}}\chi(\phi)$, i.e. slope below $\frac12+2^{-j-2}$ for $\phi=W_b$ (below $\frac34$ for products), and below $\frac12+\frac1{2(2^a+1)}$ in the class without maximally entangled terms. So a gain $f(a)$ growing in $a$, in particular a quadratic bound in a Schmidt-rank class bearing on [[S0339]] or [[S0338]], needs functionals other than single $L$-bras. [[S33372]] attains the cap as $a\to\infty$ for each fixed $j$. For product terms even arbitrary bras give only $\sigma(T)\ge\chi(\phi)$ ($\sigma$ = fewest terms outside a hyperplane avoiding $W_a$), which is tight on the quadratic-size product of pair decompositions (route file 1.5).

## Evidence

`attacks/round52-first-rungs/18-theorem-A-general-a.md`, Sections 1.5, 1.7 (cap column of the table), 2.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 18.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/26-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
