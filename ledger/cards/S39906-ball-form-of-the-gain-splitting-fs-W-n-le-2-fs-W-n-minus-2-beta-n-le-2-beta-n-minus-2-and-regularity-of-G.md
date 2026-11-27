---
id: S39906
aliases: [S39906]
kind: proposition
title: ball form and regularity of the gain - beta(m-1) <= fs(W_m) <= 2 beta(m-1), rho(m-1)/2 <= G(m) <= 2 rho(m-1), beta(n) >= Q(n-1); splitting fs(W_n) <= 2 fs(W_(n-2)), beta(n) <= 2 beta(n-2) <= 2^floor(n/2); G(m) >= G(m-1)/2 and G(m) <= 2 G(m-2)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39900, S39601, S39401, S4480, S4483]
assumes: []
concludes: []
related: [S39522, S39526, S4481, S4532, S39907]
proofs: [attacks/round61-gain/01-formulation-small-cases.md]
referees: [attacks/round61-gain/05-referee-01.md]
superseded_by:
tags: [full-support, W-state, gain, ball, splitting, round61]
lean:
statement_sha: 29f088acd5fc8c7f
---

## Statement

With the notation of S39900, for all $m\ge2$ and $n\ge1$:
(a) $\beta(m-1)\le\mathrm{fs}(W_m)\le2\beta(m-1)$, $\frac12\rho(m-1)\le G(m)\le2\rho(m-1)$, and $\beta(n)\ge Q(n-1)$;
(b) for $n\ge3$: $\mathrm{fs}(W_n)\le2\,\mathrm{fs}(W_{n-2})$, $\beta(n)\le2\beta(n-2)$, and $\beta(n)\le2^{\lfloor n/2\rfloor}$;
(c) $\mathrm{fs}(W_m)$ and $\beta(n)$ are nondecreasing, and for $m\ge3$: $G(m)\ge G(m-1)Q(m-2)/Q(m-1)\ge\frac12G(m-1)$ and $G(m)\le2G(m-2)Q(m-3)/Q(m-1)\le2G(m-2)$.

## Description

Proofs.
- (a) In the coordinates $y=(x_1,\dots,x_{m-1})$ of the odd coset $O$, $W_m|_O=B_{m-1}$: $e_m\mapsto0$, and odd $x\ne e_m$ with $x_m=1$ have $|y|\ge2$. Phases on $O$ are the phases in $y$ (S39401). So $F_1(m)=\beta(m-1)$, and S39601(b) is the first claim. The second uses $Q(m-2)\le Q(m-1)\le2Q(m-2)$. The hyperplane $\{\sum y_i=0\}$ meets $B_n$ only in $0$, which gives the third.
- (b) S4480, Theorem 1(2) (`attacks/round39-fullsupport/L04-note.md` §1): $\mathbf 1^n_w=\frac12\Omega_+(\mathbf 1^{n-2}_w+\mathbf 1^{n-2}_{w-2})+\frac12\Omega_-(\mathbf 1^{n-2}_w-\mathbf 1^{n-2}_{w-2})$ with $\Omega_\pm g=(\pm1)^{ab+ac+bc}g(a\oplus b\oplus c,z)$, which map phases to phases. At $w\in\{0,1\}$ the $w-2$ layer vanishes, so $\Omega=\frac12(\Omega_++\Omega_-)$ maps $\delta_0^{(n-2)},W_{n-2},B_{n-2}$ to $\delta_0^{(n)},W_n,B_n$. Iterate from $\beta(1)=1$, $\beta(2)=2$.
- (c) Restriction to $x_m=0$, resp. $y_n=0$, together with $Q(k)\le2Q(k-1)$ and (b).

Meaning.
- The gain is the ball-over-point ratio, up to a factor 2 each way. This is referee 11's $\frac12\rho_1\le G\le2\rho_1$ (round 60), restated with the ball made explicit.
- The ball on $n$ bits never costs more than the tower bound $2^{\lfloor n/2\rfloor}$ for the point on $n-1$ bits.
- The splitting lifts the point, $W$ and the ball together at the same factor 2, so it never certifies a decrease of $G$ against the tower (READING).
- (c) says the gain cannot jump: one step at most halves it, two steps at most double it.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.3.

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
