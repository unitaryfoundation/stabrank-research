---
id: S34430
aliases: [S34430]
kind: lemma
title: killing lemma with excess - a stabilizer map that kills terms K of a minimal spanning family of U has dim pi(span K) <= ex(U) - ex(Phi U), ex = chi_sub - dim; excess is monotone
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33921]
related: [S0031, S33623, S33920, S34070, S34432]
proofs: [attacks/round52-first-rungs/58-tau-growth.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, lower-bound, technique, kill-count]
lean:
statement_sha: 8ab9738dba59f06a
---

## Statement

Let $U\ne0$ be a subspace containing no stabilizer state, $F=\{s_1,\dots,s_r\}$ a set of $r=\chi_{\rm sub}(U)$ stabilizer states whose span $V$ contains $U$, and $\pi:V\to V/U$. Put $\mathrm{ex}(W)=\chi_{\rm sub}(W)-\dim W$. Let $\Phi$ be a linear map that sends every stabilizer state to a multiple of a stabilizer state or to $0$, and $K=\{j:\Phi s_j=0\}$. Then $\dim\pi(\mathrm{span}\{s_j:j\in K\})\le\mathrm{ex}(U)-\mathrm{ex}(\Phi U)$. In particular $\mathrm{ex}(\Phi U)\le\mathrm{ex}(U)$, and $\mathrm{ex}(U)\ge\mathrm{ex}(\Phi U)+1$ if $K\ne\emptyset$.

## Description

Proof: $\chi_{\rm sub}(\Phi U)\le\dim\Phi V=r-\dim(V\cap\ker\Phi)$, and $V\cap\ker\Phi$ contains $U\cap\ker\Phi$ and $\mathrm{span}K$, whose sum has dimension at least $\dim U-\dim\Phi U+\dim\pi(\mathrm{span}K)$. A minimal family is independent ([[S33921]]) and has no term in $U$, so each killed term contributes. For $\dim U=1$ this is the one-killed-term step of [[S0031]], and for the restriction $x_\ell=0$ of the $\tau$-pencil it is the $+1$ step of [[S33623]](b). The point is that a killed term raises the excess, not the rank, so maps that lower the dimension of the pencil by $2$ or more still pay. This is the engine of [[S34432]].

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Lemma 58.1.

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
