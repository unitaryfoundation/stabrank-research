---
id: S38611
aliases: [S38611]
kind: theorem
title: Conj BK*_theta (polynomial kernel under an admissible map) implies PG_theta with the same epsilon, theta, c, m_0, hence TG'' and the goal S0023
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38600]
assumes: [S38610]
concludes: [S38299]
related: [S38300, S38298, S38602, S0023]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [reduction, W-tower, kernel, polynomial-gain]
lean:
statement_sha: 5b64209a953965f0
---

## Statement

If Conjecture S38610 holds with constants $\epsilon,\theta,c,m_0$, then PG$_\theta$ (S38299) holds with the same constants: for all $m\ge m_0$ and $1\le j\le\lceil m^\theta\rceil\log_2^2m$, $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+c\,m^{-\theta})\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. If $\chi(W_m^{\otimes(j+1)})\ge m^{2+\epsilon}$ the minimum is at most the left side. Otherwise take $V$, $F$ from S38610; by S38600, $\chi(W_m^{\otimes j})\le\chi(FW_m^{\otimes(j+1)})\le\dim F(V)\le(1-cm^{-\theta})\chi(W_m^{\otimes(j+1)})$, and $(1-x)^{-1}\ge1+x$. The quantifiers ($\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$, $c>0$, the height range) are those of PG$_\theta$ as stated in `attacks/round58-tower-growth/02-tower-across-heights.md` §2 and checked by referee 07 (card S38299, Correct); S38300 (PG$_\theta\Rightarrow$TG$''$) and S38298 (TG$''\Rightarrow$S0023 through the height lemma S38018) are refereed in round 58.

Caveat: the card file of S38299 was not opened (exact name unknown, no Glob); the Statement is matched against the line-02 file. A coordinator adopting this card should check the quantifiers of S38299 verbatim.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.6.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
