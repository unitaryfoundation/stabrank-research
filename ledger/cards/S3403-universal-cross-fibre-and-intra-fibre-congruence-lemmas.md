---
id: S3403
title: "Universal Cross-Fibre (varpi^1 Bonus) and Intra-Fibre Difference (varpi^2 Bonus) Congruence Lemmas"
kind: lemma
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N107.md]
priority: archived
tags: [single-flat-log-law, mod-2-fibres, congruence-upgrade, gaussian-integers]
uses: [S2462, S3402]
related: [S1908, S2107, S0100]
proofs: [attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: eabe4abc20957100
---

## Statement

Let $t = \sum_{l=1}^M c_l \tau_l \in L_V = V \cap R^A$ ($0 \in K = F_0$, $\tau_l(0) = 1$). Let $w_0 \in \mathbb{Z}^M \setminus \{0\}$ ($\gcd(w_0) = 1$) be an integer nullvector of $N_{F_0}^{\mathbb{R}}$, so $S(x) := \sum_{l=1}^M (w_0)_l \tau_l(x)$ satisfies $S|_K \equiv 0$. Choose $l_* \in I_{\mathrm{odd}}(w_0)$ (so $(w_0)_{l_*} \in R^\times$ by `S3402`), set $\alpha := (w_0)_{l_*}^{-1} c_{l_*}$, $c' := c - \alpha w_0$, and $t' := \sum_{l=1}^M c'_l \tau_l = t - \alpha S$. Suppose $2^{\epsilon_0} c' = \varpi^{2\epsilon_0} c' \in R^M$ for an integer $\epsilon_0 \ge 1$. Then:

1. **(Cross-Fibre Congruence — Universal $\varpi^1$ Bonus):** For every $x \in A$,
   $$\varpi^{2\epsilon_0 - 1} t'(x) \in R \quad \text{and} \quad \varpi^{2\epsilon_0 - 1} \alpha S(x) \in R \qquad (\forall x \in A).$$
   In particular, $\epsilon_0 = 1 \implies \varpi^1 \alpha S(x) \in R$, and $\epsilon_0 = 2 \implies \varpi^3 \alpha S(x) \in R$.
2. **(Intra-Fibre Difference Congruence — Universal $\varpi^2$ Bonus):** For every mod-2 fibre $F_a = x_a + K$ ($a \in W$) and every pair of points $y, y' \in K$,
   $$\varpi^{2\epsilon_0 - 2}\bigl(t'(x_a + y) - t'(x_a + y')\bigr) \in R \quad \text{and} \quad \varpi^{2\epsilon_0 - 2} \alpha \bigl(S(x_a + y) - S(x_a + y')\bigr) \in R \qquad (\forall a \in W, \; \forall y, y' \in K).$$
   In particular, $\epsilon_0 = 1 \implies \alpha(S(x_a + y) - S(x_a + y')) \in R$, and $\epsilon_0 = 2 \implies \varpi^2 \alpha(S(x_a + y) - S(x_a + y')) \in R$.
3. **(Exact $\ell^1$-Split Valuation Bound):** On any mod-2 fibre $F_a = x_a + K$, $\mathrm{Re}(S(x)) = \sum_{l \in J_0(a)} (w_0)_l \tau_l(x)$ and $\mathrm{Im}(S(x)) = -i \sum_{l \in J_1(a)} (w_0)_l \tau_l(x)$, so for all $x \in A$:
   $$|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le \sum_{l=1}^M |(w_0)_l| = L^1(w_0).$$

## Proof Sketch

For (1), $t'(0) = t(0) \in R$ and $\tau_l(x) - 1 \in \varpi R$ for all $x \in A$, so $2^{\epsilon_0} t'(x) = 2^{\epsilon_0} t'(0) + \sum_l (2^{\epsilon_0} c'_l)(\tau_l(x) - 1) \in \varpi R$. For (2), on $F_a = x_a + K$, $\tau_l(x_a + y) - \tau_l(x_a + y') \in 2 R = \varpi^2 R$, so $2^{\epsilon_0}(t'(x_a + y) - t'(x_a + y')) \in \varpi^2 R$. See Lemma 4.1 and Theorem 5.2 of `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 08, Agent 08); every step checked. Remark: every step checked; item (3) lives in Thm 5.2 not Lemma 4.1
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 08 never cites S2900 in a proof; the congruences are elementary; edge dropped, status unchanged.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N107.md`): Minor. All three clauses check. The hypothesis writes $2^{\epsilon_0}c'=\varpi^{2\epsilon_0}c'$, false as an equality since $2=-i\varpi^2$; the proof reads it as membership up to a unit. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
