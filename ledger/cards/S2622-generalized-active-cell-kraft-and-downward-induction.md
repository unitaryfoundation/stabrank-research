---
id: S2622
aliases: [S2622]
kind: theorem
title: Generalized active-cell Kraft sum rule, unconditional arbitrary-mu0 downward induction, and phantom cluster cancellation
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2240, S2344, S2420, S2421, S2422, S2620, S2621]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S1908, S2107, S2149, S4030, S4031, S3971]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4031
tags: [Dicke, kraft-sum-rule, downward-induction, arbitrary-mu0, phantom-cluster, zero-vanishing, round31]
statement_sha: 086a0654167e73da
---

## Statement

In the setting of [[S2621]]:
1. **(Generalized Active-Cell Kraft Covering Law for Arbitrary $m = |T| \ge 1$):**
   Let $T \subseteq H$ be any flat-closed subset ($T = \overline{T}^H$) of size $|T| = m \ge 1$ such that $g_T^H \not\equiv 0$ on $A_T$ (in particular, any $T$ with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$). If $d = \dim A_T \ge T_* + 3(m-1) + \lceil \log_2(4|L|) \rceil$ and $2^{d - 3(m-1) - 2} > D_k(d)$, then the high boundary $U_T^H = \bigcup_{l \in H \setminus T} (A_T \cap A_l)$ satisfies
   $$|U_T^H| > \frac{1}{2} 2^{d - 3(m-1)}, \qquad \sum_{l \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_l)} > 2^{-3(m-1) - 1},$$
   and there exists at least one partner $l \in H \setminus T$ whose proper flat-closed superset $T'_l := \overline{T \cup \{l\}}^H \supsetneq T$ ($|T'_l| \ge m + 1$, $A_{T'_l} = A_T \cap A_l$) has relative codimension
   $$1 \le \mathrm{codim}_{A_T}(A_{T'_l}) \le 3(m-1) + \lceil \log_2(|H \setminus T|) \rceil + 1 \le 3m + \lceil \log_2 M \rceil - 2.$$
2. **(Unconditional Downward Induction Without Any $\mu_0 \le 6$ Barrier):**
   For **any** integer $\mu_0 \ge 1$, define recursively from $m = \mu_0 + 1$ down to $m = 1$:
   $$d_{\mathrm{cut}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}(m) := d_{\mathrm{cut}}(m+1) + 3(m-1) + \lceil \log_2 M \rceil + 2 \quad (1 \le m \le \mu_0),$$
   so $d_{\mathrm{cut}}(m) = T_* + \frac{3}{2}(\mu_0 - m)(\mu_0 + m - 1) + (\mu_0 - m + 1)(\lceil \log_2 M \rceil + 2)$. Assuming $2^{T_* - 2} > D_k(d_{\mathrm{cut}}(1) + 1)$, for every flat-closed subset $T \subseteq H$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$ satisfy $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$:
   $$\dim A_T > d_{\mathrm{cut}}(|T|) \implies g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = 0 \ \forall x \in A_T \quad \text{and} \quad (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset.$$
   In particular, for $|T| = \mu_0$, $U_T^H = A_T \cap \operatorname{Ov}_{\mu_0+1}(H)$, so whenever $|(A_T \cap \operatorname{Ov}_{\mu_0+1}(H)) \setminus U_{\le T_*}| \le (M - |L|) 2^{T_*}$ and $\dim A_T > d_{\mathrm{cut}}(\mu_0)$, we have $g_T^H \equiv 0$ on $A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.
3. **(Zero-Sum Phantom Cluster Cancellation on $A_{T'}$):**
   Whenever $T' \subseteq H$ satisfies $g_{T'}^H(x) = \sum_{l \in T'} c_l \tau_l(x) = 0$ identically for all $x \in A_{T'}$ ($A_{T'} \ne \emptyset$), the restricted phases $\{\tau_l|_{A_{T'}}\}_{l \in T'}$ are $\mathbb{C}$-linearly dependent on $A_{T'}$ ($\rho_{T'} \le |T'| - 1$, and $|T'_{\max}| \equiv 0 \pmod 2$ when $c_l \in \mathbb{Q}(i)$), and at **every** point $x \in A_{T'}$:
   $$t_H(x) = \sum_{l \in H} c_l \tau_l(x) \mathbf{1}_{A_l}(x) = \sum_{l \in H \setminus T'} c_l \tau_l(x) \mathbf{1}_{A_l}(x) \qquad \forall x \in A_{T'}.$$

## Description

Extends the single-flat Kraft covering sum rule (`S2240(3)`, $m=1$) and the downward-induction cell-vanishing theorem (`S2422(2)`) to arbitrary cell multiplicity $m = |T| \ge 1$ and arbitrary cutoff $\mu_0 \ge 1$ without any $\mu_0 \le 6$ restriction. Also establishes that any cell $T'$ where $g_{T'}^H \equiv 0$ on $A_{T'}$ acts as a zero-sum phantom cluster that cancels identically across all of $A_{T'}$.

## Evidence

Proved in `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md` (Section 3, Theorem 3.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X4.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 2 by Agent 17.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X4.md`): Wrong. The closed form for $d_{\mathrm{cut}}(m)$ is false for $2\le m\le\mu_0$: at $\mu_0=m=2$ it is 3 too small. The recursion and clauses 1, 2, 3 are correct. |
- 2026-10-30 attacks/round35-repair/W3-A-report.md: only the closed form in clause 2 is false (X4). Clause 1 is S4030, clause 2 with the recursion is S4031, clause 3 is S3971.
