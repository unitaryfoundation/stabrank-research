---
id: S3301
kind: theorem
status: deprecated
referees: []
title: "Shifted-Cone Hull Swap Compression and Subcube Hull Steiner Degree-Drop Bound (Round 31 Argon, Agent 48)"
tags:
  - dicke-states
  - hull-free-cone-compression
  - shifted-cone
  - steiner-degree-drop
  - wave4-synthesis
uses:
  - S2721
  - S3044
  - S3140
  - S3142
  - S3181
  - S3300
related:
  - S0023
  - S0045
  - S0351
  - S0622
  - S3103
proofs: [attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md]
superseded_by: S3650
statement_sha: 5f8730348ae71b88
---

## Statement

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$ ($s_0 \ge k$ with $k \ge 3$ odd), and let $W \subseteq \mathcal{Q}$ be an origin-avoiding affine subflat ($0 \notin W$) with sub-free-cone $C_0^{\mathcal{Q}}(W)$ of size $s_0^{\mathcal{Q}}(W) \ge k$ and 1-shift set $S_1^{\mathcal{Q}}(W) = \{j \in S \setminus C_0^{\mathcal{Q}}(W) : e_j \in W\}$ of size $s_1^{\mathcal{Q}}(W) \ge 1$. Let $W^{(k)} := \mathrm{aff}(W \cap \Lambda_k^{s_0})$ be the $k$-layer hull of $W$ inside $\mathcal{Q}$.

1. **Dual Swap-Pair Compression of $C_0^{\mathcal{Q}}(W)$ and $S_1^{\mathcal{Q}}(W)$:**
   $$\mathrm{Even}\big(C_0^{\mathcal{Q}}(W)\big) \subseteq \mathrm{dir}\big(W^{(k)}\big), \qquad \mathrm{Even}\big(S_1^{\mathcal{Q}}(W)\big) \subseteq \mathrm{dir}\big(W^{(k)}\big), \qquad s_0^{\mathcal{Q}}\big(W^{(k)}\big) = 0.$$
   Thus both $C_0^{\mathcal{Q}}(W)$ and $S_1^{\mathcal{Q}}(W)$ compress into single swap equivalence classes in the RREF quotient code of $W^{(k)}$ (`S3140`) while the hull free-cone vanishes identically.

2. **Subcube Hull Steiner Replacement for Regime III ($\mathrm{Ov}_\mu^{\mathrm{rest}}$):**
   On the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ of `S3300`, for every tuple $T' \in \binom{F_{\mathrm{prop}}^H(\mathcal{Q}_R)}{\mu}$, the core-coordinate slice $\widetilde{W}_{T'}$ outside $C_0^{\mathcal{Q}_R}(W_{T'}) \sqcup S_1^{\mathcal{Q}_R}(W_{T'})$ satisfies at each weight $w \in [3, k]$:
   $$\big|\widetilde{W}_{T'} \cap \Lambda_w^{n_R}\big| \le \min\left\{\big(r_1(\widetilde{W}_{T'}^{(w)}) + 3 m_2(\widetilde{W}_{T'}^{(w)})\big)\binom{d^{(w)}(\widetilde{W}_{T'})}{w-1},\ D_w\big(d^{(w)}(\widetilde{W}_{T'})\big)\right\}.$$

### Reference

`attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md`, Section 3, Theorem 3.1.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: (1) correct (every step checked); (2) needs $d_{\min}\ge4$ hypothesis absent from Statement
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: (1) is S3650; (2) needs $d_{\min}\ge4$, has undefined $r_1,m_2$, and has no use.
