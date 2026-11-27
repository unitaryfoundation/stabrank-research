---
id: S0711
aliases: [S0711]
kind: theorem
title: relaxed glue lemma, and Rel(c,C,theta) gives a polynomial enlargement with r <= C' M^theta (or C log M)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0701, S0710]
assumes: []
concludes: []
related: [S0706, S0741, S0746]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [lattice, enlargement, relaxed, halving, recursion]
lean:
statement_sha: d8239426dddb5807
---

## Statement

(1) If $V\subseteq W_1+W_2+E$ (all stabilizer-spanned) with $\varpi^gL_V\subseteq L_{W_1}+L_{W_2}+L_S(E)$ and $V'_i\supseteq W_i$, then $r(V,V'_1+V'_2+E)\le g+\max(r(W_1,V'_1),r(W_2,V'_2))$. (2) Assume $\mathrm{Rel}(c,C,\theta)$ ([[S0710]]) and let $\lambda=1/(1-c)$. Then there are $C_1,\beta$ depending only on $c,C$ such that every stabilizer-spanned $V$ of dimension $M$ lies in a stabilizer-spanned $V'$ with $\dim V'\le C_1M^\beta$ and $r(V,V')\le C(1+\log_\lambda M)$ if $\theta=0$, resp. $\le\frac{C}{1-(1-c)^\theta}M^\theta$ if $\theta>0$.

## Description

(1) $\varpi^{g+e}L_V\subseteq\varpi^e(L_{W_1}+L_{W_2})+L_S(E)\subseteq L_S(V'_1+V'_2+E)$. (2) Induction on $M$ with (1); the depth recursion is that of [[S0706]], and the dimension satisfies $D(M)\le2D((1-c)M)+CM^C$, solved by $D=C_1M^\beta$ for $\beta>\max(C,\log_\lambda2)$ and $C_1\ge C/(1-2(1-c)^\beta)$. Point: there are only $O(\log M)$ halving levels, so a polynomial number of extra states per step compounds to a polynomial. The case $W_1\oplus W_2=V$, $E=0$, $V'_i=W_i$ of (1) is the glue lemma [[S0701]].

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Lemma 9.1, Theorem 9.3.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 6): (1) re-derived ($V\subseteq V'_1+V'_2+E$, $L_S$ of a sum contains the sum); (2) strong induction, glue $\lfloor CM^\theta\rfloor$, dimension recursion solved by any $\beta>\max(C,\log_\lambda2)$ and $C_1\ge C/(1-2(1-c)^\beta)$, base cases $\dim\le1$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
