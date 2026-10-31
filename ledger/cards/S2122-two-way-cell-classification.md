---
id: S2122
aliases: [S2122]
kind: theorem
title: "Complete classification of 2-way overlap cells for 0/1 targets"
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S2100]
assumes: []
concludes: []
related: [S2120, S2121, S2123, S2124, S2126, S0663, S1040, S1901]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by: S4190
tags: [zero-one-target, two-way-cell, local-rank, valuation-pinning, cell-classification]
statement_sha: 35c16fdee24bd7dc
---

## Statement

Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ and let $T = \{1, 2\} \in \mathcal{T}$ be a realised $2$-way cell ($C_T \ne \emptyset$) with $b_1, b_2 \ne 0$. Write $\omega(x) = \tau_2(x)/\tau_1(x) \in \mu_4$ on $C_T$, and partition $C_T = C_T^{(0)} \sqcup C_T^{(1)}$ where $C_T^{(\nu)} = \{x \in C_T : t(x) = \nu\}$.

1. **(Local rank $\rho_T = 1$, i.e. $\omega(x) \equiv \omega_0 \in \mu_4$ constant on $C_T$):**
   Then $t|_{C_T}(x) = (b_1 + b_2 \omega_0)\tau_1(x) \in \{0,1\}$, which splits into two subcases:
   - **(1a) Cancellation cell ($C_T^{(1)} = \emptyset$):** $t|_{C_T} \equiv 0$ and $b_1 + b_2 \omega_0 = 0$. Here $\tau_1|_{C_T}$ and $\tau_2|_{C_T} = \omega_0 \tau_1|_{C_T}$ may be arbitrary (possibly non-constant) Clifford phases on $C_T$, and $v_\varpi(b_1) = v_\varpi(b_2)$ is unrestricted by $C_T$ alone ($\epsilon_T(V, t) = 0$).
   - **(1b) Constant-sum cell ($C_T^{(1)} \ne \emptyset$):** $t|_{C_T} \equiv 1$ on all of $C_T$, $b_1 + b_2 \omega_0 = u \in \mu_4$, and both $\tau_1|_{C_T} \equiv u^{-1}$ and $\tau_2|_{C_T} \equiv \omega_0 u^{-1}$ are constant on $C_T$ ($\epsilon_T(V, t) = 0$).

2. **(Local rank $\rho_T = 2$, i.e. $\tau_1|_{C_T}$ and $\tau_2|_{C_T}$ linearly independent on $C_T$):**
   Then $C_T^{(1)} \ne \emptyset$ ($t|_{C_T} \not\equiv 0$), $\omega|_{C_T^{(0)}}$ takes at most one value, and on $C_T^{(1)}$ each level set $L_\zeta = \{x \in C_T^{(1)} : \omega(x) = \zeta\}$ ($\zeta \in \mu_4$) has $\tau_1|_{L_\zeta} \equiv (b_1 + b_2\zeta)^{-1}$ constant. Moreover, up to replacing $s_1, s_2$ by $\mu_4$-multiples (and swapping indices if needed), $(b_1, b_2)$ belongs to one of three canonical families:
   - **(2a) Sieve / half-sum cell (local depth $2$):** $(b_1, b_2) = (1/2,\ 1/2)$, so $v_\varpi(b_1) = v_\varpi(b_2) = -2$ and $\epsilon_T(V, t) = 2$. On $C_T$, $\tau_1(x) \in \{1, \tau_0\}$ with $\tau_2(x) = 1$ on $\{x \in C_T : \tau_1(x) = 1\} = C_T^{(1)}$ and $\tau_2(x) = -\tau_0$ on $\{x \in C_T : \tau_1(x) = \tau_0\} = C_T^{(0)}$.
   - **(2b) Gaussian split cell (local depth $1$):** $(b_1, b_2) = (\frac{1-i}{2},\ \frac{1+i}{2})$, so $v_\varpi(b_1) = v_\varpi(b_2) = -1$ and $\epsilon_T(V, t) = 1$. On $C_T$, $\omega(x) \in \{1, i, -i\}$, with $t(x) = 1$ on $\{\omega = 1\}$ (where $\tau_1 = \tau_2 = 1$) and on $\{\omega = i\}$ (where $\tau_1 = -i, \tau_2 = 1$), and $t(x) = 0$ on $\{\omega = -i\}$.
   - **(2c) Unit pair cell (local depth $0$):** $(b_1, b_2) = (-1 \pm i,\ 2 \mp i) \in (R^\times)^2$, so $v_\varpi(b_1) = v_\varpi(b_2) = 0$ and $\epsilon_T(V, t) = 0$, with $C_T^{(0)} = \emptyset$ ($t|_{C_T} \equiv 1$) and $|\omega(C_T)| = 2$.

   In all $\rho_T = 2$ cases, $v_\varpi(b_1) = v_\varpi(b_2) \in \{0, -1, -2\}$ ($2 b_1, 2 b_2 \in R$); if $b_1, b_2, \tau_1, \tau_2$ are real, only case (2a) occurs ($b_1 = b_2 = \pm 1/2$).

## Notes

Theorem 1.3 of `attacks/round30-structure/23-cell-01-rank.md`. Complete classification of $2$-way overlap cells for $0/1$ targets; underlies the Forced Cell-Constancy Dichotomy (`S2126`) on bridge forests.

**Referee Note (`27-referee23-poset-01-depth.md`):** In item (2a), on $C_T^{(1)} = O_T$ one has $(\tau_1(x), \tau_2(x)) = (1, 1)$ ($\omega(x) = 1$), while on $C_T^{(0)} = Z_T$ one has $\tau_2(x) = -\tau_1(x)$ ($\omega(x) = -1$ constant on $Z_T$, whereas $\tau_1(x) \in \mu_4$ itself may vary across $Z_T$).

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N38.md`, under this card.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.3): rank-1 and rank-2 cases verified. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N38.md`): Wrong. Explicit 1-qubit decompositions refute (2b), (2c) and $v(b_1)=v(b_2)$; a 2-qubit one refutes the phase clause of (2a). Route's (2c) has an algebra slip; sealed (2b) differs from the route. |
- 2026-10-30 Referee N38: (2c), the (2b) phases, the last sentence of (2a) and the valuation tie at depth 0 fail; $s_1=(1,-1)$, $s_2=(1,i)$, $b=(i,1-i)$. Successor S4190. attacks/round36-referee/Y3-report.md.
