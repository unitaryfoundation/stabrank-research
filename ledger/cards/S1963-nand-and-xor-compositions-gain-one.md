---
id: S1963
aliases: [S1963]
kind: theorem
title: NAND- and XOR-type two-block compositions - chi(1 - u (x) v) >= chi(1 - u) + 1; chi(XOR(g, g)) >= max(chi g, chi g^c) + 1 unless chi(1 - 2g) = max - 1
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373, S1962]
related: [S1961, S1964, S1486]
proofs: [attacks/round30-structure/18-block-composition.md]
referees: [attacks/round36-referee/referee-N109.md]
superseded_by:
tags: [composition, lower-bound, round30]
statement_sha: 92fc4af788e7d7ab
---

## Statement

(a) Let $u,v$ be $0/1$ vectors with $u\ne0,\mathbf 1$ and $\mathrm{supp}\,v$ not an affine flat. Then $\chi(\mathbf 1-u\otimes v)\ge\chi(\mathbf 1-u)+1$.
(b) Let $g:\mathbb F_2^m\to\{0,1\}$ with $\mathrm{supp}\,g$ and $\mathrm{supp}(\mathbf 1-g)$ both not affine flats, $h=\mathbf 1-2g$, $R=\max(\chi(g),\chi(\mathbf 1-g))$, and $t(x,y)=g(x)+g(y)+c\bmod2$ on $2m$ qubits ($c\in\{0,1\}$). Then $\chi(t)\ge R$, and $\chi(t)=R$ implies $\chi(h)=R-1$. The case $\chi(t)=R$ occurs: $g=\mathbf 1_{\{q=1\}}$ for a polynomial $q$ of degree $2$ neither of whose level sets is a flat (e.g. $q=x_1x_2+x_1x_3+x_2x_3$, $g=\mathrm{maj}_3$) gives $\chi(t)=2=R$.

## Description

Proof (route 18, Theorem 4.6), both parts through [[S1962]]. (a) The slices of $t=\mathbf 1-u\otimes v$ along $v$'s qubits are $p=\mathbf 1-u$ on $\mathrm{supp}\,v$ and $\mathbf 1$ off it. If $\chi(t)=\chi(p)=r$, choose $a,b,c\in\mathrm{supp}\,v$ with $d=a+b+c\notin\mathrm{supp}\,v$; S1962 gives $A+B=\mathbf 1-u$, $A-B=\mathbf 1$, so $u=-2B$ and $\mathbf 1-u/2=A$, whence $r\ge\chi(u)+\chi(\mathbf 1-u/2)\ge\chi(u)+2$ (the vector $\mathbf 1-u/2$ has entries of moduli $1$ and $\frac12$, not a stabilizer multiple), against $r=\chi(\mathbf 1-u)\le\chi(u)+1$. (b) The slices of $t$ along the second block are $g$ and $\mathbf 1-g$, each on a non-flat set; if $\chi(t)=R=\chi(G)$, $G\in\{g,\mathbf 1-g\}$, S1962 at three points with slice $G$ and a fourth with slice $\mathbf 1-G$ gives $A=\frac12\mathbf 1$, $B=\pm\frac12h$, so $R\ge1+\chi(h)$, while always $\chi(h)\ge R-1$. Example: $h=(-1)^q$ is a stabilizer state, $t=\frac12(\mathbf 1\mp h\otimes h)$ has two terms. Composition consequences in [[S1964]].

## Evidence

`attacks/round30-structure/18-block-composition.md` Theorem 4.6. Exact data agreeing with (a), (b) and their sharpness: route 18 table ([[S1965]]).

## History

- 2026-10-10 created in round 30 by route 18.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N109.md`): Correct. (a), (b) and the degree-2 equality family re-derived. Requires reading the empty set as a flat, the convention of S1961's Description. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
