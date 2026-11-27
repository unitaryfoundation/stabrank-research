---
id: S2466
kind: proposition
title: "Single-flat code-merging, full-rank mod-2 fibre, and isotropic coset reductions at M=7, 8"
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0425, S0500, S0544, S2162, S2164, S2262, S2460, S2461, S2462, S2465]
assumes: []
concludes: []
related: [S2107]
proofs: [attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: []
tags: [single-flat, M7, m8, code-merging, mod2-fibre, isotropic-coset]
superseded_by: S3787
statement_sha: 3e6233b5e9740f73
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_M)$ be the span of $M \in \{7, 8\}$ linearly independent full-support quadratic phase states on a single flat $A \cong \mathbb{F}_2^d$.

1. **(Full-Rank Mod-2 Fibre Bound at $M=7, 8$):** If at least one mod-2 fibre $F_a = L^{-1}(a) = x_a + K$ has rank $\rho_a = M$, then
   $$a_{\max}(V) \le e_B(V) \le s_{\mathbb{R}}(M) \le 8,$$
   and if $N_{F_a}^{\mathbb{R}}$ is Hadamard-free (no $8 \times 8$ or $7 \times 7$ Hadamard-minor pattern, as in `S2162`), then $a_{\max}(V) \le e_B(V) \le 6 = 2\lceil\log_2 M\rceil$.
2. **(Zero-Loss $r_{12} = 0$ Hyperplane Split at $M=7$):** If $B_1 = B_2$ on $\mathbb{F}_2^d$ ($\tau_2(x) = \zeta(-1)^{\ell(x)}\tau_1(x)$, $\ell \ne 0$) and $\tau_1, \tau_3, \dots, \tau_7$ are linearly independent on at least one of the two hyperplanes $H_b = \{\ell = b\}$ ($b \in \{0,1\}$) with $e_B(V|_{H_b}) \le 6$ (which holds for all Case 1, Subcase 2a, Subcase 2b, and non-$H_4$ Case 2c/3 configurations of `S2465`), then $a_{\max}(V) \le 6$.
3. **(Isotropic Coset Decoupling Bound for $M \le 8$):** Suppose $\tau_1, \dots, \tau_M$ ($M \le 8$) share a common isotropic subspace $U \le \mathbb{F}_2^d$ (`S2164`, `S2262`, guaranteed with $\dim U \ge 1$ whenever $d \ge 2M - 1$ by the Dickson/Warning common-zero theorem) such that $U \le \bigcap_\alpha \bigcap_{l,l' \in I_\alpha} \mathrm{rad}(B_l - B_{l'})$, where $\{I_\alpha\}_{\alpha=1}^s$ ($s \le 2$) is the character partition on $U$, and each cluster has size $|I_\alpha| \le 4$ (or $|I_\alpha| \le 6$ when $s = 1$). Then
   $$a_{\max}(V) \le 2\lceil\log_2 s\rceil + \max_{1 \le \alpha \le s} a_{\max}(V_\alpha) \le 6.$$

## Proof

1. By `S2462`(3), $\rho_a = M$ implies $a_{\max}(V) \le e_B(V) \le s_{\mathbb{R}}(M)$. By `S0544`, $s_{\mathbb{R}}(7) = s_{\mathbb{R}}(8) = 8$, and if $N_{F_a}^{\mathbb{R}}$ has $\epsilon(N_{F_a}^{\mathbb{R}}) \le 8$ (no $\det/m$ quotient equal to $16$, i.e. avoiding the $H_8$ pattern of `S2162`), then $\varpi^6 D_a c \in R^M \implies \varpi^6 c \in R^M$.
2. Immediate from `S2460`(3) applied to the $6$-state restriction $\tau_1|_{H_b}, \tau_3|_{H_b}, \dots, \tau_7|_{H_b}$ and `S2465`.
3. Immediate from `S2461`(2), since for $s = 2$ and $|I_\alpha| \le 4$ we have $e_U \le 2\lceil\log_2 2\rceil = 2$ and $a_{\max}(V_\alpha) \le 4$ by `S0425`, giving $a_{\max}(V) \le 2 + 4 = 6$ (and for $s = 1, |I_1| \le 6$, `S2465` gives $a_{\max}(V) \le 6$). $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R02.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R02.md`): Wrong. Clause 1: $s_{\mathbb R}(8)\le8$ is false, $s_{\mathbb R}(8)=10$ (S2221, explicit matrix below). Clause 3 rests on the false S2461(2). Clause 2's implication holds. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: $s_{\mathbb R}(8)=10$ (S2221) refutes clause 1; clause 2 is covered by S3786, clause 3 by the last sentence of S3787; Evidence in attacks/round35-repair/referee-R02.md.
