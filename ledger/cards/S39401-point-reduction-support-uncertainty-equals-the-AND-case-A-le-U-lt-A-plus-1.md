---
id: S39401
aliases: [S39401]
kind: theorem
title: point reduction - every nonzero g on an affine D restricts to a point function on a flat of dimension floor(def_D g), so fs(|0^floor(def)>) <= ph_D(g), A(s) <= U(s) <= A(s)+1, and the restriction does not raise effective counts
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S39400]
assumes: []
concludes: []
related: [S2303, S36660, S0067, S38330, S2306]
proofs: [attacks/round60-skeleton-uncertainty/01-formulation.md]
referees: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
superseded_by:
tags: [uncertainty-principle, AND, random-restriction, full-support, round60]
lean:
statement_sha: d123cb7000102ce4
---

## Statement

With the notation of [[S39400]]:
(i) for every affine $D\subseteq\mathbb F_2^n$ and every $g:D\to\mathbb C$, $g\ne0$, there is an affine subspace $L\subseteq D$ of dimension $\ell=\lfloor\mathrm{def}_D(g)\rfloor$ with $|L\cap\mathrm{supp}\,g|=1$; consequently $\mathrm{fs}(|0^{\ell}\rangle)\le\mathrm{ph}_D(g)$, so $\mathrm{def}_D(g)<A(\mathrm{ph}_D(g))+1$, and $A(s)\le U(s)\le A(s)+1$ for every $s\ge1$;
(ii) if $g=\sum_{t\in T}c_t\,t|_D$ for a finite family $T$ of stabilizer states, then $\mathrm{ph}_D(g)\le K^D_{\rm eff}(T)$, and every affine $L\subseteq D$ satisfies $K^L_{\rm eff}(T)\le K^D_{\rm eff}(T)$.

## Description

Proof of (i): $L$ uniformly random of dimension $\ell$ in $D$, $X=|L\cap\mathrm{supp}\,g|$. Then $\mathbb EX=2^{\ell-\mathrm{def}}\in(\frac12,1]$ and, since $\Pr[x,y\in L]=2^{\ell-d}\frac{2^\ell-1}{2^d-1}<2^{2(\ell-d)}$, $\mathbb E[X(X-1)]<(\mathbb EX)^2$ (zero if $|\mathrm{supp}\,g|=1$). With $\mathbf 1[X=1]\ge X-X(X-1)$, $\Pr[X=1]>\mathbb EX-(\mathbb EX)^2\ge0$. Restricting a full-support stabilizer state to an affine subspace gives a full-support stabilizer state on it, and translating the point to $0$ is a Clifford, so $g|_L=c\,\delta_p$ ($c\ne0$) gives $\mathrm{fs}(|0^\ell\rangle)\le\mathrm{ph}_D(g)$. Hence $\lfloor\mathrm{def}_D(g)\rfloor\le A(\mathrm{ph}_D(g))$ for every $g$, so $U\le A+1$; $A\le U$ is $g=\delta_0$. Proof of (ii): $t|_D$ is a stabilizer function on $F=A_t\cap D$; in affine coordinates with $F=\{y_1=\dots=y_c=\mathrm{const}\}$ its phase extends to $D$ by ignoring $y_1,\dots,y_c$, and $\mathbf 1_F$ is $2^{-c}$ times $2^c$ characters, so $t|_D$ is a combination of $2^c$ phases on $D$. For $L\subseteq D$ meeting $A_t$, $\dim(A_t\cap L)\ge\dim(A_t\cap D)+\dim L-d$.

Meaning. The support form of the uncertainty principle is exactly the AND case, for all phase sums: $\mathrm{def}_D(g)\le C\,\mathrm{ph}_D(g)^\gamma$ for all $g$ iff $A(s)\le C's^\gamma$. For a family of stabilizer terms the reduction keeps effective counts, so support uncertainty for any class closed under restriction to flats reduces to a point on a flat of dimension $\lfloor\mathrm{def}\rfloor$. For W towers the identity off that flat is discarded. A skeleton principle that beats AND must use the identity on many flats at once.

Novelty unchecked: elementary random restriction, the same device as [[S36660]].

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.2.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/06-referee-01.md (fixes listed there).
