---
id: S3144
aliases: [S3144]
kind: theorem
title: "Active-cell hull degree-drop bound |A_T cap Lambda_k| <= O(log n) D_{k-1}(d^(k)(A_T)) and free-cone-free cell capacity at fixed k in {3, 5, 7}"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2142, S2240, S2420, S2421, S2422, S2560, S2620, S2622, S2761, S2763, S2820, S2821, S2824, S2825, S3142, S3143, S3751, S3752]
related: [S0023, S0045, S0351, S0622, S2149, S3145]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
tags: [dicke, active-cell, layer-hull, degree-drop, swap-multiplicity, downward-induction]
superseded_by: S3967
statement_sha: ae13df1568438a9e
---

## Statement

In the setting of `S3143` with fixed $k \in \{3, 5, 7\}$ and $\mu_0 \ge 1$, let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be any active subset with $\Omega_T^{(k)} = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ satisfying the swap-cap hypothesis of `S3143(3)` (with $d_{\mathrm{cut}}^{\mathrm{rel}}(|T|)$, or $d_{\mathrm{cut}}(|T|)$ under `S2763`).

1. **(Universal Active-Cell Hull Degree-Drop Bound):** Let $d_T^{(k)} := d^{(k)}(A_T)$, $r_1 := r_1(A_T^{(k)})$, $d_*(T) := \dim F_*(T) \le d_T^{(k)}$, and $r_1^* := r_1(F_*(T)) \ge r_1$. Then both $|A_T \cap \Lambda_k|$ and $|\Omega_T^{(k)}| \le |F_*(T) \cap \Lambda_k|$ satisfy the free-cone-free degree-$(k-1)$ bounds
   $$|A_T \cap \Lambda_k| \le \min\!\left(D_{k - r_1 - 1}\!\big(d_T^{(k)}\big) + \frac{d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + k - r_1 - 1}{k - r_1}\binom{d_T^{(k)}}{k - r_1 - 1},\;\; \frac{d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + k - r_1}{k - r_1}\binom{|V_{\mathrm{var}}(A_T^{(k)})|}{k - r_1 - 1}\right),$$
   $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k\big| \le |F_*(T) \cap \Lambda_k| \le D_{k - r_1^* - 1}\!\big(d_*(T)\big) + \frac{d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + k - r_1^* - 1}{k - r_1^*}\binom{d_*(T)}{k - r_1^* - 1}.$$
   In particular, at $k = 3$, $|A_T \cap \Lambda_3|$ is quadratic in $d^{(3)}(A_T)$:
   $$|A_T \cap \Lambda_3| \le \min\!\left(D_2\!\big(d^{(3)}(A_T)\big) + \frac{d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + 2}{3}\binom{d^{(3)}(A_T)}{2},\;\; \frac{d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + 3}{3}\binom{|V_{\mathrm{var}}(A_T^{(3)})|}{2}\right) = O_{\mu_0}\!\big(\log(n M) \cdot d^{(3)}(A_T)^2\big).$$

2. **(Sharpened Downward-Induction Hull Dimension Cutoff Using Relative-Phase Degree $3(|T|-1)$):** Replacing degree $3|T|$ (`S2142`) by the relative-phase degree $3(|T|-1)$ (`S2620`) inside the maximal-monomial pivot-pinned subflat $F_{I_+}(A_T^{(k)}) \subseteq A_T^{(k)} \setminus \Lambda_k$ of `S2824`–`S2825` sharpens the hull dimension cutoff of `S2825(2)` by $3(\mu_0 - m + 1)$ dimensions to
   $$d_{\mathrm{cut}}^{\mathrm{hull,rel}}(m) := T_* + (\mu_0 - m + 1)(k + 1) + \frac{3}{2}(\mu_0 - m)(\mu_0 + m - 1) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big).$$
   Whenever every active superset $T' \supsetneq T$ meeting $(A_T^{(k)} \setminus \Lambda_k) \setminus U_{\le T_*}$ satisfies $\dim(A_{T'} \cap A_T^{(k)}) \le d_{\mathrm{cut}}^{\mathrm{hull,rel}}(|T| + 1)$, we have $d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{hull,rel}}(|T|) = O_{\mu_0, k}(\log(n M))$ and $|A_T \cap \Lambda_k| = O_{\mu_0, k}((\log(n M))^k)$ unconditionally without any exponential-vs-polynomial side condition.

## Description

Combines the hull degree-drop bounds (`S3140`, `S3141`, `S3142`) with the zero-support hull swap-multiplicity cap (`S3143`), proving that on every active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$), $|A_T \cap \Lambda_k|$ is bounded by $O_{\mu_0, k}(\log(n M)) \cdot D_{k-1}(d^{(k)}(A_T))$ with zero $\binom{s_0(A_T)}{k}$ free-cone term.

## Evidence

Proved in `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md` (§5, Theorem 5.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R17.md`, under this card.

## History

- 2026-10-22 created in Round 31 Wave 3 by Agent 43.
- 2026-10-29 the round-32 promotion to `refereed` by `attacks/round32-krypton/15-referee-wave3-and-round32-audit.md` was reverted and that file removed from `proofs`: the audit names this card at most in a range or a one-line summary (coordinator review `attacks/round32-krypton/17-referee-coordinator-review.md`, section 2). Status restored to `proved`.
- 2026-10-29 independent check in the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 2): Minor. Part (1) correct; part (2) cutoff formula omits 3(m-1) (same slip in S3143); the O(log nM) conclusion is unaffected. Status stays `proved`.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Wrong. Same example breaks (1): display gives 14, count is 16. (2): $n=23$, $|T|=\mu_0=16$, $d=20>18$. Both hold with cutoff raised by $3(m-1)$. |
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: same replacement as S3142 where the card uses only those clauses; it is Wrong on its own account.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: inherits the cutoff of S3143; both clauses hold with the raise, with $r_1 < k$ added, in S3967, S3968.
