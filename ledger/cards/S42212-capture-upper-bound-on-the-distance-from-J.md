---
id: S42212
aliases: [S42212]
kind: proposition
title: capture upper bound - for an orthogonal splitting of psi into pieces in spans of R_j stabilizer states, dist^2(psi^k, J_(k,d)) <= prod_j Pr[Bin(k, |u_j|^2) <= d R_j]
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-dd-witnesses
uses: [S0001, S0040, S42200]
assumes: []
concludes: []
related: [S42202, S42205]
proofs: [attacks/auto-S42202-dd-witnesses/01-witnesses.md]
referees: [attacks/auto-S42202-dd-witnesses/02-referee-A.md, attacks/auto-S42202-dd-witnesses/03-referee-B.md]
superseded_by:
tags: [approximate-rank, polynomial-method, fat-points, NORM-BASED]
lean:
statement_sha: c37cb74a5054ea43
---

## Statement

Let $\psi$ be a unit vector in $\mathbb C^{2^n}$ and $\psi=u_0+u_1+\dots+u_M$ with the $u_j$ mutually orthogonal, and for $j\ge1$ let $u_j$ lie in the span of $R_j$ stabilizer states; $p_j=\|u_j\|^2$. Then for $k>d\ge1$, with $J_{k,d}$ as in [[S42200]],
$$\mathrm{dist}^2\big(\psi^{\otimes k},J_{k,d}\big)\ \le\ \Pr_{\alpha\sim\mathrm{Mult}(k;p_0,\dots,p_M)}\big[\alpha_j\le dR_j\ \text{for all }j\ge1\big]\ \le\ \prod_{j=1}^M\Pr\big[\mathrm{Bin}(k,p_j)\le dR_j\big].$$
In particular, for every span $W$ of $R$ stabilizer states, $\mathrm{dist}^2(\psi^{\otimes k},J_{k,d})\le\Pr[\mathrm{Bin}(k,\|P_W\psi\|^2)\le dR]$.

## Description

What it says. Low-rank approximations of $\psi$ with large capture force $\psi^{\otimes k}$ close to $J_{k,d}$. For Conjecture DD ([[S42202]]) this means DD at exponent $\epsilon$ forces $\mathrm{cap}_W(T^{\otimes n})\le(1+\eta)\dim W\cdot n^{-2-\epsilon}+O_\eta(\ell\ln n/k)$ for each fixed $\eta>0$ for every stabilizer span $W$ (Chernoff), which is the capture form of the goal at the same exponent ([[S0040]]). So decompositions refute DD only when they refute the rank bound; the other way DD can fail is a near-dependency among the blocks $s^{d+1}\cdot\mathrm{Sym}^{k-d-1}$, i.e. a small $\lambda_{k,d}$ in [[S42205]] (`01-witnesses.md`, 4.2, 4.4).

Proof (`01-witnesses.md`, 4.1). In an orthonormal basis containing the $u_j/\|u_j\|$, symmetric monomials $u^\alpha$ of different types are orthogonal and $\psi^{\otimes k}$ has weight $\binom k\alpha\prod_jp_j^{\alpha_j}$ on type $\alpha$. If $\alpha_j>dR_j$ for some $j\ge1$, then $u_j^{\alpha_j}\in J_{\alpha_j,d}$ by the pigeonhole of [[S42200]], and $J$ is closed under symmetric multiplication, so $u^\alpha\in J_{k,d}$. Projecting onto $J^\perp$ leaves at most the types with all $\alpha_j\le dR_j$. The product form is negative association of multinomial counts (Joag-Dev and Proschan, 1983) applied to the decreasing events $\{\alpha_j\le dR_j\}$. NORM-BASED.

## Evidence

`attacks/auto-S42202-dd-witnesses/01-witnesses.md`, Section 4.

## History

- 2026-12-02 created by agent E (pull request 24).
- 2026-12-02 refereed: Correct by two fresh-context referees (`02-referee-A.md`, `03-referee-B.md`). Both noted the Chernoff consequence in the Description needs $(1+\eta)$ and $O_\eta$; Description corrected.
