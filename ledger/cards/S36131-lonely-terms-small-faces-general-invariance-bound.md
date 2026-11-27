---
id: S36131
aliases: [S36131]
kind: theorem
title: lonely terms have small vanishing faces (NORM-BASED) - if all ratio invariances of a term have dimension at most r, faces of codimension c where the target vanishes have dimension at most 12 sqrt(s log2 2s), s = 2^(c+r+1)(K-1); block-product and Dicke-layer forms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S2303, S34250]
assumes: []
concludes: []
related: [S35820, S35822, S36130, S36132]
proofs: [attacks/round54-second-layer/11-higher-layers.md]
referees: [attacks/round54-second-layer/13-referee-11.md]
superseded_by:
tags: [uncertainty, NORM-BASED, Fourier, cancellation, structure, third-layer]
lean:
statement_sha: e37e27197449f72b
---

## Statement

Let $\phi=\sum_{u\in T}c_uu$ with $T$ a set of $K$ pairwise non-proportional stabilizer states and all $c_u\ne0$; for $t,u\in T$ let $A_t$ be the support of $t$, $F_{tu}=A_t\cap A_u$ and $\mathrm{Inv}_{tu}=\{v:(u/t)(y+v)=(u/t)(y)\ \forall y\in F_{tu}\}$. Let $t\in T$, $r\ge0$, with $\dim\mathrm{Inv}_{tu}\le r$ for every $u\ne t$ with $F_{tu}\ne\emptyset$, and let $W\subseteq A_t$ be a nonempty subflat of codimension $c$ in $A_t$ with $\phi|_W\equiv0$. Then $K\ge2$ and $\dim W\le12\sqrt{s\log_2(2s)}$ with $s=2^{c+r+1}(K-1)$. Consequently: (a) if $\phi=W_{a_1}\otimes\cdots\otimes W_{a_k}$ and $\mathrm{Inv}_{tu}=0$ for all $u\ne t$ with $F_{tu}\ne\emptyset$, then $\dim A_t\le\max\big(k,\,2+12\sqrt{8K\log_2(16K)}\big)$; (b) if $\phi=\delta_{n,k}$, $k\ge2$, and no $u\ne t$ shares with $t$ a signed Pauli of $X$-weight $\ge k+1$, then $\dim A_t\le\max\big(k,\,k+1+12\sqrt{2^{3k}K\log_2(2^{3k+1}K)}\big)$.

## Description

NORM-BASED (through [[S2303]](2)). The proof of [[S35822]] with the invariance bound as a parameter: divide the vanishing identity on $W$ by $t$; each piece $(u/t)\mathbf 1_{A_u\cap W}$ has invariances of dimension $\le r+c$ and radical $\le r+c+1$ on $A_u\cap W$; its Walsh transform on $W$ is a stabilizer function of support codimension $\le r+c+1$, i.e. at most $2^{r+c+1}$ full-support $\mathbb Z_4$-quadratic phases ([[S35820]], reproved in the route file); so $\delta_0$ on $W$ has at most $s$ such phases and S2303(2) bounds $\dim W$. Faces: (a) two information coordinates in one block fixed to $1$ ($c=2$, needs $\dim A_t\ge k+1$); (b) $k+1$ information coordinates fixed to $1$ ($c=k+1$), and a subspace whose vectors all have weight $\le k$ has dimension $\le2k-2$, so $r=2k-2$.

In optimal decompositions of W products the hypothesis of (a) is "no partner" in the sense of [[S36130]](c), which is what [[S36132]] uses. At $k=2$, (b) is the $\delta_{n,2}$ bound of S35822; and since in optimal decompositions of $W_a\otimes W_b$ every pair with $\mathrm{Inv}\ne0$ already gives a move ([[S36130]](c)), the lonely threshold there drops from S35822's $s=32(K-1)$ to $s=8(K-1)$. Sharp in form: inverting the transform of a full-support decomposition of $\delta_0$ gives lonely terms (referee 07 of line 02, test (iv)).

## Evidence

`attacks/round54-second-layer/11-higher-layers.md`, Sections 1.2 (Lemma B) and 1.3 (Lemma C).

## History

- 2026-11-22 created in round 54 by line 11.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/13-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
