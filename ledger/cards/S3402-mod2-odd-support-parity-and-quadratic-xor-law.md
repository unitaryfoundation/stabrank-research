---
id: S3402
title: "Mod-2 Odd-Support Parity and Quadratic XOR Law for Real Fibre Nullvectors"
kind: lemma
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N107.md]
priority: archived
tags: [single-flat-log-law, mod-2-fibres, quadratic-forms, parity-character, xor-law]
uses: [S2162, S2462]
related: [S1908, S2107, S0100]
proofs: [attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 4c0cd0fe2c4791a6
---

## Statement

Let $M \ge 2$, let $q_1, \dots, q_M : K \to \mathbb{F}_2$ ($q_l(0) = 0$) be quadratic boolean functions on $K \cong \mathbb{F}_2^m$, and let $w_0 \in \mathbb{Z}^M \setminus \{0\}$ ($\gcd(w_0) = 1$) satisfy $\sum_{l=1}^M (w_0)_l (-1)^{q_l(y)} = 0$ for all $y \in K$. Define the odd support $I_{\mathrm{odd}}(w_0) := \{l \in \{1, \dots, M\} : (w_0)_l \equiv 1 \pmod 2\}$. Then:

1. **(Exact Integer and Mod-2 Quadratic XOR Law on $K$):** Viewing $q_l(y) \in \{0, 1\} \subset \mathbb{Z}$, we have $\sum_{l=1}^M (w_0)_l = 0$ and
   $$\sum_{l=1}^M (w_0)_l q_l(y) = 0 \quad \text{in } \mathbb{Z} \qquad (\forall y \in K),$$
   whose mod-2 reduction yields the quadratic XOR identity
   $$\bigoplus_{l \in I_{\mathrm{odd}}(w_0)} q_l(y) = 0 \quad \text{in } \mathbb{F}_2 \qquad (\forall y \in K).$$
   Moreover, $|I_{\mathrm{odd}}(w_0)| \in \{2, 4, 6, \dots\}$ is an even positive integer $\ge 2$.
2. **(Unit Coordinate in $R = \mathbb{Z}_{(2)}[i]$ and Parity-Character Dependence):** For every $l_* \in I_{\mathrm{odd}}(w_0)$, $(w_0)_{l_*} \in R^\times$ is an invertible unit in $R = \mathbb{Z}_{(2)}[i]$, and on $F_0 = K$,
   $$(-1)^{q_{l_*}(y)} = \prod_{l \in I_{\mathrm{odd}}(w_0) \setminus \{l_*\}} (-1)^{q_l(y)} \qquad (\forall y \in K)$$
   is an explicit parity character of the remaining columns of $A_{M-1}$, so $\mathbf{1}_K \tau_{l_*} \in \mathcal{L}_{\mathrm{char}}(A_{M-1})$.
3. **(Intra-Fibre Mod-4 Divisibility Criterion):** On any mod-2 fibre $F_a = x_a + K$ ($a \in W$) with real/imaginary split $J_b(a) := \{l : a_l = b\}$ ($b \in \{0, 1\}$) and shifted quadratic forms $\tilde{q}_{a,l}(y) := B_{q_l}(x_a, y) \oplus q_l(y) \in \{0, 1\}$, let $S(x) := \sum_{l=1}^M (w_0)_l \tau_l(x)$. Then $2 \mid S(x_a)$ in $\mathbb{Z}[i]$ if and only if $|J_0(a) \cap I_{\mathrm{odd}}(w_0)|$ and $|J_1(a) \cap I_{\mathrm{odd}}(w_0)|$ are both even, and $S(x_a + y) \equiv S(x_a) \pmod{4\mathbb{Z}[i]}$ holds for all $y \in K$ if and only if
   $$\bigoplus_{l \in J_0(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) = 0 \quad \text{and} \quad \bigoplus_{l \in J_1(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) = 0 \qquad (\forall y \in K).$$

## Proof Sketch

Substitute $(-1)^{q_l(y)} = 1 - 2 q_l(y)$ into $\sum_l (w_0)_l (-1)^{q_l(y)} = 0$, divide by $2$, and reduce modulo $2$; on $F_a = x_a + K$, expand $\tau_l(x_a + y) - \tau_l(x_a) = -2\tau_l(x_a)\tilde{q}_{a,l}(y)$ on $J_0(a)$ and $J_1(a)$. See Lemma 3.1 of `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 08, Agent 08); every step checked. Remark: every step checked; notational slip
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 08 never cites S2900 in a proof; the fibre identities are S2462; edge dropped, status unchanged.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N107.md`): Minor. Clauses 1, 3 check. $A_{M-1}$ is undefined and the proof gives the character identity, not $L_{\rm char}$ membership; membership follows at once from $(w_0)_{l_*}\ne 0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
