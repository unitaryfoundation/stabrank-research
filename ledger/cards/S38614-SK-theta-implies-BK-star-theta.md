---
id: S38614
aliases: [S38614]
kind: theorem
title: Conj SK_theta (code skeleton across a block) implies Conj BK*_theta with the same constants, witnessed by a stabilizer bra on that block
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38820, S38331]
assumes: [S38613]
concludes: [S38610]
related: [S38607, S38609, S38611]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [reduction, W-tower, skeleton, random-bra]
lean:
statement_sha: 27c9878f7a172ac9
---

## Statement

If Conjecture S38613 holds with constants $\epsilon,\theta,c,m_0$, then Conjecture S38610 holds with the same constants; moreover the map $F$ can be taken to be $\langle\sigma|_C\otimes I$ for a stabilizer state $\sigma$ on one block $C$ with $\langle\sigma|W_m\rangle\ne0$.

## Description

Proof. Fix $(m,j)$ in range with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$ and take $V$, $C$, $v_l$ from S38613. Apply S38604 with the uniform distribution on stabilizer states $\sigma$ of $C$, $F_\sigma=\langle\sigma|_C\otimes I$, $\Theta=W_m^{\otimes(j+1)}=W_m\otimes W_m^{\otimes j}$ (block symmetry), $h=\chi(W_m^{\otimes j})$. Then $F_\sigma\Theta=\langle\sigma|W_m\rangle W_m^{\otimes j}$, so $q\ge\Pr[\langle\sigma|W_m\rangle\ne0]\ge1-\frac{40}m$ (S38331(iii)). By S38604(iii) with $U_l=\mathbb Cv_l$, $\mathbb E\dim(V\cap\ker F_\sigma)\ge\sum_l\Pr[F_\sigma v_l=0]\ge(cm^{-\theta}+\frac{40}m)\dim V\ge(cm^{-\theta}+1-q)\dim V$. By S38604(iv) some $\sigma$ with $\chi(F_\sigma\Theta)\ge h$, i.e. $\langle\sigma|W_m\rangle\ne0$, has $\dim(V\cap\ker F_\sigma)\ge cm^{-\theta}\dim V$, i.e. $\dim F_\sigma(V)\le(1-cm^{-\theta})\dim V$. $F_\sigma$ sends stabilizer states to stabilizer states or $0$.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.6.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
