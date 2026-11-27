---
id: S39753
aliases: [S39753]
kind: proposition
title: shape versus AND certificates - on every decomposition of W_m (x) Psi the survival-weighted and the full marginal Q-prices agree within 2m, and the FSW certificate F_1/(2 mu_Q) lies between C_A/(2m) and (m+1) C_A, C_A the AND certificate of S39443
status: proved
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39443, S39522, S39750]
assumes: []
concludes: []
related: [S39601, S39600, S39526, S39751, S39660, S39602, S39752, S39661, S4483, S4484]
proofs: [attacks/round60-skeleton-uncertainty/11-referee-06-cards.md]
referees: []
superseded_by:
tags: [full-support, W-state, AND, price, direct-sum, round60]
lean:
statement_sha: a0422be4b4ad1da6
---

## Statement

Let $m\ge3$, $\Psi\ne0$, and $T$ a decomposition of $W_m\otimes\Psi$ into stabilizer states whose marginals $P_t$ on the $W$ block lie in the odd coset $O$; let $c_t$ be the codimension of $P_t$ in $O$, $\sigma_t$ the price of [[S39443]], $Q(c)=\mathrm{fs}(|0^c\rangle)$, $F_1(m)=\mathrm{ph}_O(W_m|_O)$ (as in [[S39522]]), $\mu_\sigma=\frac1{|T|}\sum_t\sigma_t$, $\mu_Q=\frac1{|T|}\sum_tQ(c_t)$, $C_A=Q(m-2)/(2\mu_\sigma)$ and $C_F=F_1(m)/(2\mu_Q)$. Then (a) $\mu_\sigma\le\mu_Q\le2m\,\mu_\sigma$; (b) $|T|\ge\max\{C_A,C_F\}$; (c) $\frac1{2m}C_A\le C_F\le(m+1)\,C_A$.

## Description

Proof.
- (a) Left: $\sigma_t\le p_tQ(c_t)$ (S39443). Right: $P_t$ is a nonempty set of nonzero strings, so some unit slice $\Gamma_u=\{x\in O:x_u=1\}$ meets it and $p_t\ge\frac1m$. A surviving slice cuts $P_t$ at most by a hyperplane, so its codimension in $\Gamma_u$ is $c_t-1$ or $c_t$, and $Q(c-1)\ge\frac12Q(c)$ (submultiplicativity, $Q(1)=2$). Hence $\sigma_t\ge Q(c_t)/(2m)$; if $c_t=0$ then $\sigma_t=1$.
- (b) $C_A$ is S39443; $C_F$ is [[S39750]] in its $O$-form.
- (c) $Q(m-2)\le F_1(m)\le2\lceil m/2\rceil Q(m-2)\le(m+1)Q(m-2)$ (S39522 at $J=1$). Then $C_F\le(m+1)Q(m-2)/(2\mu_Q)\le(m+1)C_A$ by $\mu_\sigma\le\mu_Q$, and $C_A\le2m\,Q(m-2)/(2\mu_Q)\le2m\,C_F$ by $\mu_Q\le2m\mu_\sigma$. $\square$

Meaning. Slicing to one unit (S39443) turns the W block into the AND point $\delta_{e_u}$ on $m-2$ bits and gains the survival discount $p_t\ge\frac1m$; not slicing (S39750) keeps the W shape, worth the gain $G(m)=\mathrm{fs}(W_m)/Q(m-1)\le\lfloor m/2\rfloor+2$ ([[S39601]]). On every decomposition the two certificates differ by at most one power of $m$. One power of $m$ exceeds the $m^\epsilon$ the goal needs, so the shape route is not void: if $Q$ is quadratic and $G(m)=\Theta(m)$, FSW holds with exponent close to $1$ while QUP fails. But it can never be worth more than that factor.

Consequences for the stall compressions (implications between open cards, by (a) termwise; not carded as reductions): [[S39602]] implies [[S39751]] at every $a>0$; S39751 at $a$ implies [[S39660]] at $a$; S39660 at $a$ implies S39751 at every $a'>a+1$.

Context. $G$ is the creation ratio $\rho_1$ of S39522 up to a factor 2 ($\frac12\rho_1\le G\le2\rho_1$), i.e. Question [[S39526]] at $J=1$. [[S4484]] at $k=1$ allows every $G\le\lceil m/2\rceil$. Known values: $G(4)=1$, $\rho_1(3)=\rho_1(4)=1$.

## Evidence

`attacks/round60-skeleton-uncertainty/11-referee-06-cards.md` §2.2, §2.3.

## History

- 2026-11-23 created in round 60 by referee 11 (of referee 06's cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
