---
id: S3406
title: "M = 8 Corank-1 (rho_0 = 7) Single-Direction Invariant Factor and Congruence Reduction"
kind: proposition
status: deprecated
referees: []
priority: high
tags: [single-flat-log-law, mod-2-fibres, corank-1, smith-normal-form, M8]
uses: [S2162, S2462, S2901, S3402, S3403]
related: [S1908, S2107, S2108, S0100, S4370]
proofs: [attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4370
statement_sha: 388fa02c11082222
---

## Statement

Let $M = 8$ and suppose $\rho_{\max} = \rho_0 = 7$ on $F_0 = K$, with primitive integer nullvector $w_0 \in \mathbb{Z}^8$ ($\gcd(w_0) = 1$, $\sum_{l=1}^8 (w_0)_l = 0$). Choose $l_* \in I_{\mathrm{odd}}(w_0)$ (so $(w_0)_{l_*} \in R^\times$ in $R = \mathbb{Z}_{(2)}[i]$ by `S3402`), and let $A_7 \in (\{1\} \times \{\pm 1\}^6)^{|K| \times 7}$ be the complementary rank-7 real $\{\pm 1\}$-submatrix on $F_0 = K$. Then:

1. **(Universal $v_2(d_6) = 1$ on All 37 Maximal Rank-7 $k = 4$ Dual Sets):** Across all 37 sorted orbits of maximal rank-7 dual sets $P_z = \{p \in \mathbb{F}_2^6 : p \cdot z \equiv 0 \pmod 8\}$ ($|P_z| \in \{7, 8\}$) classified in `S2162`, the $7$-column evaluation matrix $N_{P_z} \in (\{1\} \times \{\pm 1\}^6)^{|P_z| \times 7}$ has 2-adic Smith normal form exponents
   $$\mathrm{snf}_2(N_{P_z}) = (0, 1, 1, 1, 1, 1, 4),$$
   so its first six invariant factors satisfy $v_2(d_1) = 0$ and $v_2(d_2) = \dots = v_2(d_6) = 1$ ($\varpi^2$), while only the single 7th invariant factor along the subflat dual vector $z$ has $v_2(d_7) = 4$.
2. **(Character-Ray Spanning on $F_0 = K$):** By `S2162`, $\epsilon_{\mathrm{char}}(A_7) \le 4$, so for $c' = c - (w_0)_{l_*}^{-1} c_{l_*} w_0$, the fibre projection $t'_0 = \mathbf{1}_K t'$ satisfies $\varpi^4 t'_0 \in L_S(V)$.
3. **(Congruence Reduction for $\epsilon_0 \in \{1, 2\}$ at $M = 8$):** Whenever $\max v_2(\mathrm{SNF}(A_7)) = \epsilon_0 \in \{1, 2\}$ ($2^{\epsilon_0} c' \in R^8$), `S3403` yields $\varpi^{2\epsilon_0 - 1} \alpha S(x) \in R$ for all $x \in A$ and $\varpi^{2\epsilon_0 - 2} \alpha(S(x_a + y) - S(x_a + y')) \in R$ for all $a \in W, y, y' \in K$, closing all configurations with $\min_{x:S(x)\ne 0} v_\varpi(S(x)) \le 7 - 2\epsilon_0$ or intra-fibre variation $v_\varpi(S(x_a + y) - S(x_a + y')) \le 8 - 2\epsilon_0$.

## Proof Sketch

(1) is verified exhaustively over all 37 maximal rank-7 dual sets $P_z$ in Section 4 of `scripts/r32_08_corank1_m7_m8_check.py`. (2) follows from `S2162`, and (3) follows from `S3403`. See Proposition 6.1 of `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 08, Agent 08): verdict Overclaimed: restates S2901(1); $\varepsilon_{\mathrm{char}}(A_7)\le4$ unsupported when $\varepsilon(A_7)=6$
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 08 names S3224 only as the source of the open regime; no step invokes it; stays stated.
- 2026-10-30 round 35 flag: attacks/round35-repair/W3-E-report.md says clause (2) makes the same failed lift as S2900(3).
- 2026-10-31 Clause 2 false: $\mathbf 1_Kt'\notin V$ on an explicit family. Clauses 1, 3 are S4370, clause 1 proved by hand; attacks/round38-prove/P06-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q11.md` confirmed the rejection of the sealed text.
