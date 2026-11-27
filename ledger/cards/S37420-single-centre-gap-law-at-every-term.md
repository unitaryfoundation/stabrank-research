---
id: S37420
aliases: [S37420]
kind: theorem
title: single-centre gap law at every term - in the frame where the centre has full support, Lemma Q at the centre alone closes the ball, so the annulus (rho, rho + H_n] is occupied whenever pi_u is at least (n-1)(rho+1)+2
status: proved
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37300, S36780, S36820, S35820, S36660]
assumes: []
concludes: []
related: [S37301, S37302, S37020, S37022, S37024, S37140, S37421, S1125]
proofs: [attacks/round56-milestone/05-referee-02a.md]
referees: []
superseded_by:
tags: [W-state, product, Lagrangian-distance, closure, frame, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 29cd7a3f951bb60c
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^N\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_v\ne0$ and no nonempty $N_0\subseteq T$ with $\sum_{v\in N_0}c_vv=0$. With $\delta$ as in S36780, $\pi_u=\dim\pi_B(A_u)$, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $\Lambda$ as in S36660 and $H_k=\lfloor\Lambda(K)+\log_2k\rfloor+1$: for every $u\in T$ and integer $\rho\ge0$, if $k=|B(u,\rho)|$ and $\pi_u\ge(k-1)(\rho+1)+2$, then some $v\in T$ has $\rho<\delta(u,v)\le\rho+H_k$.

## Description

Proof: take the frame of S37300 ($B'\subseteq B$ an information set of $\pi_B(V_u)$, a Clifford $g$ on the other qubits with $gu$ of full support). At a full-support centre $u^*$ every term $w$ has $e_w(u^*)=0$, so S36780(c) gives $\sigma_w(u^*)\in\{\delta,\delta+1\}$: members of the ball have $\sigma\le\rho+1$, terms outside an empty annulus have $\sigma\ge\rho+1+H_k$. Lemma Q (S36820) on the faces $\{x_a=x_b=1\}$, $a\ne b\in B'$ (where $g\phi=0$), with $\tau=\rho+1$, $G=H_k-4$ and S35820(a) for the far pieces, kills the ball sum divided by $u^*$ on $Y_{B'}$; the joint invariance space of the $k-1$ near pieces has codimension $\le(k-1)(\rho+1)$, so its cosets project onto flats of dimension $\ge2$ in $\mathbb F_2^{B'}$ and meet $Y_{B'}$; hence the ball sum vanishes on $A_{u^*}=\mathbb F_2^N$, a zero-sum. Equivalently, it is Lemma L (S37022(a)) at the full-support term $gu$ of $gT$ (with $H_K$). No re-centring at members, so neither the deficit nor the ratio 6 of S37020(a) appears: both are frame artifacts. Implies S37301 (Theorem D of line 02) and ULL (S37024) with $C=2$, $A=4$; gives linear ball growth $|B(u,jH_K)|\ge j+1$ while $j(jH_K+1)\le\pi_u-2$, which yields the second-layer bound S37421 ($\epsilon<\frac17$). At $\rho=0$ it is UC (S36660) at a full-support term. NORM-BASED through Lemma Q and S2303(2).

## Evidence

`attacks/round56-milestone/05-referee-02a.md`, Section 1.4 (Theorem D$'$, two proofs), Section 1.6 (sanity tests T0-T6).

## History

- 2026-11-23 created in round 56 by referee A of line 02 (file 05).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
