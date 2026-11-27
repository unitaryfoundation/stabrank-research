---
id: S37260
aliases: [S37260]
kind: lemma
title: closure on all translates of a term - levels relative to the parallel translates of V_u are translation-invariant, so a level gap within the block-projection budget makes the aligned set a global zero-sum; in zero-sum free decompositions the levels are H_K-dense, and delta = level + e
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S36780, S36820, S35820, S36660]
assumes: []
concludes: []
related: [S37022, S37020, S37140, S37261, S37262, S37300, S1125]
proofs: [attacks/round56-milestone/01-ull-window.md]
referees: [attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md]
superseded_by:
tags: [W-state, product, cleaning, uncertainty-principle, Lagrangian-distance, translates, NORM-BASED, second-layer]
lean:
statement_sha: d632768c0fd7847b
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^n\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $\phi=\sum_{v\in T}c_vv$ with $T$ a set of $K$ stabilizer states $v=\kappa_v\,i^{Q_v}\mathbf 1_{A_v}$, $A_v=a_v+V_v$, $Q_v$ a $\mathbb Z_4$-valued quadratic function with associated symmetric $\mathbb F_2$-bilinear form $\beta_v$ on $V_v$ ($Q_v(x+y)=Q_v(x)+Q_v(y)+2\beta_v(x,y)$ in the usual sense). Fix $u\in T$, put $p=\dim\pi_B(V_u)$, $H_K=\lfloor\Lambda(K)+\log_2K\rfloor+1$ with $\Lambda$ of S36660, and for $v\in T$ let $R_v$ be the radical of $(\beta_v-\beta_u)$ restricted to $V_v\cap V_u$ and $\ell_v=\dim V_u-\dim R_v$. Let $\delta$ be the Lagrangian distance of S36780 and $e_v(u)=\dim(V_u+V_v)-\dim V_u$.
(a) If $\tau\ge0$ is an integer such that no $v\in T$ has $\tau<\ell_v<\tau+H_K+1$ and $\sum_{v:\ell_v\le\tau}(\ell_v+1)\le p-2$, then $\sum_{v:\ell_v\le\tau}c_vv=0$.
(b) $\delta(u,v)=\ell_v+e_v(u)$ for every $v\in T$; if $\dim V_v\le\dim V_u$ then $\ell_v\le\delta(u,v)\le2\ell_v$.
(c) If all $c_v\ne0$ and no nonempty $N\subseteq T$ has $\sum_Nc_vv=0$, then for every integer $\tau\ge0$ with $\sum_{v:\ell_v\le\tau}(\ell_v+1)\le p-2$ some $v\in T$ has $\tau<\ell_v\le\tau+H_K$.

## Description

The density mechanism behind the milestone. Lemma L (S37022) closes a layer on the support $A_u$ only, so a layer can vanish there and live on elsewhere (overhangs of aligned ancestors, S37140). Here the closure runs on every translate $F=p_0+V_u$ at once. Divide by a full-support stabilizer phase $\psi_0$ extending the phase of $u$; on $A_v\cap F$ the invariance space of $v/\psi_0$ is the kernel of an $\mathbb F_2$-linear functional on $R_v$ (the functional depends on $F$, the radical does not), so the level of $v$ on $F$ is $\ell_v$ or $\ell_v+1$ on every translate. One gap condition therefore serves all translates: on each face $F\cap\{x_a=x_b=1\}$ Lemma Q (S36820) kills the aligned part (far pieces: invariance $\le\dim R_v+2$ by S35820(a)), and the joint invariance (codimension $\le\sum(\ell_v+1)\le p-2$, so block projection $\ge2$) extends the vanishing to $F$. The translates cover $\mathbb F_2^n$, so the aligned part is a global zero-sum. (b) is S36330's formula $\delta=d_u+e-\dim\mathrm{rad}$, derived from $L_u\cap L_v$ without assuming that the supports meet; at a top term $e\le\ell$. (c): $\ell_u=0$, so a gap within budget would give a nonempty zero-sum. Equivalent view: Lemma L(c) with virtual centres (the translates), or Lemma L at $u$ after the frame change S37300 (where $A_u$ is everything). NORM-BASED via Lemma Q and S2303(2). Consequences: S37261 (linear local law), S37262 (cluster of size $\sqrt{p/H_K}$), S37263 (second layer $n^{8/7-o(1)}$).

## Evidence

`attacks/round56-milestone/01-ull-window.md`, Section 1.2 (Lemma GF, Corollary GF, checks).

## History

- 2026-11-23 created in round 56 by line 01.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
