---
id: S34342
aliases: [S34342]
kind: lemma
title: window lemma at layer 2 in the singleton class - a term with mu singly covered pairs forces rho(mu) cleaners, rho the single-hull cleaning number; dichotomy |T| >= min(1 + rho(eps n), 2(n-1)/(1+2 eps))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33892]
assumes: []
concludes: []
related: [S33564, S33890, S34343, S34344, S34345, S33894]
proofs: [attacks/round52-first-rungs/55-hw2-matchings.md]
referees: [attacks/round52-first-rungs/61-referee-55.md]
superseded_by:
tags: [Dicke, restricted-class, junk, window, lower-bound]
lean:
statement_sha: 20193c67dcfea1c8
---

## Statement

For $\mu\ge1$ and a graph $G$ on $[\mu]$ let $\phi_G(y)=(-1)^{e_G(y)}$ for odd $y\in\mathbb F_2^\mu$ and $0$ for even $y$, and $J_\mu=\{y:|y|\text{ odd},\ |y|\ge3\}$. Call a stabilizer state on $\mathbb F_2^\mu$ a cleaner if its support contains no vector of weight $1$ and its direction space no vector of weight $1$. Let $\rho(\mu,G)$ be the least number of cleaners whose span contains $\phi_G\mathbf 1_{J_\mu}$, and $\rho(\mu)=\min_G\rho(\mu,G)$.

Let $\delta_{n,2}=\sum_{s\in T}c_ss$ with all $c_s\ne0$ and every $s$ a stabilizer state whose direction space has no nonzero vector of weight $\le2$. For $s\in T$ let $\mu^1_s$ be the number of weight-2 points covered by $s$ alone, and $m=\max_s\mu^1_s$. Then (1) for every $s$ and every set $M$ of $\mu$ pairs covered by $s$ alone, at least $\rho(\mu)$ terms other than $s$ meet $\operatorname{span}(M)$; (2) $|T|\ge1+\rho(m)$ and $m\ge n(n-1)/|T|-n/2$; (3) for every $\epsilon>0$, $|T|\ge\min\{1+\rho(\lceil\epsilon n\rceil),\ 2(n-1)/(1+2\epsilon)\}$.

## Description

Pull back along $\iota(y)=\sum_jy_jp_j$ (the pairs are disjoint, so $|\iota(y)|=2|y|$): the target becomes the units, $s$ becomes exactly $\phi_G$ on $O_\mu$ (its window support is $O_\mu$, and unit values force the phase form $(-1)^{e_G}$, as in line 42 Section 1.4), and every other term becomes $0$ or a cleaner (pairs of $M$ are covered by $s$ alone; class directions have $x$-weight $2|v|\ge3$). So the other terms span $-\phi_G\mathbf 1_{J_\mu}$, which lives on $L_6\cup L_{10}\cup\cdots$ of the window. (2)–(3) combine this with covering: $|T|\lfloor n/2\rfloor\ge n(n-1)-\sigma_1$ and $\sigma_1\le|T|m$, plus monotonicity of $\rho$ ([[S34343]]). Lemma J ([[S33564]]) is the special case giving $\rho(\mu)\ge\mu-2$. It is a single-term charge: one cleaner may serve many windows. In hull-only decompositions ($A_s$ equal to the hull of its matching) the window needs $\ge(\mu-1)(\mu-2)/2$ cleaners (alternating 6-cycles), giving $2n-O(n^{2/3})$ terms there (file, Section 1.6, not carded).

## Evidence

`attacks/round52-first-rungs/55-hw2-matchings.md`, Section 1.3 (Lemma 1.3, Corollary 1.3).

## History

- 2026-11-22 created in round 52 by line 55.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). open card S33894 moved from uses to related; refereed by attacks/round52-first-rungs/61-referee-55.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
