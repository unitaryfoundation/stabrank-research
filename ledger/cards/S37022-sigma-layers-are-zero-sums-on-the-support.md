---
id: S37022
aliases: [S37022]
kind: lemma
title: sigma-layers are zero-sums on the support - at any term, the terms meeting its support grouped between invariance-codimension gaps of size H_K within the block-projection budget sum to zero there; no layer is a single term; layer-closed sets do not exist
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S36780, S36820, S35820, S36660]
assumes: []
concludes: []
related: [S36821, S36473, S36474, S36863, S37020, S37024]
proofs: [attacks/round55-beyond-linear/17-polynomial-closure.md]
referees: [attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md]
superseded_by:
tags: [W-state, product, padding, cleaning, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: dacae9732c12d075
---

## Statement

Setting of S37020: $\phi=0$ on $\{|x_B|\ge2\}$, $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with nonzero coefficients; notation $\sigma_w(u)$, $I_w(u)$ of S36780, $\pi_u=\dim\pi_B(A_u)$, $H_K=\lfloor\Lambda(K)+\log_2K\rfloor+1$. Fix $u\in T$ with $\pi_u\ge2$, let $T_u=\{w\in T:A_w\cap A_u\ne\emptyset\}$ and $T_u(\tau)=\{w\in T_u:\sigma_w(u)\le\tau\}$. Call $\tau\ge0$ admissible if no $w\in T_u$ has $\tau<\sigma_w(u)<\tau+H_K$ and $\mathrm{codim}_{V_u}\bigcap_{w\in T_u(\tau)}I_w(u)\le\pi_u-2$.
(a) If $\tau$ is admissible, then $\sum_{w\in T_u(\tau)}c_ww$ vanishes on $A_u$.
(b) If $\tau<\tau'$ are admissible, then $\sum\{c_ww:w\in T_u,\ \tau<\sigma_w(u)\le\tau'\}$ vanishes on $A_u$; in particular this set is not a single term.
(c) If $N\subseteq T$ is nonempty and for every $u\in N$: $\pi_u\ge2$ and $N\cap T_u$ is a union of sets of the forms in (a), (b) at admissible levels, then $\sum_{w\in N}c_ww=0$.

## Description

Lemma Q (S36820) on every face $A_u\cap\{x_a=x_b=1\}$, $a\ne b\in B$, with the aligned side $\sum_{T_u(\tau)}c_wg_w(u)$ (at most $K$ pieces of codimension $\le\tau$) and the far side the pieces with $\sigma_w(u)\ge\tau+H_K$; then the budget extends the vanishing from the weight-$\ge2$ set to $A_u$ (every coset of the joint invariance space projects onto a flat of dimension $\ge2$ in $\mathbb F_2^B$). No top-ness is needed: unalignment is read off $\sigma_w(u)$ directly. (a) at the first admissible level is Theorem P(B) of line 11 (S36821) at an arbitrary term: every term with large block projection and a gap within budget is padded by its first layer. (c) is the most general closure that Lemma Q supports; balls with an empty annulus of ratio 6 (S37020) are a special case, and in a zero-sum free decomposition no such $N$ exists.

## Evidence

`attacks/round55-beyond-linear/17-polynomial-closure.md`, Section 1.3 (Lemma L).

## History

- 2026-11-22 created in round 55 by line 17.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
