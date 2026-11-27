---
id: S41650
aliases: [S41650]
kind: theorem
title: quantum functionals are exponentially lower semicontinuous - within tau (norm of g Psi / norm of g)^N of Psi^N, log F^theta is at least N (E^theta(g Psi normalised) - 2 tau log d) - 1, hence (F^theta)^flat = F^theta (given the literature inputs)
status: refereed
priority: archived
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561, S41640]
related: [S41575, S41578, S41643, S41648, S41658, S41565]
proofs: [attacks/round64-spectral-point/12-tiny-radius-spectral.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [asymptotic-spectrum, tensor, quantum-functionals, robust-regularisation, literature-input, round64]
lean:
statement_sha: f2a008e477c9a4a3
---

## Statement

Let $\theta$ be a probability vector on $\{A,B,C\}$ and $F^\theta$ the quantum functional of Christandl, Vrana and Zuiddam. For a unit three-party vector $t$ let $t_X$ be the marginal of $|t\rangle\langle t|$ at party $X$, $H$ the von Neumann entropy in bits, and $E^\theta(t)=\sum_X\theta_XH(t_X)$. A local map is $g=g_A\otimes g_B\otimes g_C$, with $\|g\|=\prod_X\|g_X\|_{\rm op}$.

Inputs quoted from the literature, not reproved:

- (L1) $F^\theta$ is a spectral point of complex three-party tensors ([[S41561]]);
- (L2) $F^\theta(t)\ge2^{E^\theta(t)}$ for every unit $t$, and $\log_2F^\theta(t)=\sup_gE^\theta(gt/\|gt\|)$ over invertible local maps $g$;
- (L3) (Fannes-Audenaert) $|H(\rho)-H(\sigma)|\le\epsilon\log_2(D-1)+h(\epsilon)$ for states on $\mathbb C^D$ at trace distance $\epsilon\le1-\frac1D$, $h$ the binary entropy.

Granted (L1) to (L3): let $\Psi\in V=V_A\otimes V_B\otimes V_C$ be a unit vector, $d=\max_X\dim V_X$, $g$ a local map with $g\Psi\ne0$, $s=g\Psi/\|g\Psi\|$, $\kappa=\|g\|/\|g\Psi\|$ and $0<\tau\le\frac14$. Then for every $N\ge1$ and every $U\in V^{\otimes N}$:
$$\|U-\Psi^{\otimes N}\|\le\tau\,\kappa^{-N}\ \Longrightarrow\ \log_2F^\theta(U)\ge N\big(E^\theta(s)-2\tau\log_2d\big)-1 .$$
Consequently $(F^\theta)^\flat=F^\theta$ in the sense of [[S41640]]: every unit $\Psi$ is exponentially robust at every level $b<F^\theta(\Psi)$.

## Description

What it says. For the quantum functionals the value survives on a ball of radius $2^{-BN}$ around $\Psi^{\otimes N}$, with the explicit rate $B=\log_2(\|g\|/\|g\Psi\|)$ for any local map $g$ that moves $\Psi$ to a point whose own marginal entropies certify the level: every rate $B>\inf\{\log_2\kappa(g,\Psi):E^\theta(\widehat{g\Psi})>\log_2b\}$ works. If $E^\theta(\Psi)>\log_2b$ already (for instance at a locally maximally mixed point) then $g=1$ and the radius is a constant; this is the Fannes mechanism of the constant-radius discussion in [[S41575]].

Proof. Put $u'=\|g\Psi\|^{-N}g^{\otimes N}U$; then $\|u'-s^{\otimes N}\|\le\tau$ and the normalised $u$ is within $2\tau$ of $s^{\otimes N}$. Partial traces contract the trace distance, so each marginal of $u$ is within $2\tau\le\frac12$ of $s_X^{\otimes N}$; both marginals live in dimension at most $d^N$, and (L3) gives $H(u_X)\ge NH(s_X)-2\tau N\log_2d-1$. Then $F^\theta(U)\ge F^\theta(g^{\otimes N}U)=F^\theta(u)\ge2^{E^\theta(u)}$ by monotonicity, scale invariance and (L2). The corollary chooses $g$ by the second half of (L2); small $N$ are covered by closedness of sublevel sets.

Example. $\Psi_\lambda=\sqrt\lambda|000\rangle+\sqrt{1-\lambda}|111\rangle$, $g=\mathrm{diag}(\sqrt{(1-\lambda)/\lambda},1)$ at one party: $\kappa=(2\lambda)^{-1/2}$, so every $U$ within $\tau(2\lambda)^{N/2}$ of $\Psi_\lambda^{\otimes N}$ has $F^\theta(U)\ge2^{(1-2\tau)N-1}$ for every $\theta$. The rate is of the order of the sharp two-party threshold of [[S41648]].

Same picture for the other explicit functionals (pointer, proved there, not refereed): gauge points (flattening ranks) keep their value within $\sigma^N$, $\sigma$ the smallest nonzero singular value of the flattening (Weyl; Proposition 3.3); support-determined functionals within $\mu^N$, $\mu$ the smallest nonzero entry (Proposition 3.7); and in general any minorant $f\le\log_2\phi$ that is continuous at one point of the orbit gives $\phi^\flat(\Psi)\ge2^{f_0}$ (Proposition 3.6).

What it is for. Every explicitly known spectral point of complex three-party tensors has $\phi^\flat=\phi$, and none of them has a gap ([[S41578]]): marginal spectra cannot see a value above $2^{n/3}$. So a countermodel to the tiny-radius gap needs a new kind of functional, and a proof of it for a strict-gap point ([[S41565]]) needs a new continuous tripartite minorant, needed at one point of the orbit only.

Limits. Conditional on (L1) to (L3). Open: whether every spectral point, or asymptotic rank above the flattening ranks, is exponentially lower semicontinuous. A proof from the axioms that is uniform in the spectral point would give asymptotic subrank $n^{1-\eta}$ on an open set of $n\times n\times n$ tensors (Proposition 3.9 of the pointer, not refereed, not carded).

## Evidence

`attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Sections 3.2 to 3.4 and 3.6 (Theorem 3.4, Corollary 3.5; Propositions 3.3, 3.6, 3.7, 3.9).

Literature: Christandl, Vrana and Zuiddam, universal points in the asymptotic spectrum of tensors (quantum functionals); Fannes-Audenaert continuity of the entropy.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (round 64, wave 2, proposed id kept; Theorem 3.4 with Corollary 3.5). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim B5: "Correct, conditional on two literature inputs", which the referee confirmed from memory and not from the papers. The inputs are therefore written into the Statement as (L1) to (L3), and what is refereed is the derivation from them. The referee notes a notational clash: the authors' $E^\theta$ is the maximum over the moment polytope, here $E^\theta(t)$ is the marginal-entropy value at $t$. Novelty unchecked.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
