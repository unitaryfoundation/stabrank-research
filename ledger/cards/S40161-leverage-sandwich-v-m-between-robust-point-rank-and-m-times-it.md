---
id: S40161
aliases: [S40161]
kind: proposition
title: leverage sandwich - the multi-point leverage cost v(m) lies between the robust point rank q(m) at leverage 2^m/m and m q(m), and below ceil(m/floor(log2 m)) Q(m-1); so relative SOFT-LEV contains a robust-versus-exact comparison for the point
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S2303, S4460, S4483]
assumes: []
concludes: []
related: [S39981, S39982, S39983, S40160, S40162, S39984]
proofs: [attacks/round61-gain/07-referee-03.md]
referees: [attacks/round61-gain/09-referee-referee-cards.md]
superseded_by:
tags: [leverage, robust-rank, full-support, W-state, NORM-BASED, restatement, round61]
lean:
statement_sha: 32670396bd7de3c7
---

## Statement

For $m\ge2$ let $v(m)$ be as in S39984, $Q(c)$ the full-support rank of the point on $c$ bits, $\mathcal B$ as in S2303, and $q(m)$ the least $s$ such that the span $V$ of some $s$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^m$ has $K_V(0)\ge2^m/m$. Then:
(a) $q(m)\le v(m)\le m\,q(m)$;
(b) $\mathcal B(q(m))\ge2^m/m$, hence $q(m)\ge(m-\log_2m)^2/(288\log_2m+O(1))$; and $q(m)\le Q(m-\lfloor\log_2m\rfloor)$;
(c) $v(m)\le\lceil m/\lfloor\log_2m\rfloor\rceil\,Q(m-1)$.
Consequently, if $v(m)\ge m^\eta Q(m-1)$ (S39984) then $q(m)\ge m^{\eta-1}Q(m-1)$.

## Description

Restatement lemma for S39984, referee 07 of round 61. $v(m)$ is the price of near-maximal leverage at the $m$ units and $q(m)$ that of the same leverage at one point. Both are robust quantities: neither asks for an exact point or for $W_m$ in the span.

Proofs. Translation $x\mapsto x+p$ maps phases to constant multiples of phases and moves $K_V$ with it.
(a) Lower: translate a span serving $e_1$ to $0$. Upper: if $V_0$ attains $q(m)$, the sum of the translates $V_0(\cdot+e_i)$ has $K\ge K_{V_0}(0)$ at every $e_i$ (S4460(a), monotonicity).
(b) $K_V\le\mathcal B(s)$ for phase spans (S2303(2)). Inverting, with $d=m-\log_2m$: if $q<d^2$ then $\log_2(2q)\le2\log_2m+1$ and $144\,q\log_2(2q)\ge d^2$. Upper: $\delta^{(c)}_0\otimes\mathbf 1$ with $c=m-\lfloor\log_2m\rfloor$ has ratio $2^c\ge2^m/m$ at $0$ and costs $Q(c)$ (S4483).
(c) Cut $[m]$ into $\lceil m/b\rceil$ nonempty blocks $B$ of size at most $b=\lfloor\log_2m\rfloor$. The function $\delta^{([m]\setminus B)}_0\otimes\mathbf 1_B$ equals 1 at $e_i$ ($i\in B$), has mean square $2^{|B|-m}$, ratio $2^{m-|B|}\ge2^m/m$, and costs $Q(m-|B|)\le Q(m-1)$. This improves the factor 2 in S39984.

Meaning. By (a), relative SOFT-LEV$_\eta$ forces the robust point rank to be within $m^{1-\eta}$ of the exact rank $Q(m-1)$. No norm argument can prove that without an upper bound on $Q$. It could also fail without hurting the goal: at every $m$ with $Q(m-1)>m^{1-\eta}q(m)\ge m^{3-\eta-o(1)}$, $Q(m-1)$ is superquadratic and the FSW bound at that $m$ already follows from $G\ge1$ (S39601(a)). The robust form S40162 compares like with like.

## Evidence

`attacks/round61-gain/07-referee-03.md` §2.4.

## History

- 2026-11-23 created in round 61 by referee 07 (refereeing line 03).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); open card S39984 moved from uses to related; refereed by attacks/round61-gain/09-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
