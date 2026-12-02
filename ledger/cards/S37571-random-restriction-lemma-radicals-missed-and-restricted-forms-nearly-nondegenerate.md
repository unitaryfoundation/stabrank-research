---
id: S37571
aliases: [S37571]
kind: lemma
title: random restriction lemma R1 - a uniform x-subspace misses a fixed subspace R except with probability 2^(dim R + x - n), and restricts any symmetric form to radical at least r (radical missed) with probability at most 3.47 * 2^(-binom(r,2)); moment form E[2^rho] < 6.3
status: refereed
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: []
assumes: []
concludes: []
related: [S36660, S36750, S36820, S36900, S37570, S35820]
proofs: [attacks/round55-beyond-linear/06-referee-01.md, attacks/round55-beyond-linear/09-referee-UC.md, attacks/round56-milestone/10-referee-foundations.md]
referees: [attacks/auto-S37571-referee-random-restriction/referees.md#01-referee-s37571]
superseded_by:
tags: [random-restriction, bilinear-forms, isotropic-subspaces, uncertainty-principle, second-layer]
lean:
statement_sha: d838fa426c00347f
---

## Statement

Let $V_W$ be an $\mathbb F_2$-vector space of dimension $n$, $V_P\le V_W$ a subspace, $\beta$ any symmetric bilinear form on $V_P$ (alternating or not, possibly degenerate) with radical $R=\{v\in V_P:\beta(v,V_P)=0\}$, and let $V_X$ be a uniformly random $x$-dimensional subspace of $V_W$ ($0\le x\le n$). Put $M=V_P\cap V_X$, $\rho=\dim\{m\in M:\beta(m,M)=0\}$ and $E=\{V_X\cap R=0\}$. Then (i) $\Pr[E^c]\le2^{\dim R+x-n}$; (ii) for every integer $r\ge1$, $\Pr[E\text{ and }\rho\ge r]\le3.47\cdot2^{-r(r-1)/2}$; (iii) $\mathbb E[2^{\rho}\mathbf 1_E]<6.3$.

## Description

The probabilistic core of UC (Theorem R of S36660, and S36750) and of Lemma Q (S36820, S36900), cited there as "Lemma R1 of S36660" although it was in no card Statement. Proof of (i): $\Pr[v\in V_X]=\frac{2^x-1}{2^n-1}\le2^{x-n}$ for each $v\ne0$, union over $R\setminus0$. Proof of (ii): on the event, an $r$-space $L\le\mathrm{rad}(\beta|_M)$ is totally isotropic, meets $R$ trivially, lies in $V_X$, and $M\le L^\perp$ (codimension $r$ in $V_P$, as $l\mapsto\beta(l,\cdot)$ is injective on $L$). First moment over such $L$: at most $3.47\cdot2^{r\dim V_P-\binom r2-r^2}$ of them (ordered-basis count, $|GL_r(\mathbb F_2)|\ge0.2887\cdot2^{r^2}$; the diagonal of $\beta$ is never used); $\Pr[L\le V_X]\le2^{-r(n-x)}$; given that, $M/L$ is uniform on its dimension $\mu\ge\max(0,\dim V_P+x-n-r)$ inside $V_P/L$ and lies in $L^\perp/L$ with probability $\le2^{-r\mu}$. (iii): $2^\rho=1+\sum_{q=1}^\rho2^{q-1}$ and (ii) give $\mathbb E[2^\rho\mathbf 1_E]\le1+\sum_{q\ge1}2^{q-1}\min(1,3.47\cdot2^{-\binom q2})<6.3$. Use: applied once per piece with one common $V_X$ and a union bound (or, for (iii), Markov on the sum over pieces); no independence between pieces is needed. Not norm-based by itself (pure linear algebra); the theorems that use it are NORM-BASED via S2303(2).

## Evidence

`attacks/round55-beyond-linear/06-referee-01.md` §1.6 (first proof, constant 4); `attacks/round55-beyond-linear/09-referee-UC.md` §1.1-1.2 and §1.4 (independent re-derivation, constant 3.47, moment form); `attacks/round56-milestone/10-referee-foundations.md` §1.2 (third derivation, hand checks on $\mathbb F_2^2$ with alternating and non-alternating forms).

## History

- 2026-11-23 created in round 56 by referee 10 (foundations). (i),(ii) proved by referee 06 in round 55 and re-derived independently by referees 09 and 10; (iii) proved by referee 09 (S36750 proof), re-derived by referees 13 (constant 4) and 10. The coordinator may set `refereed` with `referees` = the 09 and 10 files.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-12-02 fresh referee (agent C, PR 56; `attacks/auto-S37571-referee-random-restriction/referees.md#01-referee-s37571`): Correct, all three parts, every step re-derived. $1/0.288788=3.4628<3.47$; the sum in (iii) is $6.2265<6.3$; hand check on $\mathbb F_2^3$ with the dot product ($x=2$, $r=1$) matches. File 06 has the weaker constant 4 and file 09 the moment bound $<7$; neither affects the Statement. Status set to refereed.
