---
id: S2783
aliases: [S2783]
kind: theorem
title: Punctured-flat local Sinha-Lovitz cluster lower bound and sharpened downward-induction cell pruning
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0041, S2242, S2303, S2341, S2420, S2421, S2422, S2545, S2781, S2782, S2240]
assumes: []
concludes: []
related: [S0023, S0045, S0338, S0351, S0622, S2149, S2784, S4140]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4140
tags: [sinha-lovitz, downward-induction, cell-pruning, local-cluster-rank, Dicke, round31]
statement_sha: fa31d13a1e886fd6
---

## Statement

In the setting of `S2782`, let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 1$).
1. **(Punctured-Flat Local Sinha–Lovitz Cluster Multiplicity Lower Bound):** Let $T \subseteq H$ be any cell with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ (witnessed by $x_0$), and let $F = \bigcap_{l \in S_{\mathrm{low}}} H_l(x_0) \subseteq A_T$ be a point-anchored coset of dimension $d' = \dim A_T - r_{\mathrm{low}} \ge 2k$ avoiding $S_{\mathrm{low}} \subseteq H \setminus T$. If the remaining punctures $S_{\mathrm{high}} \cup L$ on $F$ satisfy
   $$\frac{\big|F \cap \big(\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*}\big)\big|}{2^{d'}} \le 2^{-12\sqrt{\rho_T(F)\log_2(2\rho_T(F))} - 1},$$
   then the local phase rank $\rho_T(F) \le |T|$ on $F$ satisfies
   $$|T| \ge \rho_T(F) \ge \frac{\big(\dim A_T - r_{\mathrm{low}} - k\log_2(\dim A_T) - 2\big)^2}{288\log_2(\dim A_T) + O(1)} = \Omega\!\left(\frac{(\dim A_T - r_{\mathrm{low}})^2}{\log(\dim A_T)}\right).$$
2. **(Sharpened Downward-Induction Cutoff $d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m)$ Improving `S2422`):** For any integer $\mu_0 \ge 1$ with $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*} = \emptyset$ (or outside an exceptional flat union absorbed into $U_{\le T_*}$), define recursively from $m = \mu_0 + 1$ down to $m = 1$:
   $$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) := d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m + 1) + \lceil b^*(m) \rceil + \lceil \log_2 M \rceil + 1 \quad (1 \le m \le \mu_0),$$
   so that $d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) = T_* + \sum_{j=m}^{\mu_0} \lceil b^*(j) \rceil + (\mu_0 - m + 1)(\lceil \log_2 M \rceil + 1)$, with cumulative degree sum $\sum_{j=1}^{\mu_0} \lceil b^*(j) \rceil = 0, 2, 8, 17, 29$ for $\mu_0 = 1, 2, 3, 4, 5$ and $O(\mu_0^{3/2}\sqrt{\log\mu_0})$ for large $\mu_0$. Then:
   - **(a) Deep Carry Pruning:** Every flat-closed $T \subseteq H_{\mathrm{deep}}$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ satisfy $\dim A_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)$ has $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in A_T$ whenever $\dim A_T > d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|)$.
   - **(b) Full-Web Outside-Layer Vanishing:** At $e_{\mathrm{sh}} = 0$, every flat-closed $T \subseteq H$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$ satisfy $\dim A_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)$ has $g_T^H \equiv 0$ on $A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ whenever $\dim A_T \ge \max(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 1,\; d^+_{\mathrm{SL-RM}}(|T|, k))$.

## Description

Generalizes `S2545`(3) from unpunctured flats ($B = \emptyset$) to punctured cells by combining point-anchored hyperplane elimination (`S2483`) with `S2782`, and sharpens the downward-induction cell-pruning cutoff of `S2422` by replacing the naive degree sum $\sum_{j=1}^{\mu_0} 3j = \frac{3}{2}\mu_0(\mu_0+1)$ with $\sum_{j=1}^{\mu_0} \lceil b^*(j) \rceil$ ($2$ instead of $9$ at $\mu_0=2$, $8$ instead of $18$ at $\mu_0=3$, and $O(\mu_0^{3/2}\sqrt{\log\mu_0})$ asymptotically).

## Evidence

- Proved in `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md` Section 4 (Theorem 4.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N10.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 2 (Branch `argon`) by Agent 25.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: no invocation of S2483 in the proofs; it gets it through S2782.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Wrong. Clause 1 fails when $Z:=\dim A_T-r_{\mathrm{low}}-k\log_2\dim A_T-2<0$: a $k=1$ decomposition has $\rho=2$, $Z^2=(\log_2n)^2$. Clause 2(a) is also unproved at $m\ge131$. |
- 2026-10-30 attacks/round36-referee/Z7-report.md: clause 1 fails at $Z<0$ and 2(a) is unproved from level 131 (attacks/round36-referee/referee-N10.md); the rest stands in S4140.
