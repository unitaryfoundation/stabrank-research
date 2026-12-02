---
id: S43104
aliases: [S43104]
kind: lemma
title: The L_n rank bound of S43102 is at most (omega - 2)/2 - its rate is positive only at a spectral point whose three distances sum to more than 2, so only if 2 x 2 matrix multiplication has asymptotic rank above 4
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-rectangular-exponent
uses: [S41561, S41572]
related: [S43102, S43103, S43101, S41562]
proofs: [attacks/auto-S41810-rectangular-exponent/README.md#01-proof]
referees: [attacks/auto-S41810-rectangular-exponent/referees.md#04-referee-s43104, attacks/auto-S41810-rectangular-exponent/referees.md#07-referee-s43104-second]
superseded_by:
tags: [asymptotic-spectrum, tensor, barrier, matrix-multiplication]
lean:
statement_sha: 6efca4ac34675299
---

## Statement

Let $\phi$ be a spectral point on the party set $\{A,B,C\}$ ([[S41561]]), let $a=\log_2(4/3)$, and put $\rho_\phi=a\,d_\phi(B,C)+\frac12\big(d_\phi(A,B)+d_\phi(A,C)\big)-1$. Then
$$\rho_\phi\ \le\ \frac12\big(d_\phi(A,B)+d_\phi(B,C)+d_\phi(C,A)-2\big)\ \le\ \frac12\big(\log_2\tilde R(E_{AB}\otimes E_{BC}\otimes E_{CA})-2\big).$$
In particular $\rho_\phi>0$ only if $\tilde R(E_{AB}\otimes E_{BC}\otimes E_{CA})>4$.

## Description

$\rho_\phi$ is the rate that [[S43102]] certifies with the spectral point $\phi$. The tensor $E_{AB}\otimes E_{BC}\otimes E_{CA}$ is $2\times2$ matrix multiplication and its asymptotic rank is $2^{\omega_{\mathbb C}}$, so the lemma says $\rho_\phi\le(\omega_{\mathbb C}-2)/2$: the route of [[S43102]] proves an exponential lower bound on stabilizer rank only through a proof that $\omega_{\mathbb C}>2$, and its rate is at most $\frac18$ if $\omega_{\mathbb C}=\frac94$.

Proof. With $\Sigma=d_\phi(A,B)+d_\phi(B,C)+d_\phi(C,A)$ one has $\rho_\phi=\frac12(\Sigma-2)-(\frac12-a)\,d_\phi(B,C)$, and $a<\frac12$, $d_\phi(B,C)\ge0$. By multiplicativity $2^\Sigma=\phi(E_{AB}\otimes E_{BC}\otimes E_{CA})$, which is at most the asymptotic rank by [[S41572]].

Consequences for choosing spectral points.
- The planar Euclidean points of [[S41562]] on three sites have $\Sigma=2$ (the three distances are the sides divided by half the perimeter), and so do the quantum functionals with $d(a,b)=\theta_a+\theta_b$. They give $\rho_\phi\le0$. The three-site points behind [[S41570]] therefore cannot be fed into [[S43102]]. (A point on four or more sites restricted to $A,B,C$ is not a three-party spectral point, so [[S43102]] does not apply to it as stated.)
- The exact criterion, noted by the first referee: by Strassen's duality $\sup_\phi\rho_\phi=\frac12\omega_{\mathbb C}(1,2a,1)-1$, so the route gives a positive rate if and only if $\omega_{\mathbb C}(1,2a,1)>2$, that is, if and only if the dual exponent of rectangular matrix multiplication is below $2a=0.830$. This is stronger than $\omega_{\mathbb C}>2$, and the bound $\frac12(\omega_{\mathbb C}-2)$ is not attained when $\omega_{\mathbb C}>2$.
- The loss term $(\frac12-a)\,d_\phi(B,C)$ favours points with a short $B$–$C$ distance. The point of [[S43101]] is the optimum for the weights $(a,\frac12,\frac12)$ if the claimed spectrum of matrix multiplication is right.

This is the analogue of clause (i) of [[S41572]] for the new route: there the method needs tensors of asymptotic rank above the local dimension, here it needs matrix multiplication itself to be hard.

## Evidence

`attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 7.

## History

- 2026-12-02 created with [[S43102]], so that the dependence of the new exponent on $\omega_{\mathbb C}>2$ is a card. Not yet refereed.
- 2026-12-02 two referees, fresh-context subagents working independently (`attacks/auto-S41810-rectangular-exponent/referees.md#04-referee-s43104` and `attacks/auto-S41810-rectangular-exponent/referees.md#07-referee-s43104-second`): both Correct. Only the first sentence of [[S41572]] is used, within its hypotheses. Status set to refereed. Description extended with the first referee's exact criterion and corrected on four-site points.
