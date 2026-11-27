---
id: S37510
aliases: [S37510]
kind: lemma
title: Pauli translates see every term at level l or l+1 - a stabilizer state with the same Lagrangian as u has sigma_v within 1 of delta(u,v) - e_v(u) on every translate of V_u, and Lemma L holds at any stabilizer-state centre, term or not; together they give the closure on all translates
status: proved
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S36780, S36820, S35820, S36660]
assumes: []
concludes: []
related: [S37022, S37260, S37261, S37300, S37020]
proofs: [attacks/round56-milestone/08-referee-01a.md]
referees: []
superseded_by:
tags: [Lagrangian-distance, Pauli, translates, cleaning, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 30d747e2a406c522
---

## Statement

Let $u,v$ be stabilizer states on $n$ qubits, with supports $A_u=a_u+V_u$, $A_v=a_v+V_v$, and let $\delta$, $\sigma_v(\cdot)$, $I_v(\cdot)$, $e_v(\cdot)$ and $L_{(\cdot)}$ be as in S36780. Put $\ell_v=\delta(u,v)-e_v(u)$.
(a) If $u'$ is a stabilizer state with $L_{u'}=L_u$ and $A_{u'}\cap A_v\ne\emptyset$, then $V_{u'}=V_u$ and $\ell_v\le\sigma_v(u')\le\ell_v+1$. Every translate of $V_u$ is the support of some stabilizer state $u'$ with $L_{u'}=L_u$.
(b) Let $B$ be a coordinate set, $\phi:\mathbb F_2^n\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, $\phi=\sum_{w\in T}c_ww$ with $T$ a set of $K$ stabilizer states, and $H_K=\lfloor\Lambda(K)+\log_2K\rfloor+1$ with $\Lambda$ of S36660. Let $u_0$ be any stabilizer state on $n$ qubits (not necessarily in $T$), $T_{u_0}=\{w\in T:A_w\cap A_{u_0}\ne\emptyset\}$, $\tau\ge0$ an integer, and $T_{u_0}(\tau)=\{w\in T_{u_0}:\sigma_w(u_0)\le\tau\}$. If no $w\in T_{u_0}$ has $\tau<\sigma_w(u_0)<\tau+H_K$, and $\mathrm{codim}_{V_{u_0}}\bigcap_{w\in T_{u_0}(\tau)}I_w(u_0)\le\dim\pi_B(V_{u_0})-2$, then $\sum_{w\in T_{u_0}(\tau)}c_ww$ vanishes on $A_{u_0}$.

## Description

Referee A's re-derivation of the closure on all translates (S37260(a), Lemma GF of round 56, line 01). (a): the "virtual centres" of Lemma GF are exactly the Pauli translates of $u$: a state with the same Lagrangian has the same direction space, so the same $e_v$, and the same $\delta$ to every $v$; S36780(c) ($\sigma+e-1\le\delta\le\sigma+e$) then pins $\sigma_v$ to $\delta-e$ or $\delta-e+1$ on every translate at once. By S37260(b), $\ell_v=\dim V_u-\dim\mathrm{rad}((\beta_v-\beta_u)|_{V_u\cap V_v})$. (b): the proof of Lemma L(a) (S37022) never uses that the centre is a term: Lemma Q (S36820) on each face $A_{u_0}\cap\{x_a=x_b=1\}$ with at most $K$ near and $K$ far pieces, then the extension by the joint invariance space (block projection $\ge2$, so every coset meets the weight-$\ge2$ set). Corollary: for a translate $F$ of $V_u$, (b) at the Pauli translate supported on $F$ with level $\tau+1$, whose near and far sets are $\{\ell_v\le\tau\}$ and $\{\ell_v\ge\tau+H_K+1\}$ by (a), gives S37260(a) on $F$; translates partition $\mathbb F_2^n$. This explains why the margin of S37020 (ratio 6, from re-centring at ball members) becomes additive: no member is ever visited, and every level is computed exactly against a Pauli translate of the centre rather than bounded through the triangle inequality and the dimension excess. NORM-BASED through Lemma Q and S2303(2). Hand checks: $u=\mathbf 1_{\{x_2=0\}}$, $v=i^{x_1}$ gives $\ell=1$ on both translates, $\delta=2$, $e=1$; $v=\mathbf 1$ gives $\ell=0$, $e=1$, $\delta=1$ (an aligned ancestor sits at level $0$).

## Evidence

`attacks/round56-milestone/08-referee-01a.md`, Section 1.8 (proof of (a), (b) and the corollary), Section 1.1 (second derivation and hand checks), Sections 1.2-1.3 (constants of Lemma Q, extension).

## History

- 2026-11-23 created in round 56 by referee A of line 01 (file 08).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
