---
id: S38093
aliases: [S38093]
kind: proposition
title: triangle accounting - for psi = (U+V)/2 with ranks (p,n,j) of U, V, (U-V)/2 the pairwise sums are at least chi(psi); one level of junk sharing gains at most 3/4 at layer 2 and 5/8 at layer 3; junk-free optimal splits of W_m gain nothing
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0317, S38090]
assumes: []
concludes: []
related: [S0339, S0372, S0319, S38095, S37942]
proofs: [attacks/round57-layer-three/13-beating-products.md]
referees: [attacks/round57-layer-three/17-referee-13.md]
superseded_by:
tags: [W-state, third-layer, upper-bound, junk, product, barrier]
lean:
statement_sha: 77c6131420023795
---

## Statement

Let $\psi$ be a vector with $f=\chi(\psi)$, let $U,V$ be vectors with $\psi=\frac12(U+V)$, $\eta=\frac12(U-V)$, and $(p,n,j)=(\chi(U),\chi(V),\chi(\eta))$. Then:
(a) $p+n\ge f$, $p+j\ge f$, $n+j\ge f$;
(b) $\chi(\psi^{\otimes2})\le C_2:=p^2+n^2+j^2$ and $\chi(\psi^{\otimes3})\le C_3:=\min(p^3+3pn^2,\,3p^2n+n^3)+j^3$, and under (a) $C_2\ge\frac34f^2$ and $C_3\ge\frac58f^3$, with equality only at $p=n=j=\frac f2$;
(c) for even $m$ and $\psi=W_m$: if $\chi(W_m\otimes W_m)\ge\frac{m^2}4$ then $p^2+n^2+j^2\ge\frac{m^2}4$; if $\chi(W_m^{\otimes3})\ge\frac{m^3}8$ then both forms in $C_3$ are $\ge\frac{m^3}8$; conversely $p=n=\frac m4$ and $j<2^{-1/3}\frac m2$ give $\chi(W_m^{\otimes3})<\frac{m^3}8$;
(d) if $\psi=W_m$ with $m$ even, $p+n=\frac m2$, and $U$ and $V$ are combinations of $p$, resp. $n$, stabilizer states supported in the weight-one strings, then $j\ge\frac m2$.

## Description

Accounting for the only known way of beating product decompositions of W products, the junk sharing of [[S38090]]. (a) is subadditivity applied to $\psi=\frac12(U+V)=U-\eta=V+\eta$. (b) The parity code (and its odd coset) of [[S38090]] at $k=2,3$ with product sub-decompositions; the lower bounds are elementary optimisation under (a) ($x^2+y^2\ge\frac12(x+y)^2$ for $C_2$; a monotone case analysis for $C_3$). So one level of the mechanism gains at most a constant factor; polynomial gains would need nested triangles at $\Omega(\log m)$ scales, and even balanced nesting at every scale would only give exponents $\log_23$ (layer 2) and $\log_25\approx2.32$ (layer 3) (heuristic, file 1.3 reading 4). (c) For $W_4$, [[S0372]] ($\gamma(4,4)=4$) forces $j=2$ when $p=n=1$. For $W_3$ the triangle $(u,v,e)$ has $(p,n,j)=(1,1,1)$ with $f=2$; $W_5$ has a triangle of ranks $(1,2,2)$ through its $W_3$ piece, giving $\chi(W_5^{\otimes3})\le21$. (d) Junk-free optimal decompositions of $W_m$ ($m$ even) are pairings, and then $\eta$ is a $\pm1$-weighted W state, of rank $\frac m2$ by [[S0317]]; a cheap triangle needs junk and double coverage of most unit vectors. The known beating decompositions are tensor products of decompositions, so their third-block factors are shared by $\Theta(m^2)$ terms (relevant to ESM, [[S37942]]).

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Section 1.3 (Proposition 2 and readings).

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/17-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
