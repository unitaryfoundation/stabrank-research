---
id: S37782
aliases: [S37782]
kind: proposition
title: caps of single-block move descents - closure clusters with UC threshold K^lambda stop at m^(2/(1+lambda)) (m^(4/3) at lambda = 1/2); moves certified by the spanning-tree lemma stop at O(k m^2) at every layer
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37700, S37381, S37384, S35821]
assumes: []
concludes: []
related: [S37781, S37385, S0622, S36660, S37783]
proofs: [attacks/round57-layer-three/04-layer-three-adversary.md]
referees: [attacks/round57-layer-three/09-referee-04.md]
superseded_by:
tags: [barrier, cap, descent, cluster, W-state, third-layer]
lean:
statement_sha: c8418cdaa5033df2
---

## Statement

Let $R\ge1$, $m\ge2$, $\lambda\in(0,1]$ and $H(K)\ge K^\lambda$ for all $K$.
(a) The profile $K_c=R+2cm^{\alpha}$, $\pi_c=\max(c-1,0)$ ($0\le c\le m$), $\alpha=\frac{1-\lambda}{1+\lambda}$, satisfies $\pi_c\le c-1$, $K_c\ge R$, $\pi_c\ge cR/K_c-1$ and $K_c-K_{c-2}\ge1+(\pi_c-1)/H(K_c)$ for all $2\le c\le m$, and $K_m=R+2m^{2/(1+\lambda)}$.
(b) If a set $N$ of terms is certified by [[S37381]] at a term $u$ (that is, $\pi_u-\mathrm{MST}(Y)-|N|\ge2$), then $|N|\le\pi_u-2$; with $\pi_u\le c$ the move of [[S35821]] / [[S37780]](a) at stage $c$ gains at most $c$ terms, and a descent of one block from size $m$ gains at most $(m+2)^2/4$ in total.

## Description

(a) says that the inequalities used by the closure descent ([[S37780]], [[S37385]], [[S37781]]): block reach, cluster gain $\approx\pi/H$, and the move, are jointly satisfiable with $K_m=R+2m^{2/(1+\lambda)}$, where $R$ is the slice rank. So no derivation from them proves more than $R+2m^{2/(1+\lambda)}$; with $\Lambda(K)\ge\sqrt K$ ([[S36660]]) this is $R+2m^{4/3}$, the limit of the exponents $\beta_k\uparrow\frac43$ of [[S37781]]. A local UC (threshold $K^{o(1)}$) only moves the cap to $m^{2-o(1)}$.
(b) is exact form of the coordinator's ceiling (ii) of round 57: clusters certified by the codimension budget have at most $\pi\le m$ elements, so every Pauli-move descent whose fixed sets are certified that way proves at most $\Gamma_{k-1}(m)+\frac k4(m+2)^2$ for $\chi(W_m^{\otimes k})$, i.e. $O(n^2)$ for $\chi(D^n_k)$ through W-products. Reaching [[S0622]] by moves needs projectors fixing (or dropping) far more than $\pi_u$ terms, which product decompositions have and spread decompositions ([[S37783]]) do not.

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 1.3 (Proposition C).

## History

- 2026-11-23 created in round 57 by line 04 (third-layer adversary).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/09-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
