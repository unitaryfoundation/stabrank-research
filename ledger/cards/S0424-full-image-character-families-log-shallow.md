---
id: S0424
aliases: [S0424]
kind: theorem
title: full-image character families on one flat have a_max <= 2 ceil(log2 M), tight for the sieve tower
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0101, S0423, S0125]
related: [S0131, S0106, S0127, S0135, S0384]
proofs: [attacks/round26-towers/04-exchange-depth-growth.md]
referees: [attacks/round29-depth/25-referee-wave.md, attacks/round36-referee/referee-N36.md]
superseded_by:
tags: [exact, 2-adic, single-flat, log-bound, Fourier]
statement_sha: e02278b377acbb75
---

## Statement

Let $A$ be a flat, $Q_1,\dots,Q_r:A\to\mathbb F_2$ functions, $\Phi=(Q_1,\dots,Q_r)$, $\rho$ a Clifford phase on $A$, and $S\subseteq\mathbb F_2^r$, $|S|=M$, such that each $\tau_\sigma=\rho(-1)^{\sigma\cdot\Phi}$ ($\sigma\in S$) is a Clifford phase (e.g. all $Q_j$ quadratic). If $\Phi(A)=\mathbb F_2^r$, then $V=\mathrm{span}\{\tau_\sigma\mathbf 1_A:\sigma\in S\}$ satisfies
$$a_{\max}(V)\ \le\ \text{exponent of }L_V/L_B\ \le\ 2\lceil\log_2M\rceil .$$
More generally the bound $2\max_{\sigma_0\in S}\min\dim W$ holds whenever for each $\sigma_0$ the image $\Phi(A)$ contains a coset $b+W$ with $W^\perp\cap(S+\sigma_0)=\{0\}$. Equality holds for the sieve tower $V_2^{\otimes m}$ ([[S0125]]; $M=2^m$, $a_{\max}=2m$).

## Description

A logarithmic upper bound for a natural class containing every known extremal example. Proof: for $\sigma_0\in S$ a random linear $L:\mathbb F_2^r\to\mathbb F_2^k$, $k=\lceil\log_2M\rceil$, kills some $\sigma+\sigma_0$ ($\sigma\ne\sigma_0$) with expected count $(M-1)2^{-k}<1$; fix a good $L$ and pick $x_y\in\Phi^{-1}(L^{\mathsf T}y)$: the ratios $\tau_\sigma/\tau_{\sigma_0}$ restrict to the nontrivial characters $(-1)^{L(\sigma+\sigma_0)\cdot y}$, and [[S0423]] applies. This is the Fourier-granularity bound for integer-valued functions with $M$ Fourier coefficients, transplanted to stabilizer spans. Every single-flat real family is a character family (with $r=M-1$), so a counterexample to [[S0131]] or to $A(M)\le2\log_2M$ ([[S0384]]) on one flat needs a thin realised image $\Phi(A)\subsetneq\mathbb F_2^r$ containing no low-dimensional separating coset; [[S0127]] is the opposite extreme ($k=1$). The independence of the $\tau_\sigma$ required by [[S0423]] is automatic: with full image they are characters of $\mathbb F_2^r$ pulled back along a surjection, and in the general form the functionals $\psi_{\sigma_0}$ separate them.

## Evidence

`attacks/round26-towers/04-exchange-depth-growth.md` Theorem 2.2.

## History

- 2026-10-05 created in round 26 by agent 04 (route 04).
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 3): random-$L$ count, the character computation and the general coset form re-derived; Description notes that independence is automatic; [[S0125]] (refereed) moved from `related` to `uses`, since the equality clause of the Statement is its $a_{\max}(V_2^{\otimes m})=2m$. Tightness checked on $V_2^{\otimes2}$ (own computation, $a_{\max}=4$); 120 random full-image families on $\mathbb F_2^5$ ($r=3$, $M=2..8$) never exceed $2\lceil\log_2M\rceil$ for the exponent of $L_V/L_B$, tight at $M=2,4,8$ (`scripts/r29_25_flat.py 120 5`). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N36.md`): Minor. Random $L$, the character computation, the coset form and tightness all check. Route omits independence, which S0423 assumes; the card's Description supplies it in one line. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
