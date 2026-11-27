---
id: S39907
aliases: [S39907]
kind: theorem
title: small values - fs(W_3) = 4, so G(1..4) = 2,1,2,1; beta(n) = Q(n-1) for n <= 5 (values 1,2,2,4,4), so rho(n) = 1 for n <= 5; fs(W_m) = 2 beta(m-1) = 2 Q(m-2) for m = 2,3,4; bounds for m = 5,6,7
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39900, S39906, S38645, S4485, S4522, S4523, S4532]
assumes: []
concludes: []
related: [S39601, S39526, S4481, S4507, S39909]
proofs: [attacks/round61-gain/01-formulation-small-cases.md]
referees: [attacks/round61-gain/05-referee-01.md]
superseded_by:
tags: [full-support, W-state, gain, ball, exact, small-cases, round61]
lean:
statement_sha: 14804fe5b4bcb226
---

## Statement

(a) $\mathrm{fs}(W_3)=4$. With $\mathrm{fs}(W_1)=\mathrm{fs}(W_2)=2$ and $\mathrm{fs}(W_4)=4$ (S4485): $G(1),G(2),G(3),G(4)=2,1,2,1$, and $\mathrm{fs}(W_m)=2\beta(m-1)=2Q(m-2)$ for $m=2,3,4$.
(b) $\beta(n)=Q(n-1)$ for $1\le n\le5$, with values $1,2,2,4,4$. So $\rho(n)=1$ for $1\le n\le5$.
(c) $4\le\mathrm{fs}(W_5)\le8$, $5\le\mathrm{fs}(W_6)\le8$, $5\le\mathrm{fs}(W_7)\le16$, $5\le\beta(6)\le8$. Hence $G(5)\in[1,2]$, $G(6)\in[1,\frac85]$, $G(7)\in[1,\frac{16}5]$, $\rho(6)\in[1,\frac85]$.

## Description

(a) Upper bound: $W_3=f_4$ on 3 bits (S38645). Lower bound by hand.
- **Lemma A.** $a:\mathbb F_2^3\to\mathbb Z_4$ with $a(0)=0$ is a phase exponent iff (C1) $a(e_i+e_j)\equiv a(e_i)+a(e_j)$ mod 2 and (C2) $a(111)\equiv\sum_{i<j}a(e_i+e_j)-\sum_ia(e_i)$ mod 4.
- **Normalization.** Divide a 3-term decomposition by its first phase: $c_1+c_2\psi_2+c_3\psi_3=T_\alpha=\sum\alpha_i\delta_{e_i}$, with the $\alpha_i$ in $\mu_4$ up to one scalar.
- **Two circles.** On the zero set $Z$, $(\psi_2,\psi_3)$ takes the values $(1,1)$ and at most one $(u,v)$.
- **$(u,v)$ absent.** Then $\psi_2,\psi_3\in\{\varrho_1,\varrho_2,\varrho_3\}$, $\varrho_k=(-1)^{(x_i+x_j)(1+x_k)}$, and the unit values force $1+\zeta+\zeta'=0$ in $\mu_4$, which is impossible.
- **$(u,v)$ present.** Then $u\ne v$ in $\{i,-1,-i\}$, reduced to $(i,-1)$ and $(i,-i)$. The unit values must have equal modulus and ratios in $\mu_4$. (C1) and (C2) for $a_2,a_3$, written with $k=\#\{l_i\text{ odd}\}$, $P=k(3-k)$ and $\epsilon=[111\notin S]$, exclude every modulus class.
- Two terms or fewer are excluded the same way.
Full case analysis: report §1.4.

(b) Lower bounds from S39906(a). Upper bounds: $B_1=1$, $B_2=\frac12(1+(-1)^{y_1y_2})$, $B_3=\frac12(1+(-1)^{e_2(y)})$, and $\beta(4)\le2\beta(2)$, $\beta(5)\le2\beta(3)$ by S39906(b). Explicitly $B_4=\frac14(1+(-1)^{ab+ac+bc})(1+(-1)^{(a+b+c)z})$.

(c) Upper bounds from S39906(a), (b). Lower bounds from pinning with $Q(4)=4$ and $Q(5)\ge5$ (S4523), $Q(6)\ge Q(5)$, and $Q(5),Q(6)\le7$ (S4532).

Reading.
- In the ball normalization there is no gain at all for $n\le5$. The only $G>1$ at $m\ge2$ is $G(3)=2$: the parity factor 2 of S39601(b) ($\mathrm{fs}(W_3)=2\beta(2)$), on a ball that costs exactly a point.
- For $m\le4$, $G(m)=2Q(m-2)/Q(m-1)$ alternates with the steps of the tower $Q=1,2,2,4,4$. $G(4)=1$ is the mod-4 coincidence $W_4=f_4$.
- These values lie where $Q$ equals the tower, so they are no evidence for or against GAIN (S39901, S39902). The first undecided cases are S39909.
- Novelty: not on any card whose title I read (S4452–S4541, round 60). S4481(4) ($S_{\mathrm{fs}}(3)=4$) is about the symmetric span. S4507 is about the Walsh form.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.4 (hand proof of (a), table).

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
