---
id: S40220
aliases: [S40220]
kind: proposition
title: shared-constant and simplex-hull bounds for multi-point leverage - v(m) <= m (q(m) - 1) + 1 < m q(m) and v(m) <= ceil(m/(floor(log2 m)+1)) Q(m - floor(log2 m)); RDS_eta is false for eta >= 1
status: proved
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S4460, S4483, S40161]
assumes: []
concludes: []
related: [S40162, S39401, S39941, S40130, S39984]
proofs: [attacks/round61-gain/09-referee-referee-cards.md]
referees: []
superseded_by:
tags: [leverage, robust-rank, full-support, W-state, NORM-BASED, construction, round61]
lean:
statement_sha: e7b436de0c31419a
---

## Statement

For $n\ge1$ and real $t\ge1$ let $q_n(t)$ be the least $s$ such that the span $V$ of some $s$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ has $K_V(0)\ge2^n/t$, with $K_V$ as in S4460; so $q(m)=q_m(m)$ in the notation of S40161. Let $v(m)$ be as in S39984 and $Q(c)=\mathrm{fs}(|0^c\rangle)$. For $m\ge2$ and every integer $b$ with $0\le b\le\log_2m$:
(a) $q(m)\le q_{m-b}(m/2^b)$;
(b) $v(m)\le\lceil m/(b+1)\rceil\,\big(q_{m-b}(m/2^b)-1\big)+1$;
(c) in particular $v(m)\le m\,(q(m)-1)+1<m\,q(m)$, and $v(m)\le\lceil m/(\lfloor\log_2m\rfloor+1)\rceil\,Q(m-\lfloor\log_2m\rfloor)$.

## Description

Proof.
- Two facts. Composing a $\mathbb Z_4$-quadratic phase with an affine bijection, or with a coordinate projection, gives a phase (the lift of $y\oplus z$ is $y+z-2yz$ mod 4). Multiplying a span by a fixed phase $\bar\varphi$ preserves $K_V$ at every point, since $|\bar\varphi|=1$; and $\bar\varphi_1\varphi_j$ is a phase. So an optimal span may be assumed to contain the constant $\mathbf 1$.
- (a) Pull a span $V'$ on $\mathbb F_2^{m-b}$ with $K_{V'}(0)\ge2^{m-b}/(m/2^b)=2^m/m$ back along the projection to the last $m-b$ coordinates. Values at $0$ and mean squares are unchanged.
- (b) Cut $[m]$ into $k=\lceil m/(b+1)\rceil$ nonempty blocks $B$ of size $\le b+1$. The units are affinely independent, and $\mathrm{aff}\{e_i:i\in B\}$ has dimension $|B|-1\le b$; enlarge it to a flat $A_B$ of dimension $b$. Take an affine bijection $\alpha_B$ with $\alpha_B(A_B)=\mathbb F_2^b\times\{0\}$, and let $V_B$ be the pullback of an optimal $V'\ni\mathbf 1$ for $q_{m-b}(m/2^b)$ along $x\mapsto\pi(\alpha_B(x))$, $\pi$ the projection to the last $m-b$ coordinates. Every $g\in V_B$ is constant ($=g'(0)$) on $A_B$ and has $\mathbb E|g|^2=\mathbb E|g'|^2$. So $K_{V_B}(e_i)\ge2^m/m$ for $i\in B$. All $V_B$ contain $\mathbf 1$, so $\sum_BV_B$ is spanned by $1+k(q_{m-b}(m/2^b)-1)$ phases, and $K$ is monotone in $V$ (S4460(a)).
- (c) $b=0$ gives the first bound; $m\ge2$ gives the strict inequality. For $b=\lfloor\log_2m\rfloor$, $m/2^b\ge1$, so the pullback point $\delta_0^{(m-b)}$ (ratio $2^{m-b}$) is admissible and $q_{m-b}(m/2^b)\le Q(m-b)$ (S4483). $\square$

Meaning.
- RDS$_\eta$ (S40162) is false for $\eta\ge1$; its live range is $0<\eta<1$.
- (c) improves S40161(c) in both factors: $\lfloor\log_2m\rfloor+1$ units per block, and $Q(m-\lfloor\log_2m\rfloor)$ in place of $Q(m-1)$.
- The family (b) interpolates between translates ($b=0$) and simplex hulls ($b=\log_2m$). Every member has the same effective dimension $m-\log_2m$, and by (a) every block costs at least $q(m)$. If the robust point cost depends only on effective dimension (as all known bounds do: S2303, and the pullback upper bounds), then $v(m)\le(1+o(1))\frac m{\log_2m}q(m)$. So RDS asks whether one robust span can serve $\gg\log m$ affinely spread units, which needs cancellation (approximate twisted $W$'s), not flats.
- Same mechanism as the clean groups of S40130: a flat serves exactly the units it contains.

## Evidence

`attacks/round61-gain/09-referee-referee-cards.md` §1.5, §1.6.

## History

- 2026-11-23 created in round 61 by referee 09 (second check of the wave-1 referee cards).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); open card S39984 moved from uses to related; proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
