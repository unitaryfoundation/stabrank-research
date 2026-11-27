---
id: S3781
aliases: [S3781]
kind: lemma
title: Unnormalized Pauli image of a unit-entry stabilizer state over the ring Z[i] localized at 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0100]
assumes: []
concludes: []
related: [S2362, S3782, S2764]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md#thm-31, attacks/round35-repair/W2-A-note.md#sec-2]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [round35, stabilizer-states, pauli-annihilation, 2-adic]
lean:
statement_sha: f2361715f5a3c7ba
---

## Statement

Let $R$, $\varpi=1+i$, $v$ be as in S0100. Let $\phi=\tau\mathbf 1_A$ be a unit-entry stabilizer state on $\mathbb F_2^n$ with $A=x_0+U$, $\dim U=d$, $\tau$ a $\mu_4$-valued Clifford phase, and let $g=\pm i^{a\cdot u}X^aZ^u$ with $g^2=I$. Then $(I-g)\phi$ is zero or $\gamma\tilde\tau\mathbf 1_{\tilde A}$ with $\tilde\tau$ a $\mu_4$-valued Clifford phase on the affine flat $\tilde A$ and $\gamma\in\{1,\varpi,2\}$, as follows.

1. If $a\notin U$: $\gamma=1$, $\tilde A=A\sqcup(A+a)$, $\dim\tilde A=d+1$, and for every non-empty $J\subseteq\mathrm{supp}(a)$ and every $y_J$, $\dim(\tilde A\cap\{x_J=y_J\})\le\min(d,n-|J|)$.
2. If $a\in U$: there are $\zeta_0\in\mu_4$ and an affine form $\ell$ on $A$ with $g\phi=\zeta_0(-1)^\ell\phi$ on $A$. If $\ell$ is constant then $\zeta_0(-1)^\ell=\pm1$, and $(I-g)\phi$ is $0$ or $2\phi$. If $\ell$ is non-constant and $\zeta_0=\pm1$, then $\gamma=2$ and $\tilde A$ is a hyperplane of $A$. If $\ell$ is non-constant and $\zeta_0=\pm i$, then $\gamma=\varpi$ and $\tilde A=A$.

## Description

Successor of S2362 Part 1. What was wrong with the root: it re-sealed the route's theorem over $\mathbb Z[\zeta_8]$ with $\varpi=1-\zeta_8$, where $1+i$ has valuation $2$, so $\gamma=1+i$ (for $g=Y$) is not an associate of $\varpi$, and the support of branch (2a) was the wrong half-flat for $g=-Z_1$ (R01). This card is route 04 Theorem 3.1(1) in the route's ring, which is the ring of S0100.

In every case $v(c\gamma)\ge v(c)$ for $c\in\mathbb Q(i)$: an unnormalised Pauli projection adds no denominator. The restriction clause holds on every coordinate fibre, not only $y_J=0$. The note records why a constant ratio cannot be $\pm i$.

## Evidence

- `attacks/round31-argon/04-telescoping-block-elimination-dicke.md`, Theorem 3.1(1).
- `attacks/round35-repair/W2-A-note.md`, section 2.
- `attacks/round35-repair/referee-R01.md`, S2362.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2362(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Correct. All branches recomputed, including that $\tilde\tau$ is Clifford in branch 1 and at $\zeta_0=\pm i$, $\omega(x)\omega(x+a)=1$, and the fibre clause. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
