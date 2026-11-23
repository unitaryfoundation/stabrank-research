---
id: S39267
aliases: [S39267]
kind: lemma
title: absorbers of W_m - closed under rank-preserving admissible maps on the base, inherited by smaller blocks, factors need near-multiplicativity, dense generic subspaces are the easiest to absorb
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0300]
assumes: []
concludes: []
related: [S39260, S39261, S39262, S39268]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md]
referees: []
superseded_by: S39330
tags: [W-tower, uniformity, absorption, spanning-number]
lean:
statement_sha: fb2f3b485151eaaa
---

## Statement

Call $\Psi\ne0$ (on a qubit set $R$) a $\delta$-absorber of $W_m$ if $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$. Let $F$ be a linear map on $R$ (to any qubit set) that sends stabilizer states to stabilizer states or $0$, up to scalars.
- (a) If $\Psi$ is a $\delta$-absorber of $W_m$ and $\chi(F\Psi)=\chi(\Psi)$, then $F\Psi$ is a $\delta$-absorber of $W_m$.
- (b) If $\Psi$ is a $\delta$-absorber of $W_m$, it is a $\delta$-absorber of $W_l$ for every $1\le l\le m$.
- (c) If $X$ and $Y$ are on disjoint qubit sets and $\chi(W_m\otimes X)\le(1+\delta_0)\chi(X)$, then $\chi(W_m\otimes X\otimes Y)\le(1+\delta_0)\chi(X)\chi(Y)$. Hence $X\otimes Y$ is a $\delta$-absorber of $W_m$ whenever $\chi(X\otimes Y)>\frac{1+\delta_0}{1+\delta}\chi(X)\chi(Y)$.
- (d) If $Q$ is a subspace on $R$, $F$ is injective on $Q$, and $F(Q)=\mathbb C^{2^{n'}}$ with $2^{n'}=\dim Q$, then $\mathcal S(W_m\otimes\mathbb C^{2^{n'}})\le\mathcal S(W_m\otimes Q)$.

## Description

Proofs.
- (a) and (d): $I_C\otimes F$ is admissible and maps $W_m\otimes\Psi$ to $W_m\otimes F\Psi$ (respectively $W_m\otimes Q$ onto $W_m\otimes\mathbb C^{2^{n'}}$). Images of a spanning set span the image.
- (b): $\langle0|^{\otimes(m-l)}$ on $C$ maps $W_m$ to $W_l$.
- (c): tensor an optimal decomposition of $W_m\otimes X$ with one of $Y$.

Uses for UTG ([[S39261]]).
- By (b), absorbers of $W_m$ absorb $W_3$. A $W_3^{\otimes b}$-absorber is a $W_3$-tower stall at height $b$.
- By (c), absorbing factors give refutations only together with a near-multiplicativity lower bound, and none is known beyond stabilizer $Y$. An absorbing factor $X$ has $\chi(X)>m^{4/3}2^{-C\sqrt{\log m}}$ by [[S39260]], so it lies in the window itself.
- By (d), with $\mathcal S(Q)=\dim Q$, GTG ([[S39268]]) at $2^{n'}$ excludes linear absorption ([[S39262]]) on $Q$. Example: $m=2^\ell$ and $Q=\mathcal W_j$, the span of $|e_{i_1}\rangle\otimes\cdots\otimes|e_{i_j}\rangle$. Blockwise binary encoding is linear on units, so $|x\rangle\mapsto|Lx\rangle$ is admissible and maps $\mathcal W_j$ onto $\mathbb C^{m^j}$. The same map sends the tower $W_m^{\otimes j}$ to $|{+}\rangle^{\otimes j\ell}$, of rank $1$.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.1 (F2, F3), §1.6(b),(c), §1.7(iv).

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); deprecated in favour of S39330 (referee).
