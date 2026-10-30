---
id: S2884
aliases: [S2884]
kind: theorem
title: Free-cone coordinate subcube restriction and exact Dicke self-reduction on Q_T = F_2^{C_0(A_T)} x {0}
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S1640, S2560, S2562, S2568, S2881, S2882, S2883]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2567, S3888, S4045]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-4, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, free-cone, coordinate-subcube, self-reduction, full-support-promotion, round31]
superseded_by: S4042
statement_sha: 74e5d79874eb5297
---

## Statement

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$ ($n \ge k \ge 2$). Let $T \subseteq [M]$ be any nonempty subset of pieces such that $0 \in A_T = \bigcap_{l \in T} A_l$ and $s_0 := s_0(A_T) = |C_0(A_T)| = |\bigcap_{l \in T} C_0(A_l)| \ge k$. Define the coordinate subcube $\mathcal{Q}_T := \mathbb{F}_2^{C_0(A_T)} \times \{0\}_{[n] \setminus C_0(A_T)} \subseteq A_T$ ([[S2560]], [[S2568]](1)) and the free-cone superset closure $\mathrm{cl}_{\mathrm{fc}}(T) := \{l \in [M] : 0 \in A_l \text{ and } C_0(A_T) \subseteq C_0(A_l)\}$. Then:
1. **(Exact $s_0$-Qubit Dicke Target and Free-Cone Full-Support Promotion):**
   - Under $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$, $\mathbf{1}_{\Lambda_k^n}|_{\mathcal{Q}_T} = \mathbf{1}_{\Lambda_k^{s_0}}$ is identically the $s_0$-qubit Dicke layer indicator of weight $k$.
   - We have $T \subseteq F_{\mathrm{full}}(A_T) \subseteq \mathrm{cl}_{\mathrm{fc}}(T) = F_{\mathrm{full}}(\mathcal{Q}_T)$: every piece $l \in \mathrm{cl}_{\mathrm{fc}}(T)$ becomes a **$100\%$ full-support stabilizer state on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$** ($\dim(A_l \cap \mathcal{Q}_T) = s_0$).
   - Every remaining active piece $l \in \mathcal{A}(\mathcal{Q}_T) \setminus \mathrm{cl}_{\mathrm{fc}}(T)$ is a proper subflat $A_l \cap \mathcal{Q}_T \subsetneq \mathcal{Q}_T$ whose intrinsic free coordinate cone and maximum non-zero column class inside $\mathcal{Q}_T \cong \mathbb{F}_2^{C_0(A_T)}$ satisfy
     $$C_0^{\mathcal{Q}_T}(A_l \cap \mathcal{Q}_T) = C_0(A_l) \cap C_0(A_T) = C_0(A_{T \cup \{l\}}), \qquad s_{\max}^{\mathcal{Q}_T}(A_l \cap \mathcal{Q}_T) \le s_{\max}(A_l).$$
2. **(Exact Full-Support Drop-Out and Stabilizer Rank Self-Reduction):** Let $s_{\mathrm{full}} := |\mathrm{cl}_{\mathrm{fc}}(T) \cap H| \ge |T \cap H|$. If $2^{s_0 - \psi(s_{\mathrm{full}}) - 1} > \binom{s_0}{k} + |L(\mathcal{Q}_T)| 2^{T_*}$ and $\max_{l \in F_{\mathrm{prop}}^H(\mathcal{Q}_T)} \dim(A_l \cap \mathcal{Q}_T) \le s_0 - \psi(s_{\mathrm{full}}) - \lceil\log_2 M\rceil - 2$, then $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$ on $\mathcal{Q}_T$ by [[S2882]], so all $s_{\mathrm{full}}$ pieces in $\mathrm{cl}_{\mathrm{fc}}(T) \cap H$ drop out identically on $\mathcal{Q}_T$ and
   $$\chi(D^n_k) = M \ge \chi\!\big(D^{s_0(A_T)}_k\big) + \big|\mathrm{cl}_{\mathrm{fc}}(T) \cap H\big| \ge \chi\!\big(D^{s_0(A_T)}_k\big) + |T \cap H|.$$
3. **(Proper-Subflat 2-Adic Slicing on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$):** Whenever $g_{\mathrm{full}, \mathcal{Q}_T}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}_T$ and $s_0 \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(\mathcal{Q}_T) + 3)\rceil$ (per [[S2883]]),
   $$\binom{s_0(A_T)}{k} \le |L(\mathcal{Q}_T)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_T))}(k) \le |L(\mathcal{Q}_T)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_T)) \setminus U_{\le T_*}(\mathcal{Q}_T)}(k).$$

## Description

Proves that restricting an ambient Dicke decomposition to the free-cone coordinate subcube $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$ achieves a direct self-reduction to the smaller Dicke state $D^{s_0}_k$ with branching factor $1$ (zero outer cosets needed) while promoting all pieces in $\mathrm{cl}_{\mathrm{fc}}(T) \supseteq T$ into the full-support sector on $\mathbb{F}_2^{s_0}$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 4.1 (Theorem 4.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X2.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X2.md`): Wrong. (3) false: same decomposition, $\mathcal{Q}_T=\mathbb{F}_2^{12}$, $66\le0$. (1), (2) stand; (2) reads $M=\chi(D^n_k)$ as a convention. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: clause (3) inherits S2883(2), clauses (1), (2) stand; replacements S3798, S3888; proof goes through S2882, S2883 only.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: (1) is S4042, (2) is S3888 in sharper form, (3) false; the bound on $M$ is S4045.
