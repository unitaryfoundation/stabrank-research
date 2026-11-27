---
id: S2162
aliases: [S2162]
kind: theorem
title: Real single-flat character sub-ray theorem: S0131 at M = 6 and S1908 at real mu = 7
status: refereed
priority: archived
date: 2026-04-14
round: attacks/round30-structure
uses: [S0100, S0420, S0544, S0710, S2100, S2101]
assumes: []
concludes: []
related: [S0131, S1908, S2107, S2160, S2161, S2220, S2221]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md]
referees: [attacks/round30-structure/28-referee25-general-mu-cells.md, attacks/round36-referee/referee-N38.md]
superseded_by:
tags: [single-flat, real-phases, m6, M7, S0131, S1908, character-rays]
statement_sha: 8a534e8b3b9164c9
---

## Statement

1. **(Exact real Smith ceiling at rank $7$):** For every rank-$7$ real $\{\pm 1\}$-matrix $N$, the highest Smith invariant factor over $R = \mathbb{Z}[i]_{(\varpi)}$ satisfies $v_\varpi(d_7(N)) \le 8$, so $s_{\mathbb{R}}(7) = 8$.
2. **(Full-support character sub-ray monotonicity):** For any real single-flat family $B = \{h_1 = \mathbf{1}_A, h_l = (-1)^{q_l}\mathbf{1}_A\}_{l=2}^M$ ($q_l(0) = 0$) on $A \cong \mathbb{F}_2^d$ with pattern image $P = \Phi(A) \subseteq \mathbb{F}_2^{M-1}$, every parity character $\chi_\alpha(p) = (-1)^{\alpha \cdot p}$ ($\alpha \in \mathbb{F}_2^{M-1}$) with $\chi_\alpha|_P \in \mathrm{col\_span}_{\mathbb{Q}}(N_P)$ pulls back to $(\Phi^*\chi_\alpha)\mathbf{1}_A = (-1)^{\sum_{l=2}^M \alpha_l q_l}\mathbf{1}_A \in \Sigma(V)$, and $P \subseteq Q \implies L_{\mathrm{char}}(Q) \subseteq L_{\mathrm{char}}(P) \subseteq L_S(V)$.
3. **(`S0131` at real $M = 6$ and `(L1)` / `S1908` at real $\mu = 7$):**
   - Every $6$-dimensional real single-flat stabilizer family (in any $n$) satisfies $\varpi^4 L_V \subseteq L_{\mathrm{char}}(V) \subseteq L_S(V)$, so $a_{\max}(V) \le 4 < 2\log_2 6$.
   - Every $7$-dimensional real single-flat stabilizer family (in any $n$) satisfies $\varpi^6 L_V \subseteq L_{\mathrm{char}}(V) \subseteq L_S(V)$, so $a_{\max}(V) \le 6 = 2\lceil\log_2 7\rceil$.
   - Consequently, every real-phase stabilizer basis $B$ of overlap multiplicity $\mu_B \le 7$ satisfies $\varpi^{2\lceil\log_2 \mu_B\rceil} L_V \subseteq L_S(V^{\mathrm{cell}})$, i.e., $r(V, V^{\mathrm{cell}}) \le 2\lceil\log_2 \mu_B\rceil$ ($r(V, V^{\mathrm{cell}}) \le 6$ at $\mu_B = 7$).

## Description

Proves three major results on real-phase stabilizer families:
1. Sharpens the naive Hadamard bound $s_{\mathbb{R}}(7) \le 10$ to $s_{\mathbb{R}}(7) = 8$ by factoring $2^6$ from any $7 \times 7$ $\{\pm 1\}$-minor and applying Williamson's bound $|\det B| \le 9$ for $6 \times 6$ $\{0, 1\}$-matrices (so $v_2(\det B) \le 3$ and $v_2(d_7) \le 9 - 5 = 4$).
2. Introduces the full-support quadratic character sub-lattice $L_{\mathrm{char}}(Q)$, which pulls back to genuine real quadratic stabilizer states $(-1)^{\sum \alpha_l q_l}\mathbf{1}_A \in \Sigma(V)$ for *every* quadratic realisation $\Phi$ with zero fibre conditions, and is monotone under $P \subseteq Q$.
3. Shows by exact dual enumeration (`scripts/r30_25_real_M7_char.py`) that all $8$ maximal rank-$6$ sets $P_z$ at $e = 6$ ($k = 3$) and all $37$ maximal rank-$7$ sets $P_z$ at $e = 8$ ($k = 4$) satisfy $\epsilon_{\mathrm{char}}(P_z) = 4$, settling `S0131` for all real single-flat spans at $M = 6$ ($a_{\max} \le 4$) and `S1908` for all real stabilizer bases at $\mu = 7$ ($r(V, V^{\mathrm{cell}}) \le 6$).

## Evidence

- Proved in `attacks/round30-structure/25-single-flat-thin-cells.md` (Proposition 1.8, Theorem 1.9) and `attacks/round30-structure/22-cell-closure.md` (Theorem 1.5).
- Scripts: `scripts/r30_25_real_M7.py`, `scripts/r30_25_real_M7_char.py`, `scripts/r30_25_real_M7_hard8.py`.

## History

- 2026-04-14 created in round 30 by agent 4 (route 25).
- 2026-10-15 refereed Correct by round 30 route 28 (attacks/round30-structure/28-referee25-general-mu-cells.md Section 1): proof and computational verification audited; extended to arbitrary subflat punctures in S2220 and real M=8 / mu <= 8 in S2221. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N38.md`): Correct. Clauses 1, 2 by hand, $s_{\mathbb R}(7)=8$ attained by hand; $M=6$ re-derived by hand; $M=7$ hand-proved for $|P_z|\le8$; $|P_z|\le8$ rests on a script read, not run. |
- 2026-10-30 Referee N38: S0741 is not invoked; S0425 enters only through S2100, S2101. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
