---
id: S2481
aliases: [S2481]
kind: theorem
title: Kraft subflat-slicing zero-overhead theorem for non-flat cells
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S0423, S0424, S0710, S2100, S2101, S2480, S4192, S4242, S4312]
assumes: []
concludes: []
related: [S1905, S1908, S2107, S2108, S2260, S2262, S2482, S2483, S2484, S2485, S2488]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round35-repair/referee-R03.md]
superseded_by:
tags: [cells, punctured-flat, kraft-inequality, zero-overhead, S2108, round31]
statement_sha: 16a464e01039bf00
---

## Statement

Let $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ be a finite family of unit-entry stabilizer states spanning $V \subseteq \mathbb{Q}(i)^{2^n}$ of multiplicity $\mu \ge 1$, and let $T \subseteq [M]$ be a realised non-flat cell ($\emptyset \ne \Omega_T = A_T \setminus \bigcup_{l \notin T} B_l \subsetneq A_T$, $|T| \le \mu - 1$) with local evaluation matrix $N_T = (\tau_j(x))_{x \in \Omega_T, j \in T}$ of rank $\rho_T = \mathrm{rank}_K(N_T) \le |T| \le \mu - 1$ and punctures $B_l = A_T \cap A_l \subsetneq A_T$ of codimension $c_l = \mathrm{codim}_{A_T}(B_l) \ge 1$.
1. **(Zero Puncture Overhead on Unpunctured Subflats $W \subseteq \Omega_T$):** If $\Omega_T$ contains an unpunctured affine subflat $W \subseteq \Omega_T$ such that $\mathrm{rank}_K(N_T|_W) = \rho_T$, then for every $t \in L_V$ we have $t|_W = \sum_{j \in T} c_j \tau_j|_W \in L_{V_W}$ on the unpunctured flat $W$, and the puncture overhead relative to $W$ is zero:
   $$\epsilon_T(V) \le \epsilon_T \le \epsilon(N_T|_W) = e_B(V_W).$$
   Moreover, if $\mathcal{P}(\Omega_T) = \mathcal{P}(A_T)$ (in particular, if $\mathcal{P}(W) = \mathcal{P}(A_T)$ for some $W \subseteq \Omega_T$), then $g_T := \sum_{j \in T} c_j \tau_j \mathbf{1}_{A_T} \in L_{V_T}$ is globally integral on all of $A_T$, $\epsilon_T(V) \le \epsilon(N_T|_{A_T}) = e_B(V_T)$, and $\varpi^{a_{\max}(V_T)} g_T \in L_S(V_T) \subseteq L_S(V^{\mathrm{cell}})$.
2. **(Kraft Subcritical Log-Ceiling on Isotropic Cosets):** Suppose $A_T$ contains a common isotropic subspace $U_{\mathrm{iso}} \le \mathrm{dir}(A_T)$ of codimension $c_{\mathrm{iso}} = \dim A_T - \dim U_{\mathrm{iso}}$ such that $\{\tau_j\}_{j \in T}$ have rank $\rho_T$ on a coset $F_{\mathrm{iso}} = z_0 + U_{\mathrm{iso}}$ ($c_{\mathrm{iso}} = 0$ whenever all phase ratios $\tau_j/\tau_{j_0}$ on $A_T$ are affine characters). Set $d_0 := \lceil\log_2 \rho_T\rceil \le \lceil\log_2(\mu - 1)\rceil$. Whenever
   $$\sum_{l \notin T : B_l \cap F_{\mathrm{iso}} \ne \emptyset} 2^{-\mathrm{codim}_{F_{\mathrm{iso}}}(B_l \cap F_{\mathrm{iso}})} < 2^{-d_0} \qquad \Big(\text{in particular, whenever } \sum_{l \notin T} 2^{-c_l} < 2^{-(d_0 + c_{\mathrm{iso}})}\Big),$$
   $\Omega_T$ contains an unpunctured separating character subflat $W = x_0 + U \subseteq F_{\mathrm{iso}} \cap \Omega_T \subseteq \Omega_T$ of dimension $\dim W \le d_0$, and
   $$\epsilon_T(V) \le \epsilon_T \le 2 d_0 \le 2\lceil\log_2 \rho_T\rceil \le 2\lceil\log_2(\mu - 1)\rceil.$$
3. **(Relaxed Kraft Threshold via `S2165` and `S2220`):** Under the setup of (2), if $\sum_{l \notin T : B_l \cap F_{\mathrm{iso}} \ne \emptyset} 2^{-\mathrm{codim}_{F_{\mathrm{iso}}}(B_l \cap F_{\mathrm{iso}})} < 2^{-(d_0 - 1)}$, then for any separating character subspace $U \le U_{\mathrm{iso}}$ of dimension $k \le d_0$, there exists a translate $W = x_0 + U \subseteq F_{\mathrm{iso}}$ intersecting at most one puncture subflat $B_{l_*}$ ($S := W \setminus \Omega_T = W \cap B_{l_*}$ of codimension $c'_S = \mathrm{codim}_W(S) \ge 1$), giving $\epsilon_T(V) \le 2k + 2\max_{j \in T} v_2(2^{c'_S} - m_S(\psi_j))$ when $|T| = \rho_T$ (`S2220`), and $\epsilon_T(V) \le 2k \le 2\lceil\log_2|T|\rceil$ whenever $|T|$ is odd and $\mathrm{codim}_{F_{\mathrm{iso}}}(B_l \cap F_{\mathrm{iso}}) > k$ for all $l \notin T$ (`S2165`).

## Description

Resolves `S2108` (`L2`) in the Kraft subcritical regime: because character separation on an isotropic coset $F_{\mathrm{iso}}$ is invariant under translation $z_0 \mapsto x_0 \in F_{\mathrm{iso}}$ (which multiplies each column $\tau_j|_{x_0 + U}$ by a unit scalar $\pm 1 \in R^\times$), `S2480` guarantees an unpunctured translate $W = x_0 + U \subseteq \Omega_T$ of dimension $k \le \lceil\log_2 \rho_T\rceil$ as soon as the Kraft weight of the punctures is $< 2^{-k}$, yielding $\epsilon_T(V) \le 2\lceil\log_2 \rho_T\rceil \le 2\lceil\log_2(\mu - 1)\rceil$ with zero puncture overhead. Relaxing the threshold by a factor of $2$ produces a translate $W$ meeting at most one puncture subflat, where `S2165` and `S2220` apply directly.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 1.2 (Theorem 1.2).

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R03.md`): Minor. All three clauses hold. Repairs: $I(T)$ is a basis on $\Omega_T$ via the separating functionals; `S2220` applied by restriction to $W$. "Separating" is per-$j_0$ in (2), pairwise in (3). |
- 2026-10-30 Needs subset restriction and the odd bound with $k\le d_0$ a hypothesis, kept in S4192. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Uses the isotropic-coset clause only, kept in S4242(2); attacks/round36-referee/Y8-report.md.
- 2026-10-31 Clause 3 uses only the end bound of S2220(2) on a pairwise separating $W$, kept in S4312; its sealed 'S2220' now reads S4312; see attacks/round37-referee/Y15-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
