---
id: S4501
aliases: [S4501]
kind: theorem
title: Explicit Kerdock families of alternating matrices suffice in the real Walsh transfer with factor 3
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S2322, S4284, S4260]
assumes: []
concludes: []
related: [S3500, S4500, S0127, S0137]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T11.md]
superseded_by:
tags: [walsh-hadamard, full-support, transfer, kerdock, alternating, round39]
lean:
statement_sha: 0a2dce62a2cce50d
---

## Statement

Call a finite multiset $\mathcal K\subseteq\mathrm{Alt}_n(\mathbb F_2)$ alt-universal if $\Pr_{B\in\mathcal K}[Ba=b]=2^{1-n}$ for all $a\ne0$ and all $b\in a^\perp$. For even $n$ and odd $m=n-1$, in any $\mathbb F_2$-basis of $\mathbb F_{2^m}\times\mathbb F_2$, the $2^{n-1}$ forms
$$\beta_\lambda((x,\epsilon),(y,\delta))=\mathrm{Tr}(\lambda^2xy)+\mathrm{Tr}(\lambda x)\mathrm{Tr}(\lambda y)+\epsilon\mathrm{Tr}(\lambda y)+\delta\mathrm{Tr}(\lambda x),\quad\lambda\in\mathbb F_{2^m},$$
are alternating with pairwise invertible differences, hence alt-universal. For odd $n$ the deletion of the last row and column of such a family for $n+1$ is alt-universal. For every alt-universal $\mathcal K$, clauses 1, 2, 3 of S4284 hold with $\mathrm{Unif}(\mathrm{Alt}_n(\mathbb F_2))$ replaced by $\mathrm{Unif}(\mathcal K)$, and every nonzero $\psi$ has $\frac13\big(\min_{B\in\mathcal K}\chi_{\mathrm{fs}}(H_u^{\otimes n}D_B\psi)+1\big)\le\chi(\psi)$.

## Description

The real analogue of S4500: integer-valued $F_{B,k}$, at factor $3$, with $B$ in a set of size $2^{n-1}$ (even $n$) or $2^n$ (odd $n$) instead of $2^{\binom n2}$.

Proof. On the diagonal, $\mathrm{Tr}(\lambda^2x^2)+\mathrm{Tr}(\lambda x)^2=0$. In the radical of $\beta_\lambda+\beta_\mu$, testing on $(0,1)$ and on $(x,0)$ gives $y=c\nu^{-1}$ with $\nu=\lambda+\mu$, $c\in\mathbb F_2$; $c=1$ contradicts $\mathrm{Tr}(1)=1$ for $m$ odd. Then $B\mapsto Ba$ is injective into $a^\perp$ of size $2^{n-1}$. The proof of S4284 uses $\mathrm{Alt}_n$ only through the law of S3500.

The factor $3$ cannot be $1$: at $n=4$, $k=1$ every alternating $B$ gives $\mathrm{fs}=3$ against $\chi=2$ (S4507).

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 1 (Proposition 1.5, Theorem 1.6).

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T11.md`): Correct. Alternating diagonal, radical computation, truncation and all of S4284 clauses 1-3 rechecked with the law of $\mathcal K$; $n=1,2,3$ checked. `uses` needs S4260. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
