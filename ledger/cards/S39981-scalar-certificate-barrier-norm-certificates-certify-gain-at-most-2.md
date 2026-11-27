---
id: S39981
aliases: [S39981]
kind: theorem
title: scalar-certificate barrier - peak, fidelity, full-support and Clifford extent, Walsh l1 and every modulus-profile scalar certify a gain of W_m over a point of at most 2 (resp. O(log m)), also through tensor powers, symmetrization and the isolating flats
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S4483, S39980]
assumes: []
concludes: []
related: [S2303, S2302, S4484, S39063, S39600, S39601, S39982, S39984]
proofs: [attacks/round61-gain/03-many-flats-norm.md]
referees: [attacks/round61-gain/07-referee-03.md]
superseded_by:
tags: [barrier, full-support, W-state, NORM-BASED, uncertainty-principle, gain, round61]
lean:
statement_sha: d4c7a7cf97bf3012
---

## Statement

Notation of S39980; $Q(c)=\mathrm{fs}(\delta^{(c)}_0)$, $\mathrm{fs}$ the full-support rank. A scalar certificate for $W_m$ is a functional $R$ and a function $\beta$ with $R(h)\le\beta(\mathrm{fs}(h))$ for all $h$ in a class $\mathcal C\ni W_m$; it certifies $\mathrm{fs}(W_m)\ge s_R:=\min\{s:\beta(s)\ge R(W_m)\}$.
(a) If $h\in\mathcal C$ and $R(h)\ge R(W_m)$, then $s_R\le\mathrm{fs}(h)$, for every admissible $\beta$.
(b) For $\mathcal C$ = all functions on $\mathbb F_2^m$ ($m\ge2$): $s_R\le Q(\lceil m-\log_2m\rceil)\le Q(m-1)$ for $R\in\{P,1/F_{\rm fs}\}$, and $s_R\le Q(m)\le2Q(m-1)$ for $R\in\{R_{\rm fs},R_C,R_{\rm W}\}$. For $\mathcal C$ = symmetric functions, or functions supported on the odd coset, $s_R\le Q(m)$ for all five.
(c) If $R(g)$ depends only on the multiset $\{|g(x)|\}_x$, then $s_R\le\sum_jQ(m-k_j)$ where $m=\sum_j2^{k_j}$ in binary; so $s_R\le Q(m-\log_2m)$ when $m$ is a power of $2$, and $s_R\le2\lceil\log_2(m+1)\rceil Q(m-1)$ always.
(d) The bounds of (b) persist if the certificate is applied to $W_m^{\otimes k}$ and combined with $\mathrm{fs}(W_m^{\otimes k})\le\mathrm{fs}(W_m)^k$ (certified value at most $Q(mk)^{1/k}\le Q(m)$), and if $R$ is replaced by any function of the vector $(R(g|_{H_i}))_{i\le m}$ for the isolating hyperplanes $H_i=\{x:\sum_{j\ne i}x_j=0\}$ (certified value at most $Q(m)$).

## Description

NORM-BASED method barrier. Every single-function uncertainty argument of Sinha–Lovitz type certifies a gain $G(m)=\mathrm{fs}(W_m)/Q(m-1)$ of at most $2$, whatever envelope $\beta$ it proves, including the true one. The peak (support form of S2303(2)) and the fidelity certify no gain at all. Modulus-profile scalars (support size, $\ell^p$ ratios, participation numbers) certify at most $O(\log m)$; this is the norm form of the point reduction S39401 (round 60).

Proofs. (a) $s=\mathrm{fs}(h)$ is admissible. (b) Witnesses $\delta^{(c)}_0\otimes\mathbf 1$ ($c=\lceil m-\log_2m\rceil$), $\delta^{(m)}_0$, $\delta_{e_1}$, with the values of S39980; translation $x\mapsto x+p$ and multiplication by a phase preserve $\mathrm{fs}$ and all five scalars ($\varphi(x+p)$ is a constant times $\varphi$ times a character; $\mathrm{diag}\,g(\cdot+p)=X^p(\mathrm{diag}\,g)X^p$); $Q(m)\le2Q(m-1)$ by products. (c) Disjoint dyadic subcubes $A_j$ of dimensions $k_j$ give $h=\mathbf 1_{\cup A_j}$ with the modulus multiset of $W_m$ and $\mathrm{fs}(h)\le\sum_jQ(m-k_j)$ by S4483. (d) The five scalars are multiplicative or submultiplicative under $\otimes$, so $R(W^{\otimes k})\le2^{mk}\le R(\delta^{(mk)}_0)$, and $Q(mk)\le Q(m)^k$; every $H_i$ contains $0$, so $\delta^{(m)}_0|_{H_i}$ is the point at $0$ and $W_m|_{H_i}$ the point at $e_i$, translates of each other in $H_i$.

Scope. A method barrier only: every $G(m)\in[1,\lfloor m/2\rfloor+2]$ stays possible. S4484 ($G\le\chi(W_m)$) is a different, consistency barrier and blocks nothing below $m/2$. Not covered: scalars of a span with fixed locations (S39982, S39984), Gram-type scalars ($\lambda_{\min}$, S4461), and envelopes over classes that exclude every cheap $h$ with $R(h)\ge R(W_m)$ (by (a) the certified value is then $\min\{\mathrm{fs}(h):h\in\mathcal C,R(h)\ge R(W_m)\}$, so the class carries the whole content).

Why. The scalars are intensive under the direct sums that glue unit problems ($R(g\oplus h)\le4\max(R(g),R(h))$) and extensive only under $\otimes$, where $\mathrm{fs}$ is submultiplicative (report §1.4).

## Evidence

`attacks/round61-gain/03-many-flats-norm.md` §1.2 (Lemma 2, Theorems 3 and 3$'$) and §1.4.

## History

- 2026-11-23 created in round 61 by line 03.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
