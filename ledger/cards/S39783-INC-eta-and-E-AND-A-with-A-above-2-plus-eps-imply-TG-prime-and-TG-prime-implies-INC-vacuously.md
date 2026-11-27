---
id: S39783
aliases: [S39783]
kind: theorem
title: reduction - INC_eta (S39782) and E-AND_A (S39784) with A > 2 + eps imply TG-prime (S38190), hence S0023; conversely TG-prime implies INC_eta vacuously, so INC_eta is TG-prime modulo E-AND
status: proved
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850, S39720, S39780]
assumes: [S39782, S39784]
concludes: [S38190]
related: [S38191, S39661, S39662, S39721, S39722, S39781]
proofs: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
referees: []
superseded_by:
tags: [W-tower, reduction, AND, restatement, round60]
lean:
statement_sha: c30582249c91946a
---

## Statement

(a) Suppose S39782 holds with constants $(\eta,\delta,\epsilon,m_0)$ and S39784 holds with some $A>2+\epsilon$ (constants $c_0,d_0$). Then there is $m_0'$ such that $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ for all $m\ge m_0'$ and $1\le j\le3\log_2m/\log_2(1+\delta)$. That is S38190 with $(\delta,\epsilon,m_0')$, and S0023 follows by S38191.
(b) Conversely, if S38190 holds with $(\delta,\epsilon_1,m_1)$, then S39782 holds with $(\eta,\delta,\epsilon,m_1)$ for every $\eta\in(0,\frac14]$ and every $\epsilon\in(0,\epsilon_1]$.

## Description

**Proof of (a).** Choose $m_0'\ge m_0$ such that, for $m\ge m_0'$, $\frac{\eta m}2\ge\max(d_0,3+3\log_2m)$ and $c_0(\eta m/2)^A>m^{2+\epsilon}$; this is possible since $A>2+\epsilon$.
1. Suppose the displayed inequality fails at $(m,j)$ with $m\ge m_0'$. Then $(m,j)$ is a step of S39782. Take its $T$, $C_b$ and $u$. After the parity projection $T$ spans $W_m\otimes\Psi$ with $\Psi=W_m^{\otimes j}$ on the other blocks (S38850(a)). It has no zero term, since $T$ is optimal, and $K=|T|<m^{2+\epsilon}\le m^3$.
2. Put $\tau_0=\eta m$. If $e_u\in P_t$, then (i) gives $n_t\ge(1-\eta)m$, so $\hat c_{t,u}\le m-n_t\le\tau_0$ ([[S39720]], step 7). Hence every $t$ with $\hat c_{t,u}>\tau_0$ misses $e_u$, and by (ii) there are $k\le(1-2\eta)m$ of them.
3. [[S39780]] gives
$$K\ \ge\ E_\infty\big(m-3-k-\eta m-\lfloor\log_2K\rfloor\big)\ \ge\ E_\infty\big(\eta m-3-3\log_2m\big)\ \ge\ c_0(\eta m/2)^A\ >\ m^{2+\epsilon},$$
   using that $E_\infty$ is nondecreasing. This is a contradiction. $\square$

**Proof of (b).** A step of S39782 at $\epsilon\le\epsilon_1$ has $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon_1}\}$, which contradicts S38190. So for $m\ge m_1$ there are no such steps, and S39782 holds vacuously. $\square$

**Meaning.**
- Under S39784, S39782 is equivalent to TG$'$ at fixed constants. This is the same vacuity mechanism as S39721/S39722 for SBP$_a$ and S39661/S39662 for SBP$^{\rm cap}_a$.
- So removing the twist hypothesis (S39720) moves the obstruction from twists to incomplete block marginals through a unit. It does not move the route out of "TG$'$ modulo AND".
- The AND input here is the support-dimension form S39784, which is a priori stronger than S39445.
- Exponent bookkeeping: the reduction needs $A>2+\epsilon$, i.e. SUP$_\gamma$ in E-form with $\gamma<1/(2+\epsilon)$, with no polynomial loss $m^a$ (contrast S39661's $A>2+a+\epsilon$).

## Evidence

`attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md`, §2.2 (referee 12).

## History

- 2026-11-23 created in round 60 by referee 12 (second check of the wave-1 referee cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
