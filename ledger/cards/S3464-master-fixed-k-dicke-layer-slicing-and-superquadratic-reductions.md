---
id: S3464
title: Master Unconditional Fixed-k Dicke Layer-Slicing Hierarchy and Break-Even Threshold k_crit(mu_0) = 2 mu_0 + 1
kind: theorem
status: deprecated
referees: []
priority: high
tags: [2-adic, dicke-states, layer-slicing, fixed-k, break-even-threshold, superquadratic-reduction, writeup]
uses: [S0052, S0302, S0303, S0623, S3100, S3101, S3102, S3104, S3105, S3106, S3220, S3221, S3222, S3460, S3461, S3462, S3463]
related: [S0023, S0622, S2107, S3103]
proofs: [attacks/round32-krypton/11-writeup-2adic-flat-web-and-single-flat-log-law.md, writeup/flat_web_slicing_and_log_law.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S2942
statement_sha: c913bdd4ad2746a6
---

## Statement

Let $k \ge 3$ be a fixed odd integer, let $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition of $D_k^n$ on $\mathbb{F}_2^n$ of rank $M = \chi(D_k^n)$ with arbitrary coefficients $c_l \in \mathbb{Q}(i) \setminus \{0\}$. Set $a_N = \lceil\log_2\binom{n}{k}\rceil$, $e_{\max}(\mu_0) = 2 + \bar{e}_{\mathrm{acell}}(\mu_0) \in \{6, 6, 8, 8, 10, 10\}$ for $\mu_0 = 3, 4, 5, 6, 7, 8$, and
$$
T_*(\mu_0) := a_N - 1 + \left\lceil\frac{k(e_{\max}(\mu_0)+3)}{2}\right\rceil = k\log_2 n + O_{k,\mu_0}(1), \qquad D_k\big(T_*(\mu_0)\big) = \Theta_{k,\mu_0}\big((\log n)^k\big),
$$
with zero dependence on $E_{\max} = \max_l(-v_\varpi(c_l))$ (`S3100`).

1. **Unconditional Fixed-$k$ Layer-Slicing Master Inequality (`S3101`, `S3220`):** After canonical $\varpi^3$-normalization, spanning-tree 2-cell collapse (`S2343`), and inductive zero-crosstalk pruning of all high-dimension $m$-cells ($3 \le m \le \mu_0$, `S2942`, `S3000`), every active cell outside $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \cup U_{\le T_*(\mu_0)}$ has dimension $\le T_*(\mu_0) + O_{\mu_0}(1)$, yielding the unconditional inequality
   $$
   \binom{n}{k} \le \left(M + 2N_3^{\mathrm{low}} + \sum_{m=4}^{\mu_0} K_m^{\mathrm{act}}\, N_m^{\mathrm{low}}\right) D_k\big(T_*(\mu_0) + 2\big) + h_{\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k),
   $$
   where $N_m^{\mathrm{low}}$ is the number of active low-dimension $m$-cells ($\dim A_T \le T_*(\mu_0) + O(1)$) and $K_m^{\mathrm{act}} \le 2^{m-2}$ ($K_3^{\mathrm{act}} \le 2$, $K_4^{\mathrm{act}} \le 4$).
2. **Exact Break-Even Hierarchy $k_{\mathrm{crit}}(\mu_0) = 2\mu_0 + 1$ (`S3221`–`S3222`):** At overlap multiplicity cutoff $\mu_0$, the worst-case cell-count exponent $\binom{M}{\mu_0} = O(M^{\mu_0})$ is strictly beaten by the layer growth $\binom{n}{k} = \Theta(n^k)$ at the quadratic barrier $M = O(n^2)$ if and only if
   $$
   k \ge k_{\mathrm{crit}}(\mu_0) := 2\mu_0 + 1 \qquad \big(\text{since } M^{\mu_0}\big|_{M=n^2} = n^{2\mu_0} = o(n^{2\mu_0+1})\big).
   $$
   In particular:
   - At $\mu_0 = 3$, $k_{\mathrm{crit}}(3) = 7$: for $k = 7$, eliminating low-dimension 3-cells (`S3105`–`S3106`) reduces $\chi(D_7^n) = \omega(n^2)$ (and hence $\chi(T^{\otimes m}) = \omega(m^2)$ via `S0623`) to the $\operatorname{Ov}_4$ Polylogarithmic-Flat Covering Conjecture (`S3103`).
   - At $\mu_0 = 4$, $k_{\mathrm{crit}}(4) = 9$: for $k = 9$, eliminating low-dimension 3-cells and 4-cells gives $\chi(D_9^n) \ge \Omega(n^{9/4} / (\log n)^{9/4}) = \omega(n^2)$ outside $\operatorname{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*(4)}$.

## Proof

Synthesized with complete self-contained proofs in Section 6 (Lemma 6.1 and Theorems 6.2–6.3) of `writeup/flat_web_slicing_and_log_law.tex`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): verdict Overclaimed: title "Unconditional"; $k=9$ bullet drops the $\mathrm{Ov}_5$ subcompleteness hypothesis of S3105(3) and literally settles S0023
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: restates S2942(3), S3105, S3106; sources Overclaimed; re-pointing gives no proof; any fixed-$k$ hierarchy is to be written fresh from S2942(3) at $\mu_0\le6$.
