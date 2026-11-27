---
id: S3741
aliases: [S3741]
kind: lemma
title: Overlap of two full-support quadratic phases is 0 or 2^(-r/2) with r the rank of the form difference
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S3511, S3507, S3740, S3742]
proofs: [attacks/round35-repair/succ-13-15-note.md#s3741]
referees: [attacks/round37-referee/referee-R04.md]
superseded_by:
tags: [stabilizer-rank, quadratic-phases, gauss-sum, qup]
lean:
statement_sha: f14f2c4ad0342c37
---

## Statement

For $j=1,2$ let $\phi_j=i^{a_j}$ with $a_j:\mathbb F_2^n\to\mathbb Z_4$ and $M_j\in\mathrm{Sym}_n(\mathbb F_2)$ such that $a_j(x\oplus y)-a_j(x)-a_j(y)+a_j(0)\equiv 2x^TM_jy\pmod 4$ for all $x,y$. With $r:=\mathrm{rk}_{\mathbb F_2}(M_1-M_2)$,
$$\Big|2^{-n}\sum_{z\in\mathbb F_2^n}\overline{\phi_1(z)}\,\phi_2(z)\Big|\in\{0,\ 2^{-r/2}\}.$$

## Description

The inner-product clause of the refuted [[S3511]], which is true and independent of the false rank bound. The Walsh states of [[S3507]](3) are phases of this kind with $M_j=M^{(j)}$, so with [[S3740]] the overlap of two of them is $0$ or at least $2^{-(2(t_{0,1}+t_{0,2})+2(t_1(B)+t_2(B))+r_{12})/2}$. Proof: the ratio is a phase of the same kind with form $N=M_1-M_2$; on the radical of $N$ it is a real character, and on a complement the squared Gauss sum is $2^r$.

## Evidence

Proof in `attacks/round35-repair/succ-13-15-note.md`, section S3741.

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as a successor of S3511.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R04.md`): Correct. Coset sum and $\lvert G\rvert^2=2^r$ recomputed line by line, including nonzero $a_j(0)$; $r=0$ and an $n=1$ case checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
