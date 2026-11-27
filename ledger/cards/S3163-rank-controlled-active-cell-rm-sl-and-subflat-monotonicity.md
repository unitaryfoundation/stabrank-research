---
id: S3163
aliases: [S3163]
kind: theorem
title: Rank-controlled active-cell Reed-Muller and Sinha-Lovitz support inequality and subflat phase-rank monotonicity
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2142, S2303, S2620, S2621, S2781, S2882, S3970, S3972, S3973, S3977, S4030, S4090, S4103]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2149]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: [attacks/round35-repair/referee-R18.md]
superseded_by:
tags: [Dicke, local-phase-rank, sinha-lovitz, reed-muller, kraft-sum-rule, rank-monotonicity, round31]
statement_sha: 9ba7906a60e4d502
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($c_l \in \mathbb{C} \setminus \{0\}$), let $T \subseteq H$ with $A_T \ne \emptyset$, and let $F \subseteq A_T$ be any non-empty affine subflat of dimension $d = \dim F$. Then:
1. **(Restriction Monotonicity and Superset Subadditivity of Local Phase Rank):**
   For every chain of non-empty affine subflats $F' \subseteq F \subseteq A_T$, $\mathrm{Rel}(T, F) \subseteq \mathrm{Rel}(T, F')$, so
   $$\rho_T(F') \le \rho_T(F) \le \rho_T(A_T), \qquad \rho_{\mathrm{eff}}(T, F') \le \rho_{\mathrm{eff}}(T, F) \le \rho_{\mathrm{eff}}(T, A_T) \le |T_{\mathrm{red}}|.$$
   For any superset $T' \supseteq T$ in $H$ with $A_{T'} \ne \emptyset$, $\rho_{T'}(A_{T'}) \le \rho_T(A_{T'}) + \rho_{T' \setminus T}(A_{T'}) \le \rho_T(A_T) + |T' \setminus T|$ and $\rho_{\mathrm{eff}}(T', A_{T'}) \le \rho_{\mathrm{eff}}(T, A_{T'}) + \rho_{\mathrm{eff}}(T' \setminus T, A_{T'}) \le \rho_{\mathrm{eff}}(T, A_T) + |(T' \setminus T)_{\mathrm{red}}|$.
2. **(Rank-Controlled Hybrid Reed–Muller / Sinha–Lovitz Support Lower Bound on $F$):**
   Suppose $g_T^H|_F \not\equiv 0$, so $\rho := \rho_{\mathrm{eff}}(T, F) \in [1, |T_{\mathrm{red}}|]$. Define
   $$\psi_{\mathrm{rel}}(\rho) := \begin{cases} 0 & \text{if } \rho = 1, \\ 2 & \text{if } \rho = 2, \\ \min\!\Big(3(\rho - 1),\; \big\lceil 12\sqrt{\rho\log_2(2\rho)} \big\rceil\Big) & \text{if } \rho \ge 3, \end{cases}$$
   and $D_{\mathrm{rel}}(T, F) := 2(\rho - 1) + r_{\lambda,\mathrm{rel}}(I_F(T)) \le 3(\rho - 1)$. Then for every $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$, $\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}|_F) \le D_{\mathrm{rel}}(T, F) \le 3(\rho - 1)$, and for $P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$:
   $$\big|\operatorname{supp}_F(P_T^{\ne 0})\big| \ge \max\!\Big(2^{d - D_{\mathrm{rel}}(T, F)},\; 2^{d - \psi_{\mathrm{rel}}(\rho)}\Big) \ge 2^{d - \psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T, F))} \ge 2^{d - \psi_{\mathrm{rel}}(|T_{\mathrm{red}}|)}.$$
3. **(Rank-Controlled Active-Cell Reed–Muller Inequality and Kraft Partner Forcing):**
   If $g_T^H|_F \not\equiv 0$ ($\rho = \rho_{\mathrm{eff}}(T, F) \ge 1$), then $2^{d - \psi_{\mathrm{rel}}(\rho)} \le |\operatorname{supp}_F(P_T^{\ne 0})| \le D_k(d) + |F \cap U_{\le T_*}| + |F \cap U_T^H|$. In particular, if $T = \overline{T}^H$ is flat-closed in $H$, $d = \dim A_T \ge T_* + \psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T)) + \lceil\log_2(4|L|)\rceil$, and $2^{d - \psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T)) - 2} > D_k(d)$, then $\sum_{l' \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_{l'})} > 2^{-\psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T)) - 1}$, forcing a proper flat-closed superset $T'_{l'} \supsetneq T$ with
   $$1 \le \mathrm{codim}_{A_T}(A_{T'_{l'}}) \le \psi_{\mathrm{rel}}\big(\rho_{\mathrm{eff}}(T)\big) + \big\lceil\log_2(|H \setminus T|)\big\rceil + 1 \le \psi_{\mathrm{rel}}\big(|T_{\mathrm{red}}|\big) + \lceil\log_2 M\rceil + 1.$$

## Description

Replaces the combinatorial cell size $|T|$ in `S2620`–`S2622` and `S2882` with the effective local phase rank $\rho_{\mathrm{eff}}(T, F) \le \min(\rho_T(F), \rho_{T_{\mathrm{red}}}(F)) \le |T_{\mathrm{red}}|$. Because $g_T^H|_F$ is a linear combination of only $\rho_{\mathrm{eff}}(T, F)$ Clifford phases on $F$, both the relative-phase Reed–Muller degree $3(\rho_{\mathrm{eff}} - 1)$ and the Sinha–Lovitz sparsity bound $12\sqrt{\rho_{\mathrm{eff}}\log_2(2\rho_{\mathrm{eff}})}$ depend solely on $\rho_{\mathrm{eff}}(T, F)$, which can only decrease under subflat restriction $F' \subseteq F$.

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 4, Theorem 4.1).

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Minor. All clauses hold. At $\rho=2$ the cited S3161(3), S2781(3) do not cover a subflat with complex $\hat c$; a two-line atom argument repairs it. Needs only $I\subseteq T$. |
- 2026-10-30 attacks/round35-repair/W2-J-report.md: needs $I\subseteq T$ of size $\rho_{\mathrm{eff}}$, the chain, and R18's repair S3977; sealed $I_F(T)$ now means the set of S3972.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: clause 3 repeats the proof of S2622(1) with $\psi_{\mathrm{rel}}$ in place of $3(m-1)$; that proof is S4030.
- 2026-10-30 attacks/round36-referee/Z2-report.md: clause 3 uses S2420(1), which stands; re-pointed to S4090.
- 2026-10-30 Uses the support bound on a $\rho$-term sum on $F$, now S4103(3)(a). See attacks/round36-referee/Z3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
