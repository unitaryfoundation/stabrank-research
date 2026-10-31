---
id: S2882
aliases: [S2882]
kind: theorem
title: Hybrid Reed-Muller and Sinha-Lovitz support lower bound and full-support sector vanishing on subflats
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2142, S2303, S4090, S4092, S4103, S4171]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2149]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-3, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N14.md]
tags: [dicke, full-support-sector, sinha-lovitz, reed-muller, downward-induction, round31]
statement_sha: efe91a45eed9fe93
---

## Statement

Let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim F > T_* \ge k$. Partition $\mathcal{A}(F) = \{l \in [M] : A_l \cap F \ne \emptyset\}$ into $L(F) := \{l \in \mathcal{A}(F) : \dim(A_l \cap F) \le T_*\}$, $F_{\mathrm{full}}^H(F) := \{l \in \mathcal{A}(F) : A_l \cap F = F\}$ ($s_{\mathrm{full}} := |F_{\mathrm{full}}^H(F)| \ge 1$), and $F_{\mathrm{prop}}^H(F) := \{l \in \mathcal{A}(F) : T_* < \dim(A_l \cap F) \le d - 1\}$. Set $g_{\mathrm{full}, F}^H(x) := \sum_{l \in F_{\mathrm{full}}^H(F)} c_l \tau_l(x)$ ($x \in F$) and define $\psi(s) := \min\!\big(3s,\, \lceil 12\sqrt{s\log_2(2s)} \rceil\big)$. Then:
1. **(Hybrid Support Lower Bound on $F$):** If $g_{\mathrm{full}, F}^H \not\equiv 0$ on $F$ and $d \ge \psi(s_{\mathrm{full}})$, then
   $$\big|\mathrm{supp}_F(g_{\mathrm{full}, F}^H)\big| \ge \max\!\Big(2^{d - 3s_{\mathrm{full}}},\; 2^{d - 12\sqrt{s_{\mathrm{full}}\log_2(2s_{\mathrm{full}})}}\Big) \ge 2^{d - \psi(s_{\mathrm{full}})},$$
   and $\mathrm{supp}_F(g_{\mathrm{full}, F}^H) \subseteq (F \cap \Lambda_k) \cup U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^H(F)} (A_l \cap F)$.
2. **(Exact Full-Support Vanishing vs. Low-Codimension Proper-Subflat Forcing):** If $2^{d - \psi(s_{\mathrm{full}}) - 1} > D_k(d) + |L(F)| 2^{T_*}$, then either:
   - **(Branch A — Identical Vanishing and Complete Drop-Out):** $g_{\mathrm{full}, F}^H(x) = 0$ for all $x \in F$, so all $s_{\mathrm{full}}$ pieces in $F_{\mathrm{full}}^H(F)$ cancel identically across $100\%$ of $F$ and drop out of the decomposition on $F$:
     $$\mathbf{1}_{\Lambda_k \cap F}(x) = \sum_{l \in L(F) \cup F_{\mathrm{prop}}^H(F)} c_l \tau_l(x) \mathbf{1}_{A_l \cap F}(x) \qquad (\forall x \in F);$$
   - **(Branch B — Forced Low-Codimension Proper Subflat):** there exists $l' \in F_{\mathrm{prop}}^H(F)$ with $1 \le \mathrm{codim}_F(A_{l'} \cap F) \le \psi(s_{\mathrm{full}}) + \lceil\log_2 M\rceil + 1$ such that on $F' = A_{l'} \cap F$, $|F_{\mathrm{full}}^H(F')| \ge s_{\mathrm{full}} + 1$.
3. **(Sub-Quadratic $\tilde{O}(\mu_0^{3/2})$ Sharpening of [[S2422]]):** In [[S2422]](2), replacing $3s$ by $\psi(s)$ lowers the downward-induction threshold for $1 \le m \le \mu_0$ to
   $$d_{\mathrm{cut}}^{\mathrm{SL}}(m) := T_* + \sum_{s=m}^{\mu_0} \psi(s) + (\mu_0 - m + 1)\big(\lceil\log_2 M\rceil + 2\big) \le T_* + 8(\mu_0 + 1)^{3/2}\sqrt{\log_2(2\mu_0)} + (\mu_0 - m + 1)\big(\lceil\log_2 M\rceil + 2\big).$$

## Description

Combines the Reed-Muller degree-$3s$ minimum distance bound ([[S2142]], [[S2421]]) with Sinha-Lovitz single-flat sparsity ([[S2545]](3)) on any subflat $F \subseteq \mathbb{F}_2^n$. When $g_{\mathrm{full}, F}^H \equiv 0$ on $F$, all $s_{\mathrm{full}}$ full-support high pieces cancel identically on $F$ and drop out of the decomposition of $\mathbf{1}_{\Lambda_k \cap F}$. Moreover, replacing $3s$ by $\psi(s) = O(\sqrt{s\log s})$ improves the $\Theta(\mu_0^2)$ term in [[S2422]] to $\tilde{O}(\mu_0^{3/2})$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 3.1 (Theorem 3.1).

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Minor. All clauses check. Repaired the degree citation in (1) and the dropped ceilings in the sum of (3). |
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1) and compares with S2422(2), now S4090, S4092; the route's S2421(1) means Reed-Muller distance only, so that edge is dropped.
- 2026-10-30 Uses the support bound on subflat $F$, now S4103(3)(a). See attacks/round36-referee/Z3-report.md.
- 2026-10-30 N14: S2881 and S0047 are never invoked, attacks/round36-referee/Z9-report.md.
- 2026-10-30 $|F\cap\Lambda_k|\le D_k(d)$ is S4171(1); attacks/round36-referee/Y1-report.md.
