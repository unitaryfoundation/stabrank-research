---
id: S3342
title: General m-Cell Leader-Pair Quadric-Atom Exclusion and Sub-Quadric Slicing
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, quadric-atoms, overlap-stratification, bent-cover, 5-overlap]
uses: [S2680, S2683, S2860, S2861, S2941, S3340, S3341, S3840]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3681
statement_sha: bc26711492d4c60d
---

## Statement

Let $m \ge 3$ and let $T = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ be any $m$-tuple whose top valuation tier has size $2$, so $e_1 = e_2 > e_3 \ge \dots \ge e_m \ge e_{\mathrm{sh}} + 1$. Let
$$
m_1 := |\{j \ge 3 : e_j = e_1 - 1\}|, \qquad m_2 := |\{j \ge 3 : e_j = e_1 - 2\}|.
$$
If $m_1 \ge 3$, then on $\Omega_T^\circ$ the subleaders at depth $e_1 - 1$ cannot cancel modulo $\varpi^2$ unless $m_1$ is odd (when $\ell_{12} = 1$) or even (when $\ell_{12} = 0$). More precisely, for every $m \ge 3$ with $m_1 \in \{0, 1, 2\}$, every $x \in \Omega_T^\circ$ satisfies the exact $\mathbb{F}_2$-linear/quadratic system:
$$
\ell_{12}(x) = m_1 \bmod 2, \qquad \beta_{12}(x) \oplus \bigoplus_{j \ge 3:\, e_j = e_1 - 1} \ell_{1j}(x) = (1 \oplus m_1 \oplus m_2) \bmod 2.
$$
Consequently, across all $m$-cells ($m \ge 3$) with leader pair $\{l_1, l_2\}$ and $m_1 \in \{0, 1, 2\}$, the pure cell $\Omega_T^\circ$ is confined to a single quadratic slice of $A_{12}$ of relative density $1/4$:
1. When $m_1 = 0$: $\Omega_T^\circ \subseteq Q_{12}((-1)^{1+m_2}) \cap A_T$, avoiding the opposite quadric atom $Q_{12}((-1)^{m_2})$ completely.
2. When $m_1 = 1$ (let $l_3$ be the unique index with $e_3 = e_1 - 1$): $\Omega_T^\circ \subseteq \{x \in A_T : \ell_{12}(x) = 1,\ \beta_{12}(x) \oplus \ell_{13}(x) = m_2 \bmod 2\}$, avoiding both $Q_{12}(+1)$ and $Q_{12}(-1)$ completely.
3. When $m_1 = 2$ (let $l_3, l_4$ be the two indices with $e_3 = e_4 = e_1 - 1$): $\Omega_T^\circ \subseteq \{x \in A_T : \ell_{12}(x) = 0,\ \beta_{12}(x) \oplus \ell_{34}(x) = (1 \oplus m_2) \bmod 2\}$.

## Proof Summary

Dividing the $m$-term deep/shallow balance congruence by $u_{l_1}(x)$ and reducing modulo $\varpi^3$ eliminates all terms with $e_j \le e_1 - 3$. Each term with $e_j = e_1 - 2$ contributes $\varpi^2 u_{l_j}/u_{l_1} \equiv \varpi^2 \pmod{\varpi^3}$, summing to $m_2 \varpi^2 \pmod{\varpi^3}$. Each term with $e_j = e_1 - 1$ contributes $\varpi u_{l_j}/u_{l_1} \equiv \varpi + \varpi^2 \ell_{1j}(x) + \varpi^2 \pmod{\varpi^3}$. Combining with $1 + u_{l_2}/u_{l_1} \equiv \varpi(1 + \ell_{12}) + \varpi^2(\ell_{12} + \beta_{12}) \pmod{\varpi^3}$ and matching the $\varpi^1$ and $\varpi^2$ coefficients over $\mathbb{F}_2$ yields the universal formulas for $\ell_{12}(x)$ and $\beta_{12}(x)$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): counterexample at $e_1=e_{\mathrm{sh}}+2$, phases $(1,i,i)$; "density 1/4" unproved

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: lock false at $e_1=e_{\mathrm{sh}}+2$, holds at $+3$ for every $m_1$, linear part at $+2$; density 1/4 replaced by forcing inside $A_T$.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
