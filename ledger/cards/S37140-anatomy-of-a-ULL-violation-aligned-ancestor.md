---
id: S37140
aliases: [S37140]
kind: lemma
title: anatomy of a ULL violation - an empty annulus [r,Cr] within budget at a term u forces a member u' of the inner ball and a term w beyond Cr that meets A_u', is aligned with u' (sigma at most 2 rho + H_n) and is larger than u' by more than Cr - 5 rho - 2 H_n
status: proved
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S36780, S36820, S35820, S36660, S37020]
assumes: []
concludes: []
related: [S37024, S37025, S37022, S37141, S37142, S1125]
proofs: [attacks/round55-beyond-linear/20-referee-17.md]
referees: []
superseded_by:
tags: [W-state, product, Lagrangian-distance, aligned-ancestor, structure, NORM-BASED, second-layer]
lean:
statement_sha: 453caf4e02240301
---

## Statement

Setting and notation of S37020: $B$ a coordinate set, $\phi=0$ on $Y_B=\{x:|x_B|\ge2\}$, $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_u\ne0$ and no nonempty $N\subseteq T$ with $\sum_Nc_uu=0$; $\delta$, $d_u$, $\sigma_w(u)$, $e_w(u)$ of S36780; $\pi_u=\dim\pi_B(A_u)$; $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$; $H_n=\lfloor\Lambda(K)+\log_2n\rfloor+1$ with $\Lambda$ of S36660. Let $C\ge3$, $u\in T$ and a real $r\ge1$ with $\pi_u\ge Cr\,|B(u,Cr)|$ such that no $v\in T$ has $r\le\delta(u,v)\le Cr$. Let $\rho=\max\{\delta(u,w):w\in T,\ \delta(u,w)<r\}$ and $n=|B(u,\rho)|$. Then $T\ne B(u,\rho)$, and there are $u'\in B(u,\rho)$ and $w\in T$ with $\delta(u,w)>Cr$, $A_w\cap A_{u'}\ne\emptyset$, $\sigma_w(u')\le2\rho+H_n$, $d_w-d_{u'}>Cr-5\rho-2H_n$ and $e_w(u')>Cr-3\rho-H_n$.

## Description

The precise form of line 17's "exact failing lemma" for the conjecture ULL (S37024): an empty annulus within budget can only come from a far, much larger term that is aligned with some member of the inner ball (an aligned ancestor). Proof: every term outside $N=B(u,\rho)$ is beyond $Cr$; the budget of S37020(a), $\rho+(n-1)(2\rho+1)+2\le2rn-r+n+1\le Crn\le\pi_u$, holds for $C\ge3$. The proof of S37020(a) uses the empty annulus only through the far margin $\sigma_w(u')\ge2\rho+1+H_n$ for far $w$ meeting a member $u'$ (Lemma Q, S36820, on the faces; extension by the joint invariance space; zero-sum); so if the margin held for all such pairs, $\sum_Nc_ww=0$ would be a zero-sum. Hence some pair has $\sigma_w(u')\le2\rho+H_n$; then $\delta(u',w)\ge\delta(u,w)-\rho>Cr-\rho$, and S36780(c) ($\delta\le\sigma+e$, $e\le\sigma+d_w-d_{u'}$) gives both size bounds. If $T=N$ there is no far term and $T$ itself is a zero-sum. Since $\rho<r$: $d_w-d_{u'}>(C-5)r-2H_n$, so with $d_{u'}\ge d_u-\rho$ the centre has deficit $d_{\max}-d_u>(C-6)r-2H_n$; at $C=7$ this is the converse of the proved part of S37024. NORM-BASED through Lemma Q and S2303(2).

## Evidence

`attacks/round55-beyond-linear/20-referee-17.md`, Section 1.6 ("Anatomy of a violation").

## History

- 2026-11-23 created in round 55 by referee 20 (of line 17).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
