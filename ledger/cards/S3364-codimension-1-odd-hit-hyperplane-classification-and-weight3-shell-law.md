---
id: S3364
aliases: [S3364]
kind: theorem
title: "Exact codimension-1 odd-hit hyperplane classification and generalized weight-3 shell coverage law on sunflower subflats"
status: refereed
priority: archived
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S3360, S3363, S3951, S3952]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-23]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N66.md]
tags: [Dicke, sunflower-subflat, codimension-1-classification, weight-3-shell, tripartite-bound, round32]
statement_sha: 817ddc5406c5dfd8
---

## Statement

In the setting of `S3363`, let $A_l \subseteq \mathbb{F}_2^n$ have petal hit set $I_l \subseteq [p]$ ($s_l = |I_l|$), missed set $J_l = [p] \setminus I_l$, and syndrome rank $\rho_l = \mathrm{rank}_{\mathbb{F}_2}\{u_{l, j} : j \in J_l\}$.
1. **(Exact Classification of All Codimension-1 Flat Intersections with $F_p$):** We have $\mathrm{codim}_{F_p}(F_p \cap A_l) = 1$ if and only if $1 \le s_l \le p - 1$ and $\rho_l = 1$ (i.e. all $p - s_l$ missed petals $j \in J_l$ share a single common non-zero syndrome $u_{l, j} = u_* \ne 0$), if and only if $W_l = \iota^{-1}(F_p \cap A_l)$ is the unique odd-hit affine hyperplane
   $$W_l = H_{I_l}^{\mathrm{odd}} := \left\{c \in \mathrm{Odd}(\mathbb{F}_2^p) : \sum_{i \in I_l} c_i \equiv 1 \pmod 2\right\} = \left\{c \in \mathrm{Odd}(\mathbb{F}_2^p) : \sum_{j \in J_l} c_j \equiv 0 \pmod 2\right\}.$$
   Whenever $\mathrm{codim}_{F_p}(F_p \cap A_l) = 1$, every pair of missed petals $j_1, j_2 \in J_l$ satisfies $x_{j_1} + x_{j_2} = \mathbf{1}_{P_{j_1}} + \mathbf{1}_{P_{j_2}} \in \mathrm{dir}(F_p \cap A_l) \subseteq \mathrm{dir}(A_l)$.
2. **(Type $(2, 1)$ Forbidden Law and Exact Weight-3 Shell Decomposition for Arbitrary $s_l \in [0, p]$):** On the weight-3 outside shell $Y_3(F_p) = \{x_{i_1} + x_{i_2} + x_{i_3} : 1 \le i_1 < i_2 < i_3 \le p\} = \iota(\Lambda_3(\mathbb{F}_2^p)) \subseteq F_p \cap \Lambda_{3k - 2r}$ of size $\binom{p}{3}$, let $a_v := |\{j \in J_l : u_{l, j} = v\}|$ for $v \in \mathbb{F}_2^{c_l} \setminus \{0\}$ ($\sum_{v \ne 0} a_v = p - s_l$). Then:
   - **(Zero Type $(2, 1)$ Coverage):** For every pair $i_1, i_2 \in I_l$ ($i_1 < i_2$) and every missed petal $j_3 \in J_l$, $u_{l, i_1} + u_{l, i_2} + u_{l, j_3} = u_{l, j_3} \ne 0$, so $x_{i_1} + x_{i_2} + x_{j_3} \notin A_l$ universally (all $\binom{s_l}{2}(p - s_l)$ Type $(2, 1)$ triples are $100\%$ disjoint from $A_l$);
   - **(Exact Three-Part Weight-3 Count and Tripartite Upper Bound):**
     $$\big|A_l \cap Y_3(F_p)\big| = \binom{s_l}{3} + s_l \sum_{v \ne 0} \binom{a_v}{2} + \sum_{\substack{\{v_1, v_2, v_3\} \\ v_1 + v_2 + v_3 = 0}} a_{v_1} a_{v_2} a_{v_3} \le \binom{s_l}{3} + s_l \binom{p - s_l}{2} + \left(\frac{p - s_l}{3}\right)^3.$$

## Description

Classifies all codimension-1 flat intersections $F_p \cap A_l$ on any $p$-sunflower hull $F_p$ as the unique odd-hit hyperplanes $H_{I_l}^{\mathrm{odd}} = \{\sum_{i \in I_l} c_i \equiv 1 \pmod 2\}$ ($1 \le s_l \le p - 1$, $\rho_l = 1$), and establishes the exact 3-part formula for $|A_l \cap Y_3(F_p)|$ across arbitrary $s_l \in [0, p]$, proving in particular that no Type $(2, 1)$ triple ($2$ hit petals and $1$ missed petal) ever lies in $A_l$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 2 (Theorem 2.3) and verified in `scripts/r32_06_sunflower_ov4_w_pullback_check.py`.

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06); every step checked. Remark: codim-1 iff $\rho_l=1$; inherits S3121(3)
- 2026-10-30 attacks/round35-repair/succ-07-report.md: uses at most the setting and clause (1) of S3362, so re-pointed to S3703; status `refereed` unaffected.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: the tripartite bound is applied to the missed petals, a sub-sunflower, so S3120 is dropped and S3121 goes to S3951, S3952.
- 2026-10-30 Conclusions of S2842 unchanged in S4156; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N66.md`): Minor. Third leg of the iff needs $\emptyset \ne I_l \ne [p]$, which "hyperplane" supplies. Route's max $abc$ step ignores several triples of classes; S3952 on the missed sub-sunflower repairs it. |
- 2026-10-31 Per attacks/round36-referee/referee-N66.md, these are not needed, since S3360(1) gives the weight of $Y_3$; S3360, S3363, S3951, S3952 carry the proof.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
