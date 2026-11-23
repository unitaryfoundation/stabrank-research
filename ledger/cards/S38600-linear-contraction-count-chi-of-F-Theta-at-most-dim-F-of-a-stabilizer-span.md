---
id: S38600
aliases: [S38600]
kind: lemma
title: Linear contraction count - for a stabilizer span V containing Theta and an admissible map F, chi(F Theta) <= dim F(V), so dim(V cap ker F) <= dim V - chi(F Theta)
status: refereed
priority: high
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001]
assumes: []
concludes: []
related: [S38250, S38501, S38502, S38601, S38604]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [W-tower, admissible-map, kernel, linear-algebra]
lean:
statement_sha: a1e835cc408439f6
---

## Statement

Let $V$ be a linear space of vectors on $n$ qubits spanned by stabilizer states, let $\Theta\in V$, and let $F$ be a linear map from vectors on the $n$ qubits to vectors on a qubit set $R'$ that sends every stabilizer state to a stabilizer state or to $0$. Then $\chi(F\Theta)\le\dim F(V)$, equivalently $\dim(V\cap\ker F)\le\dim V-\chi(F\Theta)$.

## Description

Proof: $F(V)$ is spanned by the nonzero $Ft$, $t$ ranging over stabilizer states spanning $V$; these are stabilizer states, a spanning set contains a basis, and $F\Theta\in F(V)$.

This is the linear form of the kill count S38250(i): kills, merges (images on a common ray) and every further linear dependence among the images all lie in $V\cap\ker F$. Consequences (file 01, §1.1): the coordinator's remark 1 is correct (BK$^*_{\dim}$, S38601, suffices for TG$'$, S38602); maps with $\chi(F\Theta)\ge\chi(\Theta)$ (e.g. $F\Theta=\Theta$) are injective on every optimal span; near-optimal spans of dimension $(1+\eta)\chi$ work with $\eta<\frac{\delta'}{1-\delta'}$; the gain factorization $\frac{\chi(\Phi)}{\chi(\Psi)}=\frac{\dim V}{\dim F(V)}\cdot\frac{\dim F(V)}{\chi(F\Phi)}\cdot\frac{\chi(F\Phi)}{\chi(\Psi)}$ (collapse, waste, image gain, each $\ge1$) for an optimal span $V$ of $\Phi$ and $F$ with $\chi(F\Phi)\ge\chi(\Psi)$.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.1.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
