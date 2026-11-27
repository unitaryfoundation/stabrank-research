---
id: S2904
kind: theorem
title: "Single-flat log law at M=7 and M=8 via mod-2 fibre rank and nullspace reduction"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S0425, S0500, S0544, S2162, S2462, S2901, S2902, S3786, S3787, S3790, S3795, S4070, S4163]
assumes: []
concludes: []
related: [S2107, S4243, S4372]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [single-flat, log-law, deficient-rank-fibre, nullspace-elimination, M7, m8]
superseded_by: S4372
statement_sha: 7bad13588603e570
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_M)$ be a single-flat $\mu_4$ quadratic phase family on $A \cong \mathbb{F}_2^d$ with $M \in \{7, 8\}$ and maximum mod-2 fibre rank $\rho_{\max} := \max_{a \in W} \rho_a$.
1. **(Full-Rank Fibre Regime $\rho_{\max} = M$):** By `S2902`, $a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$ unconditionally.
2. **(Corank-1 Deficient-Rank Fibre Elimination $\rho_0 = M - 1$):** Suppose $F_0 = K$ has rank $\rho_0 = M - 1$, with 1D primitive integer nullspace $\ker_{\mathbb{Q}}(N_{F_0}^{\mathbb{R}}) = \mathbb{Q} w_0$ ($w_0 \in \mathbb{Z}^M$, $\gcd(w_0) = 1$, $\sum_{l=1}^M (w_0)_l = 0$) and cross-fibre vanishing combination $S(x) := \sum_{l=1}^M (w_0)_l \tau_l(x)$ ($S|_K \equiv 0$, $S \not\equiv 0$ on $A$). Choosing $l_* \in [M]$ with $(w_0)_{l_*} = \pm 1$ and setting $c' := c - \frac{c_{l_*}}{(w_0)_{l_*}} w_0$ ($c'_{l_*} = 0$), subflat character-ray reduction on $A_{M-1} = N_{F_0, -l_*}^{\mathbb{R}}$ (`S2162`, `S2900`, `S2901`, since $\epsilon_{\mathrm{char}}(P_z) = 4$ across all 8 maximal rank-6 sets at $k = 3$ and all 37 maximal rank-7 sets at $k = 4$) yields $\varpi^4 c' \in L_{\mathrm{char}}(V) \subseteq L_S(V)$ and $\varpi^4 c_{l_*} S(x) \in R$ for all $x \in A$. In particular, for every weight-2 duplicate relation $w_0 = e_j - e_k$ and every weight-4 Hadamard relation $w_0 = e_{j_1} - e_{j_2} - e_{j_3} + e_{j_4}$ on $K$, $\varpi^6 t \in L_S(V)$ and $a_{\max}(V) \le 6$.
3. **(Low-Rank Fibre Regime $\rho_{\max} \le 5$ and Code-Merging Reductions):** When $\rho_{\max} \le 5$, `S2903`(1) gives $4 \overline{\Lambda}_a \subseteq \Lambda_a$ ($\varpi^4$) on every fibre $F_a$ and $2 \overline{\Lambda}_a \subseteq \Lambda_a$ ($\varpi^2$) on every non-$H_4$ fibre (`S2464`), while Zero-Loss $r_{12} = 0$ hyperplane splits (`S2460`) and isotropic coset cluster decoupling (`S2461`, `S2466`) yield $a_{\max}(V) \le 6$.

## Proof

Claim (1) is `S2902`. For (2), on $F_0 = K$ we have $S|_K \equiv 0$, so $t|_K = A_{M-1} c'_{-l_*} \in R^K$. By `S2162` and `S2901`, all 8 maximal rank-6 dual sets at $k = 3$ and all 37 maximal rank-7 dual sets at $k = 4$ satisfy $\epsilon_{\mathrm{char}}(P_z) = 4$ with subflat atoms in $K$, so by `S2900`(3) subtracting a subflat character ray in $D_0^{-1} L_{\mathrm{char}}^{\mathrm{sub}}(\tilde{V}_0) \subseteq L_{\mathrm{char}}(V)$ clears $\varpi^4 c'$ into $R^M$, leaving $\varpi^4 c_{l_*} S(x) \in R$ on $A$. For $w_0 = e_j - e_k$, $\min_{x : S(x) \ne 0} v_\varpi(\tau_j(x) - \tau_k(x)) \in \{1, 2\} \le 2$, giving $\varpi^6 c_j \in R$. For $w_0 = e_{j_1} - e_{j_2} - e_{j_3} + e_{j_4}$, either $\min_{x : S(x) \ne 0} v_\varpi(S(x)) \le 2$ or $S(x) \in \{0, \pm 4, \pm 4i\}$ on $A$, where $\psi = \frac{1}{4} S \in S(V)$ absorbs $\varpi^4$ exactly as in `S2465` Subcase 2c. Claim (3) follows from `S2903`(1), `S2460`, `S2461`, and `S2464`. $\blacksquare$

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X3.md`): Gap. (2) at $\varepsilon(A_{M-1})\ge6$ rests on S2900(3), false as sealed; the $\varpi^4$ claim at $M=8$ would force $a_{\max}\le4$ on real $M=7$, in no card. (3) has no proof. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: (2) weight-4 and (3) unproved; S3795 is weaker than the cited Subcase 2c, S3787 adds (H); clause (1) is S2902, weight-2 is S3794.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: S2900(1) to S4070. Stays stated: the step of (2) that cites S2900(3) has no replacement, rays on $K$ need not lift to $A$.
- 2026-10-30 Uses clause 1 only, unchanged in S4163; card stays stated, attacks/round36-referee/Z9-report.md.
- 2026-10-31 Route 31 Theorem 3.2 never invokes S2221; clause 1 is S2902; edge dropped, card stays stated; attacks/round36-referee/Y8-report.md.
- 2026-10-31 Clause 3 fails at rank 5 on an explicit $M=7$ family; clause 2 has an undefined lattice and a false lift. Core: S2902, S3794, S3795, S4372; attacks/round38-prove/P06-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q11.md` confirmed the rejection, qualified: clause 3 fails through the dropped $H_4$-extended exception, and route 31 Lemma 3.1 itself is not refuted. S2902 keeps its Gap.
