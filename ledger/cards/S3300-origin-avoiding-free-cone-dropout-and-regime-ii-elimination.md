---
id: S3300
kind: theorem
status: deprecated
referees: []
title: "Origin-Avoiding Parallel-Coset Free-Cone Drop-Out Law and Simultaneous Regime I + II Subcube Elimination (Round 31 Argon, Agent 48)"
tags:
  - dicke-states
  - subcube-self-reduction
  - free-cone
  - shifted-cone-dropout
  - wave4-synthesis
uses:
  - S2721
  - S3163
  - S3180
  - S3182
  - S3183
  - S3184
  - S3187
related:
  - S0023
  - S0045
  - S0351
  - S0622
  - S3103
proofs: [attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md]
superseded_by: S3649
statement_sha: 1759287731b2bf5d
---

## Statement

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}^{[n]\setminus S} \cong \mathbb{F}_2^{s_0}$ ($s_0 \ge k$) be a coordinate subcube containing $0$.

1. **Parallel-Coset Disjointness Identity for Origin-Avoiding Flats:**
   For any non-empty origin-avoiding affine subflat $W \subseteq \mathcal{Q}$ ($0 \notin W$) with sub-free-cone $C_0^{\mathcal{Q}}(W) = \{i \in S : e_i \in \mathrm{dir}(W)\}$ of size $s_0^{\mathcal{Q}}(W) \ge 1$, the coordinate subcube $\mathcal{Q}_0^{\mathcal{Q}}(W) := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \{0\} \cong \mathbb{F}_2^{s_0^{\mathcal{Q}}(W)}$ satisfies $\mathcal{Q}_0^{\mathcal{Q}}(W) \subseteq \mathrm{dir}(W)$. Since $0 \notin W$, $W$ is a non-zero coset of $\mathrm{dir}(W)$ and is **strictly disjoint** from $\mathcal{Q}_0^{\mathcal{Q}}(W)$:
   $$W \cap \mathcal{Q}_0^{\mathcal{Q}}(W) = \emptyset \implies 1_W\big|_{\mathcal{Q}_0^{\mathcal{Q}}(W)} \equiv 0.$$

2. **Mixed / Origin-Avoiding Subcube Self-Reduction Step:**
   For any non-empty tuple $T' \subseteq F_{\mathrm{prop}}(\mathcal{Q})$ whose common sub-free-cone $C_* := \bigcap_{l \in T'} C_0^{\mathcal{Q}}(W_l)$ has size $s_* = |C_*| \ge k$, restricting to $\mathcal{Q}' := \mathbb{F}_2^{C_*} \times \{0\} \cong \mathbb{F}_2^{s_*}$ sends every origin-avoiding piece $l \in \mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*) := \{l \in F_{\mathrm{prop}}(\mathcal{Q}) : 0 \notin W_l,\, C_* \subseteq C_0^{\mathcal{Q}}(W_l)\}$ to $\phi_l|_{\mathcal{Q}'} \equiv 0$ (contributing $0$ to both $F_{\mathrm{full}}(\mathcal{Q}')$ and $F_{\mathrm{prop}}(\mathcal{Q}')$), while transferring $\mathrm{cl}_0^{\mathcal{Q}}(C_*)$ into $F_{\mathrm{full}}(\mathcal{Q}')$, giving
   $$\chi(D^{s_*}_k) \le |F_{\mathrm{prop}}(\mathcal{Q})| - \big|\mathrm{cl}_0^{\mathcal{Q}}(C_*)\big| - \big|\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)\big| + r_{\mathcal{Q}'} + 1.$$

3. **Simultaneous Regime I + II Elimination on the Terminal Subcube $\mathcal{Q}_R$:**
   Running the **Origin-Agnostic Adaptive Free-Cone Cascade** (stepping whenever any $t$-tuple in $F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_j)$ **or** $F_{\mathrm{prop}}^{H,(1)}(\mathcal{Q}_j)$ has $s_0^{\mathcal{Q}_j}(W_{T'}) > \lfloor \alpha n_j \rfloor$) halts in $R \le M/t$ steps at $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ where $s_0^{\mathcal{Q}_R}(W_{T'}) \le \lfloor \alpha n_R \rfloor$ across both branches, giving simultaneously:
   $$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \delta_0 \binom{n_R}{k}, \qquad \big|\mathrm{Ov}_\mu^{\mathrm{shift}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \frac{k S_*}{\lfloor \alpha n_R \rfloor - k + 1} \delta_0 \binom{n_R}{k},$$
   where $S_* = \max_{T'} s_1^{\mathcal{Q}_R}(W_{T'}) \le \mu c_* + k = O(\log n)$ by singleton pinning (`S3163`).

### Reference

`attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md`, Section 2, Theorem 2.1.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: (1) coset disjointness correct; (2) cites S3180 for a bound it does not contain; (3) $\alpha$ unspecified, "pinning by S3163" wrong card
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: split into S3647 for (1) in the subset form, S3648 for (2), and S3649 for (3) by a direct proof.
