---
id: S3167
aliases: [S3167]
kind: theorem
title: Fixed-k (k in {3,5,7}) super-quadratic Dicke stabilizer rank bounds via phantom-reduced discrepancy slicing
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0052, S0623, S2343, S2346, S2420, S2623, S2624, S2625, S2880, S2906, S3160, S3161, S3163, S3165, S3166]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2150]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: []
superseded_by: S3986
tags: [dicke, fixed-k, super-quadratic, phantom-reduced-discrepancy, k3-k5-k7, round31]
statement_sha: a21db23759002df9
---

## Statement

In the setting of [[S3166]] at $e_{\mathrm{sh}} = 0$ for fixed $k \in \{3, 5, 7\}$ and any integer $2 \le \mu_0 \le 8$, define the **Phantom-Reduced Discrepancy Locus of Order $\mu_0 + 1$**:
$$\Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}}) := \Big\{x \in \Delta_3(H_{\mathrm{deep}}) : \big|T_{\mathrm{deep}}^{\mathrm{red}}(x)\big| \ge \mu_0 + 1 \ \text{ and } \ \rho_{\mathrm{eff}}\big(r_{T_{\mathrm{deep}}(x)}^{\mathrm{deep}}, A_{T_{\mathrm{deep}}(x)}\big) \ge 2\Big\} \subseteq \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)},$$
and let $\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ be the family of inclusion-maximal low-dimension flats in $\{A_S : S \subseteq H_{\ge 3},\ 3 \le |S| \le \mu_0,\ 0 \le \dim A_S \le T_*(\mu_0),\ S \text{ is } A_S\text{-irreducible with } \rho_{\mathrm{eff}}(r_S^{\mathrm{deep}}, A_S) \ge 2\}$. Then:
1. **(Phantom-Reduced Layer Slicing Bound and Direct Hull Cover):**
   For every cover $E_{\mathrm{ov}}^{\mathrm{red}} \supseteq \Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}})$,
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}^{\mathrm{red}}}(k),$$
   and in parallel, without Möbius inversion or [[S0052]],
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{\substack{T \in \mathcal{A}_{\mathrm{act}}(H) \\ 1 \le |T_{\mathrm{red}}| \le \mu_0}} D_k\big(\dim F_*(T)\big) + \big|(\operatorname{Ov}_{\mu_0+1}^{\mathrm{red}}(H) \setminus U_{\le T_*}) \cap \Lambda_k\big|.$$
2. **(Fixed-$k$ Super-Quadratic Dicke Stabilizer Rank Bounds at $k \in \{3, 5, 7\}$):**
   Suppose $h_{\Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}})}(k) \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$. Then:
   - **At $\mu_0 = 2$ for every $k \in \{3, 5, 7\}$ ($T_*(2) = a_N - 1 + \lceil 5k/2 \rceil$):** $\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, 2], T_*(2)) = \emptyset$, and every cell $T \subseteq H_{\mathrm{deep}}$ reducing under phantom deletion to $|T_{\mathrm{deep}}^{\mathrm{red}}| \in \{0, 1\}$ (or to an intra-component pair $|T_{\mathrm{deep}}^{\mathrm{red}}| = 2$) is automatically excluded from $\Delta_3^{\mathrm{red}}(H_{\mathrm{deep}})$, giving
     $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{D_k(a_N - 1 + \lceil 5k/2 \rceil)} = \Omega_{k, \delta}\!\left(\left(\frac{n}{\log n}\right)^k\right) \qquad (k \in \{3, 5, 7\}).$$
   - **At $\mu_0 = 3$ for $k = 7$ ($T_*(3) = a_N - 1 + 18$):** All 4-cells containing a coherent intra-component pair and either a second coherent pair or a piece in $H_{\le 2}$, as well as all 5-cells containing two disjoint coherent intra-component pairs, are excluded from $\Delta_4^{\mathrm{red}}(H_{\mathrm{deep}})$, and unconditionally under $h_{\Delta_4^{\mathrm{red}}(H_{\mathrm{deep}})}(7) \le (1-\delta)\binom{n}{7}$:
     $$\chi(D^n_7) = \Omega_\delta\!\left(\left(\frac{n}{\log n}\right)^{7/3}\right) = \omega(n^{2.33}),$$
     implying $\chi(T^{\otimes n}) = \Omega(n^{7/3 - o(1)})$ via [[S0623]].
   - **At $\mu_0 = 3$ for $k \in \{3, 5\}$:** With $N_3^{\mathrm{lo,red}} := |\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, 3], T_*(3))|$, $M + N_3^{\mathrm{lo,red}} = \Omega_{k,\delta}((n/\log n)^k)$, yielding $\chi(D^n_5) \ge n^{2+\epsilon}$ whenever $N_3^{\mathrm{lo,red}} = O(M^{5/2 - \epsilon'})$ and $\chi(D^n_3) \ge n^{2+\epsilon}$ whenever $N_3^{\mathrm{lo,red}} = O(M^{3/2 - \epsilon'})$.

## Description

Synthesizes `S3160`–`S3166` with `S2624`, `S2625`, `S2880`, and `S2906` at fixed $k \in \{3, 5, 7\}$, replacing the combinatorial overlap locus $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$ with the strictly smaller Phantom-Reduced Discrepancy Locus $\Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}})$ in which all phantom subclusters are deleted and all cells reducing to effective residual size $0$ or $1$ are globally eliminated.

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 6, Theorem 6.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R18.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Wrong. First inequality of (1) false: Fourier expansion on hyperplanes $a^\perp$ has constant phases, so $\Delta^{\mathrm{red}}=\mathcal F^{\mathrm{red}}=\emptyset$, $L=\emptyset$; gives $\binom{20}{3}\le0$.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: first inequality of (1) is false (R18: $\binom{20}{3}\le0$) and (2) has no proof; only the second inequality of (1) survives, as S3986.
