---
id: S39780
aliases: [S39780]
kind: theorem
title: cut refinement of the twist-free slice transfer - thin terms whose block marginal misses e_u cost one dimension each, so at a unit u only thin terms through e_u (incomplete terms) or linearly many thin crossing terms block the AND transfer
status: proved
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39561, S39720]
assumes: []
concludes: []
related: [S39443, S39567, S38251, S39782, S39783, S39784]
proofs: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
referees: []
superseded_by:
tags: [W-tower, slice, AND, transfer, incomplete-terms, round60]
lean:
statement_sha: 8618202b0b43f569
---

## Statement

In the setting of [[S39720]] ($m\ge4$, $W_m\otimes\Psi=\sum_{t\in T}c_tt$, $C$-marginals $P_t\subseteq O_C$, unit $u$, $\Gamma_u$, $T_u$, $\hat c_{t,u}$), let $S_t=\{i\in C:e_i\in P_t\}$, fix $\tau_0\ge0$, and let $X_u=\{t\in T_u:\hat c_{t,u}>\tau_0\}$. If $u\notin S_t$ for every $t\in X_u$, then with $k=|X_u|$
$$|T_u|\ \ge\ k+E'\big(m-2-k,\ \tau_0+\lfloor\log_2|T_u|\rfloor+1\big)\ \ge\ E_\infty\big(m-3-k-\tau_0-\lfloor\log_2|T|\rfloor\big).$$
Moreover every $t\in T_u$ with $u\in S_t$ has $\hat c_{t,u}\le m-n_t$, $n_t=|S_t|$, so $u\notin S_t$ holds for all of $X_u$ whenever no term with $u\in S_t$ has $n_t<m-\tau_0$.

## Description

Sharpens the reading of S39720 ("only thin $C$-marginals block"). A thin term whose marginal flat misses the target point $e_u$ can be cut away by one hyperplane through $e_u$, at the price of one dimension. So the only blockers at $u$ are thin terms *through* $e_u$, which are incomplete terms in the sense of [[S38251]](e), or more than $m-3-\tau_0-\log_2|T|-d^*$ thin crossing terms, where $d^*$ is the least $d$ with $E_\infty(d)>|T|$. Twists never enter.

**Proof.** Coordinatize $\Gamma_u$ with $e_u=0$. For $t\in X_u$ the flat $F_t=P_t\cap\Gamma_u=v_t+V_t$ misses $0$, so $v_t\notin V_t$ and some linear form $\lambda_t$ has $\lambda_t|_{V_t}=0$, $\lambda_t(v_t)=1$; then $\lambda_t\equiv1$ on $F_t$.
1. Put $D=\bigcap_{t\in X_u}\ker\lambda_t$, a subspace of $\Gamma_u$ through $e_u$ with $w:=\dim D\ge m-2-k$.
2. Restrict to $D\times\mathbb F_2^R$. Every $t\in X_u$ vanishes, and the target stays $\delta_{e_u}\otimes\Psi$.
3. For $t\in T_u\setminus X_u$ with $F_t\cap D\ne\emptyset$, $\dim(F_t\cap D)\ge\dim F_t+w-(m-2)$, so $\mathrm{codim}_D(F_t\cap D)\le\hat c_{t,u}\le\tau_0$.
4. Steps 2–6 of the proof of S39720 use only that the base is an affine space containing the target point. Run them on $D$ with the at most $|T_u|-k$ surviving terms. This gives $|T_u|-k\ge E'(w,\tau_0+\lfloor\log_2|T_u|\rfloor+1)$.
5. $E'(w,\tau)$ is nondecreasing in $w$: restricting a decomposition of $|0^w\rangle$ to $x_w=0$ keeps codimensions $\le\tau$. So $E'(w,\cdot)\ge E'(m-2-k,\cdot)$. The last inequality is S39720's, applied to $E'(w',\tau)\ge E_\infty(w'-\tau)$ ([[S39561]]).

For the last sentence: $u\in S_t$ gives $e_u\in P_t\cap\Gamma_u$, and S39720 step 7 gives $\hat c_{t,u}\le m-n_t$. $\square$

**Contrapositive under E-AND** ([[S39784]], $E_\infty(d)\ge c_0d^A$, PROVED). Let $|T|<M$, $\tau_0=\eta m$ and $L=\lfloor\log_2M\rfloor+1$. For every unit $u$, either some term with $u\in S_t$ has $n_t<(1-\eta)m$, or
$$|X_u|\ \ge\ (1-\eta)m-2-L-(M/c_0)^{1/A}.$$
With $M=(1+\delta)m^{2+\epsilon}$ and $A>2+\epsilon$ the second branch needs $(1-\eta-o(1))m$ crossing terms.

Calibration: $W_m$'s pair decomposition and pair products have a through-term with $n_t=2$ at every unit, as they must.

## Evidence

`attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md`, §1.1 and §2.1 (referee 12).

## History

- 2026-11-23 created in round 60 by referee 12 (second check of the wave-1 referee cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
