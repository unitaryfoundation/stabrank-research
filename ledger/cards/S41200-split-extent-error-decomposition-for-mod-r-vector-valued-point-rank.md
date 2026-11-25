---
id: S41200
aliases: [S41200]
kind: theorem
title: split extent-error code-merging decomposition for mod-r vector-valued point-rank (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S40920]
assumes: []
concludes: []
related: [S2301, S2305, S40926, S41081, S41201, S41202, S41204]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md]
referees: [attacks/round62-dicke-beyond-32-25/24-referee-21.md]
superseded_by:
tags: [point-rank, code-merging, extent, entangled-terms, lower-bound, NORM-BASED, round62]
lean:
statement_sha: 77f2b369ca02f9c3
---

## Statement

Let $F,R$ be disjoint finite qubit sets ($|F|=w\ge 1$, $|R|=n_R\ge 0$), $r\ge 0$ and $M\ge 0$ integers with $K:=r+M\ge 2$, $1\le d\le w$, and suppose
$$|0^w\rangle_F\otimes|\Psi\rangle_R\ =\ \sum_{j=1}^r a_j\,|s_j\rangle\ +\ \sum_{t\in S_F}c_t\,|t\rangle$$
where $s_1,\dots,s_r$ and all $t\in S_F$ ($|S_F|=M$) are (arbitrarily entangled) normalized stabilizer states on $F\cup R$ satisfying $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$. For every integer $q_0\in[2,K]$ satisfying
$$d\ \ge\ \big\lfloor(4q_0-6)\log_2(2K)\big\rfloor+1+2\left\lfloor\frac{K}{q_0}\right\rfloor,$$
there exists a decomposition $|\Psi\rangle_R=|\alpha\rangle_R+|\beta\rangle_R$ on $R$ such that:
1. $\Lambda_S(|\alpha\rangle_R)^2\ \le\ (2K)^{4q_0-6}\big(2^{\lfloor r/q_0\rfloor+1}-1\big)\|\Psi\|_2^2$ (with $|\alpha\rangle_R=0$ if $r=0$);
2. $\||\beta\rangle_R\|_2^2\ \le\ (2K)^{2q_0-3}\,2^{2\lfloor K/q_0\rfloor-d}\,\|\Psi\|_2^2$;
3. if $r<q_0$, then moreover $\chi(|\alpha\rangle_R)\le r$.

## Description

Master code-merging engine for Mod-$r$ Vector-Valued Point-Rank, completely bypassing the $\mathbb R^3$ cancellation obstruction of [[S41081]](b) by merging all $K=r+M$ terms $S_{\mathrm{mid}}\sqcup S_F$ together at threshold $(2K)^{-1}$ ([[S2300]](3)) rather than setting $S_{\mathrm{mid}}$ aside.

Proof idea: strong induction on $K'=r'+M'\le K$ with invariant $d'\ge\lfloor\log_2 D\rfloor+1+2\lfloor K'/q_0\rfloor$, $D:=(2K)^{4q_0-6}$.
- **Terminal case (all clusters $<q_0$, pairwise overlaps $<(2K')^{-1}$):** $\sum_\ell\|v_\ell\|_2^2\le 2\|\Psi'\|_2^2$. Pure-$S_{\mathrm{mid}}$ clusters ($I_\ell\subseteq S'_{\mathrm{mid}}$) sum at $x=0^{w'}$ to $|\alpha'\rangle_R$ with exact stabilizer rank $\chi(|\alpha'\rangle_R)\le r'$ and $\Lambda_S(|\alpha'\rangle_R)^2\le (2K)^{2q_0-3}\|\Psi'\|_2^2\le D\|\Psi'\|_2^2$; every fat-containing cluster ($I_\ell\cap S'_F\ne\emptyset$) has $\dim\pi_{F'}(X(H_{\mathcal C_\ell}))\ge d'-\log_2 d_\ell$, forcing $\|v_\ell(0^{w'},\cdot)\|_2^2\le d_\ell 2^{-d'}\|v_\ell\|_2^2$ and hence $\||\beta'\rangle_R\|_2^2\le(2K)^{2q_0-3}2^{-d'}\|\Psi'\|_2^2$.
- **Cluster $I$ of size $q\ge q_0$ inside code $\mathcal C$ ($\dim\mathcal C\le D$) with $\dim\pi_{F'}(X(H_{\mathcal C}))\ge 1$** (automatic whenever $I\cap S'_F\ne\emptyset$): pick a single signed Hermitian $g\in H_{\mathcal C}$ with $u=X_{F'}(g)\ne 0^{w'}$, apply $Q_g=\frac{I-g}{2}$, and restrict $F'$ to a linear hyperplane missing $u$ (as in [[S40920]](a)). This preserves $|\Psi'\rangle_R$ identically with zero branching, drops $K'$ by $\ge q_0$, drops $d'$ by $\le 2$, and keeps $2\lfloor K''/q_0\rfloor-d''\le 2\lfloor K'/q_0\rfloor-d'$.
- **Cluster $I$ of size $q\ge q_0$ with $\dim\pi_{F'}(X(H_{\mathcal C}))=0$:** necessarily $I\subseteq S'_{\mathrm{mid}}$ (so $r'\ge q_0$, never occurring when $r<q_0$!). Every $g\in H_{\mathcal C}$ has $g=Z_{F'}^{z_g}\otimes Q_g^R$. Either $-I_R$ occurs (giving single-step elimination with $|\Psi'\rangle_R$ unchanged), or $\{Q_g^R\}$ defines a stabilizer code $\mathcal C_0$ on $R$ of dimension $\le D$ with $|\Psi'\rangle_R=P_{\mathcal C_0}|\Psi'\rangle_R+2\mathbb E_{g\in H_{\mathcal C}}[\frac{I_R-Q_g^R}{2}|\Psi'\rangle_R]$; each child has $r''\le r'-q_0$, $K''\le K'-q_0$, $d''=d'-1$, preserving exact recurrences $1+2(2^{m_r}-1)=2^{m_r+1}-1$ and $1+2(\lfloor K'/q_0\rfloor-1)-(d'-1)=2\lfloor K'/q_0\rfloor-d'$.

NORM-BASED via [[S2300]] (stabilizer extent / code merging). Feeds directly into [[S41201]] and [[S41202]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.1 (Theorem 1.1).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
