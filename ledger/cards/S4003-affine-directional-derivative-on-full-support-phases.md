---
id: S4003
aliases: [S4003]
kind: lemma
title: Affine directional derivative of a Pauli contraction on a full-support phase
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S4000]
assumes: []
concludes: []
related: [S3185, S2620]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-61]
referees: [attacks/round37-referee/referee-R07.md]
superseded_by:
tags: [Dicke, directional-derivative, even-swap-contraction, round35]
statement_sha: 1e61432580362e60
---

## Statement

Let $S$, $g$, $J$, $\mathcal{E}_{g,J}$ be as in [[S4000]], and let $\tau$ be a Clifford phase on all of $\mathbb{F}_2^S$: $\tau(y) = \omega\, i^{\sum_r \lambda_r y_r}(-1)^{q(y)}$ with $|\omega| = 1$, $\lambda_r \in \mathbb{Z}/4$ and $\deg_{\mathbb{F}_2} q \le 2$. Then there are $\eta \in \mu_4$ and $\alpha \in \mathbb{F}_2^{S \setminus J}$ with
$$\overline{\tau(0_J, z)}\,(g\tau)(0_J, z) = \eta\,(-1)^{\alpha\cdot z} \qquad \forall z \in \mathbb{F}_2^{S\setminus J}.$$
Writing $\beta(z) := \tau(0_J,z)$ and $[\alpha\cdot z] \in \{0,1\}$ for the bit, it follows that $\mathcal{E}_{g,J}\tau = \beta\cdot(1 - \eta(-1)^{\alpha\cdot z})$, so:

1. if $\alpha = 0$, $\eta = 1$: $\mathcal{E}_{g,J}\tau \equiv 0$;
2. if $\alpha = 0$, $\eta \ne 1$: $\mathcal{E}_{g,J}\tau = (1-\eta)\beta$, full support;
3. if $\alpha \ne 0$, $\eta = \pm i$: $\mathcal{E}_{g,J}\tau = (1-\eta)\,\eta^{[\alpha\cdot z]}\beta$, full support;
4. if $\alpha \ne 0$, $\eta = \pm 1$: $\mathcal{E}_{g,J}\tau = 2\beta\,\mathbf{1}_{\{\alpha\cdot z = b\}}$, where $(-1)^b = -\eta$.

## Description

Route Theorem 6.1(3), with one notation change: the route's "$(1-\eta_l)$ or $\varpi$" in the third case and its "$v_\varpi(2c_l) = v_\varpi(c_l)+2$" are replaced by the explicit factors. The sealed [[S3185]](3) is false: it says the operator on a full-support piece either annihilates it or cuts it to a hyperplane. Counterexamples (referee R19): $\tau \equiv 1$ with $\varepsilon = 1$ in that card's sign convention gives $2\tau$, full support; $\tau = i^{x_1}$ with $1 \in J$ gives a nowhere-zero factor. The route lists the third, surviving outcome, and so does this card (cases 2, 3). The card's "$(-1)^{\Delta_g q}$" also misses the $Z$ part and the $\mathbb{Z}_4$ part of $\tau$.

Proof. For $y = (0_J,z)$: $(g\tau)(y) = \varepsilon\, i^{a\cdot u}(-1)^{u\cdot(y+a)}\tau(y+a)$. Now $(y_r \oplus a_r) - y_r = a_r(1 - 2y_r)$ gives $i^{\sum_r\lambda_r((y_r\oplus a_r)-y_r)} = i^{\lambda\cdot a}(-1)^{\sum_r\lambda_r a_r y_r}$, a constant in $\mu_4$ times a linear sign, and $q(y+a) \oplus q(y)$ is affine in $y$. The factor $\omega$ cancels. The four cases are read off from $1 - \eta(-1)^{\alpha\cdot z}$. In case 3, $1 - \eta(-1)^{[\alpha\cdot z]}$ equals $(1-\eta)\eta^{[\alpha\cdot z]}$, as both sides agree at the two values of the bit; $\eta^{[\alpha\cdot z]}$ is a Clifford phase.

Nothing here needs $k$, $J \subseteq C$ or even weight.

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 6.1(3) and its proof (checked line by line for this card).
- `attacks/round35-repair/referee-R19.md`, notes on S3185.

## History

- 2026-10-30 created in round 35 by agent W2-K, carding route Theorem 6.1(3) in place of S3185(3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R07.md`): Correct. Direct computation of $\overline{\tau} g\tau$ on $\{0_J\} \times \mathbb{F}_2^{S \setminus J}$ gives $\eta(-1)^{\alpha \cdot z}$; all four cases, including factors, check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
